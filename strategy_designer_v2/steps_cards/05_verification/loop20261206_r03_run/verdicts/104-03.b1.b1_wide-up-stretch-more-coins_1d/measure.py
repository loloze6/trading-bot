import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    FC = "forecast"
    MIN_CASES = 100

    # ---------- 1. Situation check: close above its close 3 bars earlier, long side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d[FC], errors="coerce")
            r3 = close / close.shift(3) - 1.0
            active = fc.notna() & (fc != 0) & r3.notna()
            sit = (r3 > 0) & (fc > 0)
            n_active += int(active.sum())
            n_agree += int((active & sit).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    threshold_txt = ("confirm: slope > 0 with t >= 2 and forecast-weighted mean excess > 0; "
                     "reject: slope < 0 with t <= -2; otherwise inconclusive; at least 100 grid cases")
    main_name = "OLS slope of 5-bar excess return (vs coin holding) on forecast"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None,
                             "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are bars where the close is above "
                           "its close 3 bars earlier with a positive (long) forecast, as the Fidelity's situation requires."
                           if n_active > 0 else "No active bar with a computable 3-bar return was found."),
            "reading": ("Bars in a window's first 3 rows, where the 3-bar return cannot be computed inside the window, "
                        "are left out of the agreement share."),
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy()
            fc = pd.to_numeric(d[FC], errors="coerce").to_numpy()
            n = len(d)
            for i in range(0, n - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] > 0:
                    cases.append((r, fc[i]))
        if len(coin_rets) == 0:
            continue
        mu = float(np.mean(coin_rets))
        for r, f in cases:
            rows.append((r - mu, f))

    n_cases = len(rows)
    counts = {"grid cases with forecast > 0": n_cases}
    reading = ("Grid at positions 0,5,10,... of each window with the 5-bar return inside the window; the coin's "
               "holding mean is the mean of its grid 5-bar returns over all its windows; all grid bars with "
               "forecast > 0 are used, without a further regime filter; first 3 rows of a window are left out of "
               "the agreement share.")

    slope = t = wmean = None
    if n_cases >= 3:
        ex = np.array([r[0] for r in rows], dtype=float)
        f = np.array([r[1] for r in rows], dtype=float)
        if np.ptp(f) > 0:
            lr = stats.linregress(f, ex)
            slope = float(lr.slope)
            t = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None
        wmean = float(np.sum(ex * f) / np.sum(f)) if np.sum(f) > 0 else None

    sup_pass = None if wmean is None else bool(wmean > 0)

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_cases} grid cases with forecast > 0, below the plan's minimum of 100."
    elif slope is None or t is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed (no variation in the forecast)."
    elif slope > 0 and t >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope is positive with t >= 2 and the forecast-weighted mean excess return is above 0."
        else:
            status = "inconclusive"
            decided = "A positive slope with t >= 2 whose forecast-weighted mean excess return is not above 0."
        
    elif slope < 0 and t <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2: wider stretches are followed by smaller 5-day rises against holding."
    else:
        status = "inconclusive"
        decided = "The slope's |t| is below 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if t is None else {"name": "OLS t of slope", "value": t},
            "threshold": threshold_txt,
        },
        "supporting_check": {
            "name": "forecast-weighted mean 5-bar excess return > 0",
            "value": wmean,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
