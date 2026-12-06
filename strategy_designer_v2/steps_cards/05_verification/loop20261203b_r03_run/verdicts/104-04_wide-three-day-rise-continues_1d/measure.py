import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    MIN_CASES = 30

    def _num(s):
        return pd.to_numeric(s, errors="coerce")

    # ---------- 1. Situation check: close above the close 3 bars earlier, long side ----------
    active_total = 0
    active_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True) if "timestamp" in df.columns else df.reset_index(drop=True)
            close = _num(d["close"]).values
            fc = _num(d["forecast"]).values
            n = len(d)
            for i in range(n):
                f = fc[i]
                if not np.isfinite(f) or f == 0:
                    continue
                if i < 3 or not (np.isfinite(close[i]) and np.isfinite(close[i - 3])):
                    continue  # situation not computable inside the window: left out
                active_total += 1
                if close[i] > close[i - 3] and f > 0:
                    active_agree += 1

    agreement = (active_agree / active_total) if active_total > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    reading = ("Situation computed as close[t] > close[t-3] inside each window (the first 3 bars of a window, where it "
               "cannot be computed, are left out of the check) with the long side; the coin's mean 5-bar return is taken "
               "over all non-overlapping grid bars of all its windows; the plan's 'fewer than 30 cases' rule is reported "
               "as not observable, per the workflow's minimum-count rule.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement) if agreement is not None else None, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": int(active_total)},
            "decided_by": ("Fewer than 90 % of the active bars are bars where the close is above the close 3 bars earlier "
                           "with a positive (long) forecast, as the plan's Fidelity situation requires"
                           if active_total > 0 else
                           "No active bar could be checked against the plan's situation (close above the close 3 bars earlier, long)."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    case_x, case_y = [], []
    for coin, wins in bars.items():
        grid_rets, grid_fc = [], []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True) if "timestamp" in df.columns else df.reset_index(drop=True)
            close = _num(d["close"]).values
            fc = _num(d["forecast"]).values
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                grid_rets.append(c1 / c0 - 1.0)
                grid_fc.append(fc[i])
        if len(grid_rets) == 0:
            continue
        grid_rets = np.asarray(grid_rets, dtype=float)
        grid_fc = np.asarray(grid_fc, dtype=float)
        coin_mean = float(np.mean(grid_rets))
        sel = np.isfinite(grid_fc) & (grid_fc > 0)
        case_x.extend(grid_fc[sel].tolist())
        case_y.extend((grid_rets[sel] - coin_mean).tolist())

    x = np.asarray(case_x, dtype=float)
    y = np.asarray(case_y, dtype=float)
    n_cases = int(len(x))

    slope = None
    slope_t = None
    if n_cases >= 3 and np.std(x) > 0:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        if lr.stderr is not None and np.isfinite(lr.stderr) and lr.stderr > 0:
            slope_t = float(lr.slope / lr.stderr)

    mean_ex = float(np.mean(y)) if n_cases > 0 else None
    mean_t = None
    if n_cases >= 2:
        sd = float(np.std(y, ddof=1))
        if sd > 0:
            mean_t = float(mean_ex / (sd / np.sqrt(n_cases)))
    support_pass = None if mean_t is None else bool(mean_ex > 0 and mean_t >= 2.0)

    main = {
        "name": "slope of excess 5-bar return on forecast (forecast > 0 grid cases)",
        "value": slope,
        "statistic": {"name": "OLS slope t", "value": slope_t} if slope_t is not None else None,
        "threshold": "confirm if slope t >= 2 (with supporting check); reject if slope t <= -2",
    }
    supporting = {
        "name": "mean excess 5-bar return of the cases, t >= 2",
        "value": mean_ex,
        "passed": support_pass,
    }
    counts = {"grid cases with a positive forecast": n_cases}
    sit = {"agreement": float(agreement), "passed": True}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_cases} grid cases with a positive forecast, fewer than the plan's minimum of 30."
    elif (slope_t is not None and slope_t <= -2.0) or (mean_t is not None and mean_t <= -2.0):
        status = "rejected"
        decided = ("Reject rule met: the slope's t is -2 or less, or the mean excess return of the cases has a t of -2 or less.")
    elif slope_t is not None and slope_t >= 2.0 and support_pass:
        status = "confirmed"
        decided = "Confirm rule met: the slope's t is 2 or more and the mean excess return is above 0 with a t of 2 or more."
    else:
        status = "inconclusive"
        decided = ("Inconclusive rule: the slope's t lies between -2 and 2, or a positive slope's mean-excess check fails, "
                   "and no reject rule is met.")

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
