import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    MIN_DAYS = 30
    RAW = "debug_info.components.scaled_rise.last_history_value"

    # ---------- 1. Situation check: scaled up day (raw scaled rise > 0), long side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            close = pd.to_numeric(d["close"], errors="coerce")
            # Fallback when the raw value is not recorded: the sign of the day's return
            # (the scaled rise has the sign of the 1-day return, the volatility is positive).
            ret1 = close / close.shift(1) - 1.0
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
                raw = raw.where(raw.notna(), ret1)
            else:
                raw = ret1
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw > 0) & (fc > 0)
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean unusual 5-bar move of the cases (return minus coin's mean 5-bar return)"
    threshold = "t >= 2 over at least 30 case-days to confirm (with slope > 0); t <= -2 over at least 30 case-days to reject"
    sup_name = "least-squares slope of per-case unusual 5-bar move on the forecast"
    reading = ("A case is a bar at positions 0, 5, 10, ... of each window with forecast > 0 and a close 5 bars later in the "
               "same window, the coin's drift is the mean 5-bar return on the same grid over all its windows, the t uses a "
               "standard error clustered by UTC day (case deviations summed per day), and the plan's 'fewer than 30 "
               "case-days' is reported as 'not observable' per the workflow's minimum-count rule.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are scaled up days held long, "
                           "as the plan's situation (a one-day rise in usual swings, long) requires."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    case_x, case_f, case_day = [], [], []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for i in range(0, n - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] > 0:
                    coin_cases.append((r, fc[i], ts.iloc[i].floor("D")))
        if not grid_rets:
            continue
        drift = float(np.mean(grid_rets))
        for r, f, day in coin_cases:
            case_x.append(r - drift)
            case_f.append(f)
            case_day.append(day)

    n_cases = len(case_x)
    x = np.asarray(case_x, dtype=float)
    f = np.asarray(case_f, dtype=float)
    n_days = int(len(set(case_day))) if n_cases else 0

    mean_val = float(x.mean()) if n_cases else None
    t_val = None
    if n_cases >= 2 and n_days >= 2:
        dev = pd.Series(x - x.mean()).groupby(pd.Series(case_day)).sum().to_numpy()
        D = len(dev)
        var = (D / (D - 1)) * float(np.sum(dev ** 2)) / (n_cases ** 2)
        se = np.sqrt(var)
        if se > 0:
            t_val = float(mean_val / se)

    slope = None
    if n_cases >= 2 and np.unique(f).size >= 2:
        slope = float(stats.linregress(f, x).slope)
    slope_pass = None if slope is None else bool(slope > 0)

    counts = {"case-days": n_days, "cases": int(n_cases)}
    main = {"name": main_name, "value": mean_val,
            "statistic": None if t_val is None else {"name": "t of the mean, cases of one day summed", "value": t_val},
            "threshold": threshold}
    sup = {"name": sup_name, "value": slope, "passed": slope_pass}

    if n_days < MIN_DAYS or t_val is None:
        status = "not observable"
        decided = f"Only {n_days} case-days, fewer than the plan's minimum of 30 case-days."
    elif t_val >= 2 and slope_pass:
        status = "confirmed"
        decided = "The main measure has t >= 2 over at least 30 case-days and the supporting slope is above 0."
    elif t_val <= -2:
        status = "rejected"
        decided = "The main measure has t <= -2 over at least 30 case-days."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "The main measure has t >= 2 but the supporting slope is 0 or below (or undefined), which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The main measure's t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
