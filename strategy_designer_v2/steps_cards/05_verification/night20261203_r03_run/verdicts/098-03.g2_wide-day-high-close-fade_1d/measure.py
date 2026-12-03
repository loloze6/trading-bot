import numpy as np
import pandas as pd


def measure(bars):
    H = 2
    FC = "forecast"
    TOL = 1e-12

    # ---------- 1. Situation check: close in the top quarter of the day's range, short side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            hi = pd.to_numeric(df["high"], errors="coerce").to_numpy(float)
            lo = pd.to_numeric(df["low"], errors="coerce").to_numpy(float)
            cl = pd.to_numeric(df["close"], errors="coerce").to_numpy(float)
            fc = pd.to_numeric(df[FC], errors="coerce").to_numpy(float)
            rng = hi - lo
            with np.errstate(divide="ignore", invalid="ignore"):
                loc_high = np.where(rng > 0, (hi - cl) / rng, np.nan)
            situ = np.isfinite(loc_high) & (loc_high <= 0.25 + 1e-9)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "t of the slope of excess 2-bar return on abs(forecast), deviations summed per day"
    threshold = "confirm if t <= -2 (with mean excess <= 0); reject if t >= +2; otherwise inconclusive"
    reading = ("Close location is (high - close) / (high - low) with a zero-range day not in the situation; "
               "the slope's t uses an OLS slope with a day-clustered standard error (each day's sum of "
               "(x - mean x) x residual, small-sample factor G/(G-1)); holding is each coin's mean 2-bar return "
               "over the non-overlapping grid of all its windows; a day is the UTC date of the case bar; and "
               "fewer than 40 case-days is reported as not observable.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active, "independent case-days": None},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are short bars closing in the top "
                           "quarter of the day's range, as the Fidelity's situation and side require."
                           if n_active > 0 else "The record has no bar with a non-zero forecast."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            cl = pd.to_numeric(df["close"], errors="coerce").to_numpy(float)
            fc = pd.to_numeric(df[FC], errors="coerce").to_numpy(float)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            for i in range(0, n - H, H):
                c0, c1 = cl[i], cl[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] < 0 and not pd.isna(ts.iloc[i]):
                    coin_cases.append((ts.iloc[i].strftime("%Y-%m-%d"), abs(fc[i]), r))
        if not grid_rets:
            continue
        hold = float(np.mean(grid_rets))
        for d, x, r in coin_cases:
            rows.append((d, x, r - hold))

    n_cases = len(rows)
    days = sorted(set(r[0] for r in rows))
    n_days = len(days)
    counts = {"independent case-days": n_days, "cases": n_cases}

    mean_excess = float(np.mean([r[2] for r in rows])) if n_cases > 0 else None
    supp_pass = (mean_excess <= 0) if mean_excess is not None else None
    supporting = {"name": "mean excess 2-bar return over all cases <= 0",
                  "value": mean_excess, "passed": supp_pass}

    slope = None
    t = None
    if n_cases >= 3:
        d_arr = np.array([r[0] for r in rows])
        x = np.array([r[1] for r in rows], float)
        y = np.array([r[2] for r in rows], float)
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        if sxx > 0:
            slope = float(np.sum(xc * (y - y.mean())) / sxx)
            intercept = y.mean() - slope * x.mean()
            e = y - intercept - slope * x
            s = pd.Series(xc * e).groupby(d_arr).sum().to_numpy()
            G = len(s)
            if G > 1:
                var = (G / (G - 1)) * float(np.sum(s ** 2)) / sxx ** 2
                if var > 0:
                    t = float(slope / np.sqrt(var))

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "slope t, day-clustered", "value": t} if t is not None else None),
            "threshold": threshold}
    sit = {"agreement": agreement, "passed": True}

    if n_days < 40:
        return {"status": "not observable", "situation_check": sit, "main_measure": main,
                "supporting_check": supporting, "counts": counts,
                "decided_by": f"Only {n_days} independent case-days, fewer than the plan's minimum of 40.",
                "reading": reading}

    if t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in abs(forecast) or one day only)."
    elif t <= -2 and supp_pass:
        status = "confirmed"
        decided = "The slope's t is -2 or less and the mean excess 2-bar return is 0 or below."
    elif t <= -2:
        status = "inconclusive"
        decided = "The slope's t is -2 or less but the mean excess 2-bar return is positive (supporting check fails)."
    elif t >= 2:
        status = "rejected"
        decided = "The slope's t is +2 or more."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and +2."

    return {"status": status, "situation_check": sit, "main_measure": main,
            "supporting_check": supporting, "counts": counts,
            "decided_by": decided, "reading": reading}
