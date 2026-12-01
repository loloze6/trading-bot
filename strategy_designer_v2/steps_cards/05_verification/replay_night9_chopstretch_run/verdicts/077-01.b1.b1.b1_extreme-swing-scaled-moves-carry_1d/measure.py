import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 7
    COMP = "swing_move"
    MIN_CASES = 100
    MIN_DAYS = 60

    def _to_ts(s):
        if pd.api.types.is_numeric_dtype(s):
            v = pd.to_numeric(s, errors="coerce")
            mx = np.nanmax(np.abs(v.values)) if len(v) else 0
            unit = "ms" if mx > 1e11 else "s"
            return pd.to_datetime(v, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True, errors="coerce")

    def _parse(x):
        if isinstance(x, dict):
            return x
        if isinstance(x, str):
            try:
                return json.loads(x)
            except Exception:
                return None
        return None

    def _raw_values(df):
        col = "debug_info.components.%s.last_history_value" % COMP
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").values.astype(float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, x in enumerate(df["debug_info.components"].values):
                d = _parse(x)
                if not d:
                    continue
                c = d.get(COMP)
                if isinstance(c, dict):
                    v = c.get("last_history_value")
                    try:
                        out[i] = float(v)
                    except (TypeError, ValueError):
                        pass
        return out

    # ---------- situation check + collect grid ----------
    n_active = 0
    n_agree = 0
    n_undetermined = 0
    coin_grid_returns = {}
    case_rows = []

    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values.astype(float)
            ts = _to_ts(df["timestamp"])
            raw = _raw_values(df)
            n = len(df)

            # 14-day return from prices, inside the window, as a fallback for a missing raw value
            ret14 = np.full(n, np.nan)
            if n > 14:
                ret14[14:] = close[14:] / close[:-14] - 1.0

            for i in range(n):
                f = fc[i]
                if not np.isfinite(f) or f == 0:
                    continue
                r = raw[i]
                if not np.isfinite(r):
                    r = ret14[i]
                if not np.isfinite(r):
                    n_undetermined += 1
                    continue
                n_active += 1
                if r != 0 and np.sign(r) == np.sign(f):
                    n_agree += 1

            # non-overlapping 7-bar grid of this window
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r7 = c1 / c0 - 1.0
                coin_grid_returns.setdefault(coin, []).append(r7)
                f = fc[i]
                if np.isfinite(f) and f != 0:
                    day = ts.iloc[i].floor("D") if pd.notna(ts.iloc[i]) else None
                    case_rows.append((coin, w, day, f, r7))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "|forecast|-weighted mean signed unusual 7-day move"
    main_thr = "confirm: > 0 with t >= 2 (day-clustered); reject: < 0 with t <= -2"
    sup_name = "growth: mean signed unusual move, top third minus bottom third of |forecast| (Welch t >= 1)"
    reading = ("Situation bars are bars where the raw swing-scaled 14-day move (last_history_value, or the 14-day "
               "return from prices when not recorded) is non-zero, with the expected side its sign (the cubic dead "
               "zone only shrinks, never zeroes, a non-zero move), and active bars whose side cannot be determined "
               "are left out; thirds are the floor(n/3) cases with the largest and smallest |forecast|, compared on "
               "their unweighted mean signed unusual move; the weighted mean's t uses day-clustered deviations "
               "w*(s - mean) summed per day with a G/(G-1) correction; the coin's mean 7-day return is taken on "
               "the same grid over all its windows.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"grid cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast (%d of %d agree, %d undetermined) "
                           "carry the sign of the swing-scaled 14-day move the plan's situation says they follow."
                           % (n_agree, n_active, n_undetermined)),
            "reading": reading,
        }

    # ---------- main measure ----------
    coin_mean = {c: float(np.mean(v)) for c, v in coin_grid_returns.items() if len(v) > 0}
    cases = pd.DataFrame(case_rows, columns=["coin", "window", "day", "f", "r7"])
    if len(cases):
        cases = cases[cases["coin"].isin(coin_mean.keys())].copy()
        cases["s"] = np.sign(cases["f"]) * (cases["r7"] - cases["coin"].map(coin_mean))
        cases["w"] = cases["f"].abs()
        cases = cases.dropna(subset=["s", "w", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"grid cases": n_cases, "distinct days": n_days}

    mean_w = None
    t_w = None
    if n_cases > 0 and cases["w"].sum() > 0:
        W = cases["w"].sum()
        mean_w = float((cases["w"] * cases["s"]).sum() / W)
        dev = cases["w"] * (cases["s"] - mean_w)
        D = dev.groupby(cases["day"]).sum().values
        G = len(D)
        if G > 1:
            var = (G / (G - 1.0)) * np.sum(D ** 2) / (W ** 2)
            se = np.sqrt(var)
            if se > 0:
                t_w = float(mean_w / se)

    # ---------- supporting check ----------
    sup_val = None
    sup_t = None
    sup_pass = None
    if n_cases >= 6:
        k = n_cases // 3
        srt = cases.sort_values("w", kind="mergesort")
        bottom = srt["s"].values[:k]
        top = srt["s"].values[-k:]
        if k >= 2:
            sup_val = float(np.mean(top) - np.mean(bottom))
            tt = stats.ttest_ind(top, bottom, equal_var=False)
            sup_t = float(tt.statistic) if np.isfinite(tt.statistic) else None
            sup_pass = bool(sup_t is not None and sup_val > 0 and sup_t >= 1.0)
    if sup_pass is None:
        sup_pass = False if n_cases > 0 else None

    main = {"name": main_name, "value": mean_w,
            "statistic": None if t_w is None else {"name": "t of weighted mean, cases of one day together", "value": t_w},
            "threshold": main_thr}
    supporting = {"name": sup_name, "value": sup_t if sup_t is not None else sup_val, "passed": sup_pass}

    # ---------- decision ----------
    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        missing = []
        if n_cases < MIN_CASES:
            missing.append("fewer than 100 grid cases (%d)" % n_cases)
        if n_days < MIN_DAYS:
            missing.append("cases on fewer than 60 distinct days (%d)" % n_days)
        status = "not observable"
        decided = "Minimum count not reached: " + " and ".join(missing) + "."
    elif mean_w is None or t_w is None:
        status = "inconclusive"
        decided = "The weighted mean or its t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_w > 0 and t_w >= 2:
        if sup_pass:
            status = "confirmed"
            decided = ("The weighted mean signed unusual move is above 0 with t >= 2 and the top third of |forecast| "
                       "beats the bottom third with Welch t >= 1 (confirm rule).")
        else:
            status = "inconclusive"
            decided = ("The weighted mean signed unusual move is above 0 with t >= 2 but the growth check fails, "
                       "which the plan calls inconclusive.")
    elif mean_w < 0 and t_w <= -2:
        status = "rejected"
        decided = "The weighted mean signed unusual move is below 0 with t <= -2: the moves reverse (reject rule)."
    else:
        status = "inconclusive"
        decided = "The weighted mean's t lies between -2 and 2 (or its sign disagrees with t), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
