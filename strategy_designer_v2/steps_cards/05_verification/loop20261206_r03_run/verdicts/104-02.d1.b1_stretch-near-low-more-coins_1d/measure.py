import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    LOC_P = 3

    # ---------- 1. Situation check: close below the middle of the 3-day high-low range, long side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            hi = d["high"].astype(float).rolling(LOC_P, min_periods=LOC_P).max()
            lo = d["low"].astype(float).rolling(LOC_P, min_periods=LOC_P).min()
            mid = (hi + lo) / 2.0
            close = d["close"].astype(float)
            fc = d["forecast"].astype(float)
            active = fc.notna() & (fc != 0) & mid.notna()
            situation = close < mid
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "OLS slope of excess 5-day return on forecast (forecast>0 bars, non-overlapping 5-bar grid)"
    threshold = "confirm: slope t >= 2 and mean excess > 0; reject: slope t <= -2; else inconclusive; at least 100 cases"
    reading_check = ("The location is rebuilt from prices as close < (3-bar max high + 3-bar min low)/2 with the current "
                     "bar included, inside each window, and the first two bars of a window (range not computable) are "
                     "left out of the agreement share")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"independent 5-bar cases": None, "active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars with the close below the "
                           "middle of the 3-day high-low range, as the plan's Fidelity requires."
                           if n_active > 0 else "No bar has a non-zero forecast, so the situation cannot be matched."),
            "reading": reading_check + ".",
        }

    # ---------- 2. Criterion ----------
    xs, ys = [], []
    for coin, wins in bars.items():
        # coin's grid samples over all windows (holding)
        all_rets = []
        cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = d["close"].astype(float).values
            fc = d["forecast"].astype(float).values
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] > 0:
                    cases.append((fc[i], r))
        if len(all_rets) == 0 or len(cases) == 0:
            continue
        mu = float(np.mean(all_rets))
        for f, r in cases:
            xs.append(f)
            ys.append(r - mu)

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n_cases = int(len(x))

    slope = None
    t_slope = None
    if n_cases >= 3 and np.std(x) > 0:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        t_slope = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None
    mean_ex = float(np.mean(y)) if n_cases > 0 else None
    sup_passed = None if mean_ex is None else bool(mean_ex > 0)

    reading = (reading_check + "; cases are the forecast>0 bars at positions 0,5,10,... of each window with a 5-bar "
               "return inside the window, the coin's mean 5-day return is taken on the same grid over all its windows, "
               "and the plan's 'at least 100 cases' minimum is applied as 'not observable' when unmet.")

    main = {
        "name": main_name,
        "value": slope,
        "statistic": None if t_slope is None else {"name": "OLS slope t", "value": t_slope},
        "threshold": threshold,
    }
    sup = {"name": "mean excess 5-day return of the cases (before costs) > 0", "value": mean_ex, "passed": sup_passed}
    counts = {"independent 5-bar cases": n_cases}

    if n_cases < 100:
        status = "not observable"
        decided = f"Only {n_cases} independent 5-bar cases, below the plan's minimum of 100."
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in the forecast), so neither confirm nor reject is met."
    elif t_slope >= 2 and mean_ex is not None and mean_ex > 0:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the mean excess return of the cases is above 0 (confirm rule)."
    elif t_slope <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less (reject rule)."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the mean excess return is at or below 0 (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
