import json
import numpy as np
import pandas as pd
from scipy import stats


def _component_value(df, comp_id, field="last_history_value"):
    """Read a recorded component value per bar (NaN where not recorded)."""
    flat = f"debug_info.components.{comp_id}.{field}"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
    out = np.full(len(df), np.nan)
    if "debug_info.components" not in df.columns:
        return out
    for i, v in enumerate(df["debug_info.components"].to_numpy()):
        d = v
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                d = None
        if isinstance(d, dict):
            c = d.get(comp_id)
            if isinstance(c, str):
                try:
                    c = json.loads(c)
                except Exception:
                    c = None
            if isinstance(c, dict):
                x = c.get(field)
                try:
                    out[i] = float(x)
                except (TypeError, ValueError):
                    pass
    return out


def measure(bars):
    H = 20
    YC_THR = 0.46
    RET_THR = 0.0
    MIN_DAYS = 20
    eps = 1e-9

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            yc = _component_value(df, "yield_rise")
            ret = _component_value(df, "not_given_back")
            # fallback recomputation where the component is not recorded
            if "us_2y_yield" in df.columns:
                y2 = pd.to_numeric(df["us_2y_yield"], errors="coerce")
                yc_re = (y2 - y2.shift(H)).to_numpy(dtype=float)
            else:
                yc_re = np.full(len(df), np.nan)
            cs = pd.Series(close)
            ret_re = (cs / cs.shift(H) - 1.0).to_numpy(dtype=float)
            yc = np.where(np.isnan(yc), yc_re, yc)
            ret = np.where(np.isnan(ret), ret_re, ret)

            active = np.isfinite(fc) & (fc != 0)
            sit = (yc >= YC_THR - eps) & (ret >= RET_THR - eps)
            sit = np.where(np.isfinite(yc) & np.isfinite(ret), sit, False)
            agree = active & sit & (fc < 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed_sit = agreement is not None and agreement >= 0.90
    situation_check = {"agreement": agreement, "passed": bool(passed_sit)}

    main_name = "mean short-direction unusual 20-bar move on short-signal grid cells"
    threshold_txt = ("confirm: mean > 0 with day-clustered t >= 2 and supporting check passes; "
                     "reject: mean < 0 with t <= -2; at least 20 distinct case days")

    if not passed_sit:
        return {
            "status": "mismatch",
            "situation_check": situation_check,
            "main_measure": {"name": main_name, "value": None, "statistic": None,
                             "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on short side": n_agree},
            "decided_by": ("No forecast is non-zero, so the plan's short in its situation never shows."
                           if n_active == 0 else
                           "Fewer than 90% of the bars with a non-zero forecast are short bars where the 2y "
                           "yield's 20-day change is at least 0.46 and the coin's 20-day return is at least 0."),
            "reading": "Situation taken from recorded component values (yield_rise, not_given_back), "
                       "recomputed from us_2y_yield and close only where not recorded.",
        }

    # ---------- 2. criterion ----------
    case_rows = []  # (coin, day, raw_return, |forecast|)
    drift = {}
    for coin, wins in bars.items():
        all_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for p in range(0, n, H):
                if p + H >= n:
                    break
                c0, c1 = close[p], close[p + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                if np.isfinite(fc[p]) and fc[p] < 0:
                    coin_cases.append((coin, ts.iloc[p].normalize(), r, abs(fc[p])))
        if all_rets:
            drift[coin] = float(np.mean(all_rets))
            for c in coin_cases:
                case_rows.append(c)

    if case_rows:
        cases = pd.DataFrame(case_rows, columns=["coin", "day", "ret", "absfc"])
        cases["unusual"] = -(cases["ret"] - cases["coin"].map(drift))
    else:
        cases = pd.DataFrame(columns=["coin", "day", "ret", "absfc", "unusual"])

    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"distinct case days": n_days, "cases": n_cases}

    mean_u = float(cases["unusual"].mean()) if n_cases else None
    t_main = None
    if n_cases >= 2 and n_days >= 2:
        e = cases["unusual"] - mean_u
        S = e.groupby(cases["day"]).sum().to_numpy(dtype=float)
        var = (n_days / (n_days - 1.0)) * np.sum(S ** 2) / (n_cases ** 2)
        if var > 0:
            t_main = float(mean_u / np.sqrt(var))

    # supporting check: slope of unusual move on |forecast|
    slope = None
    t_slope = None
    sup_passed = None
    if n_cases >= 3 and cases["absfc"].nunique() > 1:
        res = stats.linregress(cases["absfc"].to_numpy(dtype=float),
                               cases["unusual"].to_numpy(dtype=float))
        slope = float(res.slope)
        if res.stderr and res.stderr > 0:
            t_slope = float(res.slope / res.stderr)
            sup_passed = not (slope < 0 and t_slope <= -2)
        else:
            sup_passed = not (slope < 0)
    supporting = {"name": "OLS slope of short-direction unusual move on |forecast| (fails if < 0 with t <= -2)",
                  "value": slope, "passed": sup_passed}

    main = {"name": main_name, "value": mean_u,
            "statistic": ({"name": "t of the mean, cases summed per day", "value": t_main}
                          if t_main is not None else None),
            "threshold": threshold_txt}

    reading = ("Cases are grid cells at positions 0, 20, 40, ... of each window with forecast < 0 at the "
               "starting bar and a close 20 bars later in the same window; the drift is the coin's mean "
               "return over all such grid cells of all its windows; t uses deviations summed per UTC day "
               "(clustered standard error); the slope's t is ordinary OLS; fewer than 20 case days gives "
               "'not observable' per the workflow's minimum-count rule; a supporting check that cannot be "
               "computed does not count as passed.")

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} distinct case days, below the plan's minimum of 20."
    elif t_main is None:
        status = "inconclusive"
        decided = "The t of the mean could not be computed (no spread across case days)."
    elif mean_u > 0 and t_main >= 2:
        if sup_passed is True:
            status = "confirmed"
            decided = ("Mean short-direction unusual move above 0 with t >= 2 over at least 20 case days, "
                       "and the slope on |forecast| is not negative with t <= -2.")
        else:
            status = "inconclusive"
            decided = ("Confirm-strength main measure but the supporting check fails (or cannot be "
                       "computed), which the plan calls inconclusive.")
    elif mean_u < 0 and t_main <= -2:
        status = "rejected"
        decided = "Mean short-direction unusual move below 0 with t <= -2 over at least 20 case days."
    else:
        status = "inconclusive"
        decided = "The t of the mean lies between -2 and 2 with at least 20 case days."

    return {
        "status": status,
        "situation_check": situation_check,
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
