import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    T_CONF = 2.0
    MIN_CASES = 100
    MIN_DAYS = 60

    # ---------- 1. Situation check: an up day (close > open), long side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce")
            o = pd.to_numeric(df["open"], errors="coerce")
            c = pd.to_numeric(df["close"], errors="coerce")
            active = f.notna() & (f != 0)
            up_day = (c > o) & o.notna() & c.notna()
            agree = active & up_day & (f > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = bool(agreement >= 0.90)
    else:
        agreement = None
        passed = True  # nothing active to disagree; the minimum counts decide

    main_name = ("slope of the 3-bar return after the case minus the coin's mean 3-bar "
                 "return, regressed on the case's forecast")
    threshold = "slope t >= 2 (with supporting check) confirms; t <= -2 rejects; else inconclusive"
    sup_name = "forecast-weighted mean excess 3-bar return over all cases > 0"
    reading = ("The situation is an up day read from prices (close > open, as the detector's "
               "drop = 0 and body > 0 rule), long side; a case is the first bar with forecast > 0 "
               "in each 3-bar grid cell counted from each window's first row, kept only when its "
               "3-bar return lies inside the window; the coin's mean 3-bar return is over the "
               "non-overlapping grid samples of all its windows; the slope's t is a day-clustered "
               "(cases' score terms summed per day, G/(G-1) corrected) OLS t; the plan's "
               "'fewer than 100 cases or 60 distinct days' minimum is applied as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None,
                             "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": (f"Only {agreement:.1%} of the {n_active} bars with a non-zero forecast "
                           "are up days (close above open) with a positive forecast, below the 90 % "
                           "needed for the plan's up-day, long-only situation."),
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
            d = df.reset_index(drop=True)
            c = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            f = pd.to_numeric(d["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            # coin's normal drift: non-overlapping grid samples
            for p in range(0, n - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] != 0:
                    grid_rets.append(c[p + H] / c[p] - 1.0)
            # cases: first forecast > 0 in each grid cell
            seen = set()
            for p in range(n):
                if not (np.isfinite(f[p]) and f[p] > 0):
                    continue
                cell = p // H
                if cell in seen:
                    continue
                seen.add(cell)
                if p + H >= n:
                    continue
                if not (np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] != 0):
                    continue
                coin_cases.append((ts.iloc[p].normalize(), float(f[p]),
                                   c[p + H] / c[p] - 1.0))
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))
        for day, fc, r in coin_cases:
            rows.append((coin, day, fc, r - drift))

    n_cases = len(rows)
    if n_cases:
        cases = pd.DataFrame(rows, columns=["coin", "day", "f", "ex"])
        n_days = int(cases["day"].nunique())
    else:
        cases = None
        n_days = 0

    slope = None
    t = None
    wmean = None
    if n_cases >= 2:
        x = cases["f"].to_numpy(float)
        y = cases["ex"].to_numpy(float)
        xm = x.mean()
        sxx = float(((x - xm) ** 2).sum())
        if sxx > 0:
            slope = float(((x - xm) * (y - y.mean())).sum() / sxx)
            a = y.mean() - slope * xm
            e = y - a - slope * x
            score = pd.Series((x - xm) * e).groupby(cases["day"].to_numpy()).sum()
            G = len(score)
            if G >= 2:
                var = (G / (G - 1)) * float((score ** 2).sum()) / sxx ** 2
                if var > 0:
                    t = float(slope / np.sqrt(var))
        sw = float(x.sum())
        if sw > 0:
            wmean = float((x * y).sum() / sw)

    sup_pass = None if wmean is None else bool(wmean > 0)
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided_by = (f"The plan's minimum of 100 cases and 60 distinct days is not reached "
                      f"({n_cases} cases on {n_days} days).")
    elif t is None:
        status = "inconclusive"
        decided_by = "The slope's t cannot be computed (no spread in the forecast or one day), so neither confirm nor reject is met."
    elif t >= T_CONF and sup_pass:
        status = "confirmed"
        decided_by = "The slope's t is 2 or more and the forecast-weighted mean excess return is above 0."
    elif t <= -T_CONF:
        status = "rejected"
        decided_by = "The slope's t is -2 or less."
    elif t >= T_CONF:
        status = "inconclusive"
        decided_by = "The slope's t is 2 or more but the supporting check fails (weighted mean excess return not above 0)."
    else:
        status = "inconclusive"
        decided_by = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement),
                            "passed": bool(passed)},
        "main_measure": {"name": main_name,
                         "value": slope,
                         "statistic": None if t is None else {"name": "OLS slope t, day-clustered", "value": t},
                         "threshold": threshold},
        "supporting_check": {"name": sup_name, "value": wmean, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
