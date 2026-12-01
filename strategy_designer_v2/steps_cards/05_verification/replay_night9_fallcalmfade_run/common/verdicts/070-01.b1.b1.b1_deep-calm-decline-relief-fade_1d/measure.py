import json
import ast
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    COMP = "depth"
    THRESH = 3.0
    MIN_CASES = 30

    def _parse(obj):
        if isinstance(obj, dict):
            return obj
        if isinstance(obj, str):
            try:
                return json.loads(obj)
            except Exception:
                try:
                    return ast.literal_eval(obj)
                except Exception:
                    return None
        return None

    def _component_raw(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").astype(float)
        out = pd.Series(np.nan, index=df.index, dtype=float)
        if "debug_info.components" in df.columns:
            for idx, v in df["debug_info.components"].items():
                d = _parse(v)
                if isinstance(d, dict) and isinstance(d.get(COMP), dict):
                    val = d[COMP].get("last_history_value")
                    try:
                        out.at[idx] = float(val)
                    except Exception:
                        pass
        return out

    def _recompute_depth(close):
        # PriorDownRunLossOnUpCloseComponent (side down, base usual_moves, window 30,
        # exclude_current 1, max_bars 30), recomputed from the window's own prices.
        c = close.values.astype(float)
        n = len(c)
        r = np.full(n, np.nan)
        r[1:] = c[1:] / c[:-1] - 1.0
        out = np.full(n, np.nan)
        for t in range(1, n):
            if not np.isfinite(r[t]):
                continue
            if r[t] <= 0:
                out[t] = 0.0
                continue
            k = t - 1
            run = 0
            while k >= 1 and np.isfinite(r[k]) and r[k] < 0 and run < 30:
                run += 1
                k -= 1
            if run == 0:
                out[t] = 0.0
                continue
            start = t - 1 - run  # close before the run
            if k < 1 and run < 30 and k >= 0 and t - 1 - run == 0:
                pass
            lo = t - 30
            if lo < 1:
                continue  # not enough history for the usual move
            usual = np.nanmean(np.abs(r[lo:t]))
            if not np.isfinite(usual) or usual == 0:
                continue
            loss = 1.0 - c[t - 1] / c[start]
            out[t] = loss / usual
        return pd.Series(out, index=close.index)

    # ---------- per coin preparation ----------
    active_total = 0
    active_ok = 0
    case_rows = []

    for coin, wins in bars.items():
        # coin's mean daily return over all its windows
        all_r = []
        prepped = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float)
            r1 = close.shift(-1) / close - 1.0
            all_r.append(r1.dropna().values)
            prepped.append((w, df, close, r1))
        if not prepped:
            continue
        allr = np.concatenate(all_r) if all_r else np.array([])
        mu = float(np.mean(allr)) if allr.size else np.nan

        for w, df, close, r1 in prepped:
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).astype(float)
            raw = _component_raw(df)
            need_fallback = raw.isna() & (fc != 0)
            if need_fallback.any():
                rec = _recompute_depth(close)
                raw_used = raw.where(~raw.isna(), rec)
            else:
                raw_used = raw
            prev_close = close.shift(1)
            up_close = (close > prev_close) | prev_close.isna()

            active = fc != 0
            situ = (raw_used >= THRESH) & up_close
            ok = active & situ & (fc < 0)
            active_total += int(active.sum())
            active_ok += int(ok.sum())

            regime = df["regime"].astype(str) if "regime" in df.columns else pd.Series("", index=df.index)
            is_case = (regime == "mean_reversion") & active
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            for i in np.where(is_case.values)[0]:
                case_rows.append({
                    "coin": coin,
                    "window": w,
                    "day": ts.iloc[i].normalize() if pd.notna(ts.iloc[i]) else None,
                    "ret": r1.iloc[i],
                    "mu": mu,
                    "depth": raw.iloc[i],
                })

    agreement = (active_ok / active_total) if active_total > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean short-signed excess next-day return (next-day return minus coin's all-window mean daily return, sign flipped)"
    threshold_txt = "confirm: mean > 0 with t >= 2 (cases of one day pooled) and negative depth slope, at least 30 cases; reject: t <= -2 or depth slope positive with t >= 2"
    reading = ("Situation bars are bars whose recorded raw 'depth' value (recomputed from prices only where missing) is >= 3 "
               "on an up close, with short side = forecast < 0; cases are mean_reversion bars with nonzero forecast and an "
               "in-window next close; the day-pooled t sums deviations per UTC day with a D/(D-1) correction; the slope test "
               "regresses the raw (unsigned) next-day return on the recorded depth by OLS; the plan's 'fewer than 30 cases' is "
               "treated as the minimum count (not observable).")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": int(active_total)},
            "decided_by": ("Fewer than 90% of the nonzero-forecast bars are short bars on up closes after a down run of 3 or "
                           "more usual moves (agreement %s)." % (None if agreement is None else round(agreement, 4))),
            "reading": reading,
        }

    cases = pd.DataFrame(case_rows, columns=["coin", "window", "day", "ret", "mu", "depth"])
    cases = cases.dropna(subset=["ret", "mu"])
    n = int(len(cases))
    n_days = int(cases["day"].nunique()) if n else 0

    if n < MIN_CASES:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None,
                             "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"cases": n, "days": n_days},
            "decided_by": "Fewer than the plan's minimum of 30 cases (%d)." % n,
            "reading": reading,
        }

    x = -(cases["ret"].values - cases["mu"].values)
    m = float(np.mean(x))
    dev = pd.Series(x - m, index=cases.index)
    S = dev.groupby(cases["day"].values).sum().values
    D = len(S)
    if D > 1:
        se = np.sqrt(np.sum(S ** 2) * D / (D - 1.0)) / n
        t_main = float(m / se) if se > 0 else float("nan")
    else:
        t_main = float("nan")

    reg = cases.dropna(subset=["depth"])
    slope = None
    t_slope = None
    if len(reg) >= 3 and np.nanstd(reg["depth"].values) > 0:
        lr = stats.linregress(reg["depth"].values.astype(float), reg["ret"].values.astype(float))
        slope = float(lr.slope)
        t_slope = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None
    slope_neg = bool(slope is not None and slope < 0)

    main_ok = np.isfinite(t_main) and m > 0 and t_main >= 2
    if main_ok and slope_neg:
        status = "confirmed"
        decided = "Mean short-signed excess next-day return > 0 with t >= 2, negative depth slope, and at least 30 cases."
    elif (np.isfinite(t_main) and t_main <= -2) or (slope is not None and slope > 0 and t_slope is not None and t_slope >= 2):
        status = "rejected"
        if np.isfinite(t_main) and t_main <= -2:
            decided = "Short-signed excess next-day return has t <= -2: the relief days keep rising."
        else:
            decided = "The depth slope is positive with t >= 2."
    else:
        status = "inconclusive"
        if main_ok and not slope_neg:
            decided = "Confirming main measure but the depth slope is not negative."
        else:
            decided = "Main t between -2 and 2 (or mean not positive) with no reject condition met."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": m,
                         "statistic": {"name": "t of the mean, cases of one day pooled",
                                       "value": None if not np.isfinite(t_main) else t_main},
                         "threshold": threshold_txt},
        "supporting_check": {"name": "OLS slope of next-day return on run depth (negative required)",
                             "value": slope, "passed": slope_neg if slope is not None else None},
        "counts": {"cases": n, "days": n_days,
                   "cases with depth (slope)": int(len(reg))},
        "decided_by": decided,
        "reading": reading,
    }
