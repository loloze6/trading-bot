import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    BAND = 2.0
    RAW = "debug_info.components.even_slide.last_history_value"

    # ---------- 1. Situation check ----------
    # The plan's situation is a 20-day net fall, and the expected side is short.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            raw = (pd.to_numeric(df[RAW], errors="coerce").values
                   if RAW in df.columns else np.full(len(df), np.nan))
            # 20-day return from the prices, inside the window only.
            r20 = np.full(len(df), np.nan)
            if len(df) > 20:
                r20[20:] = close[20:] / close[:-20] - 1.0
            for i in range(len(df)):
                if fc[i] == 0 or np.isnan(fc[i]):
                    continue
                n_active += 1
                if not np.isnan(raw[i]):
                    sit = raw[i] < 0
                elif not np.isnan(r20[i]):
                    sit = r20[i] < 0
                else:
                    sit = False
                if sit and fc[i] < 0:
                    n_agree += 1
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean excess short 10-bar return of short bets (before costs)"
    thr = "confirm if t >= 2 (with supporting check > 0); reject if t <= -2"
    if not passed:
        if agreement is None:
            decided = ("The forecast is never active, so no bar shows the plan's situation "
                       "(a 20-day fall) on its short side.")
        else:
            decided = ("Fewer than 90% of the active bars are 20-day-fall bars with a short forecast: "
                       "the config does not trade the plan's situation on its side.")
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"cases": 0, "distinct days": 0},
            "decided_by": decided,
            "reading": ("The situation is a negative raw component value "
                        "(the 20-day return from closes where it is not recorded), "
                        "and the expected side is short."),
        }

    # ---------- 2. Criterion ----------
    cases = []  # (coin, day, excess short return, |forecast|)
    for coin, wins in bars.items():
        # The coin's normal drift: the mean 10-bar return on the non-overlapping grid of all its windows.
        grid_rets = []
        prepared = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            for p in range(0, len(df) - H, H):
                if (not np.isnan(close[p]) and not np.isnan(close[p + H])
                        and close[p] > 0):
                    grid_rets.append(close[p + H] / close[p] - 1.0)
            prepared.append(df)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for df in prepared:
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)

            # Short bets: a rise of the short size of at least the band,
            # measured from its lowest level since the last bet.
            bet = np.zeros(n, dtype=bool)
            ref = 0.0
            for i in range(n):
                s = -fc[i] if fc[i] < 0 else 0.0
                if s <= 0:
                    ref = 0.0
                    continue
                ref = min(ref, s)
                if s - ref >= BAND:
                    bet[i] = True
                    ref = s

            # One case per grid cell: the first bet in each cell.
            for start in range(0, n, H):
                idx = [i for i in range(start, min(start + H, n)) if bet[i]]
                if not idx:
                    continue
                t = idx[0]
                if t + H >= n:
                    continue
                if np.isnan(close[t]) or np.isnan(close[t + H]) or close[t] <= 0:
                    continue
                ret = close[t + H] / close[t] - 1.0
                ex = -(ret - drift)
                day = ts.iloc[t].floor("D") if not pd.isna(ts.iloc[t]) else None
                cases.append((coin, day, ex, abs(fc[t])))

    n_cases = len(cases)
    days = sorted({c[1] for c in cases if c[1] is not None})
    n_days = len(days)
    counts = {"cases": n_cases, "distinct days": n_days}

    reading = ("A case is the first short bet in each 10-bar grid cell, counted from each window's "
               "first row, where a bet is a rise of the short forecast of at least 2 points from its "
               "lowest level since the last bet. The drift is the coin's mean 10-bar return on that "
               "grid over all its windows. The t uses a day-clustered standard error with a G/(G-1) "
               "correction. The larger half is the cases with |forecast| strictly above the median, "
               "and the smaller half is the rest. The plan's 'fewer than 30 cases or days' rule is "
               "reported as not observable.")

    if n_cases == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": passed},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": {"name": "larger-half minus smaller-half excess short return",
                                 "value": None, "passed": None},
            "counts": counts,
            "decided_by": "No case was found, below the plan's minimum of 30 cases on 30 distinct days.",
            "reading": reading,
        }

    x = np.array([c[2] for c in cases], dtype=float)
    mean = float(np.mean(x))
    dev = x - mean
    day_keys = [c[1] for c in cases]
    sums = pd.Series(dev).groupby(pd.Series([str(d) for d in day_keys])).sum().values
    G = len(sums)
    if G > 1:
        var = (G / (G - 1)) * np.sum(sums ** 2) / (n_cases ** 2)
        se = float(np.sqrt(var))
        tstat = float(mean / se) if se > 0 else None
    else:
        tstat = None

    # Supporting check: larger-forecast half minus smaller half.
    a = np.array([c[3] for c in cases], dtype=float)
    med = float(np.median(a))
    hi = x[a > med]
    lo = x[a <= med]
    if len(hi) > 0 and len(lo) > 0:
        diff = float(np.mean(hi) - np.mean(lo))
        sc_pass = bool(diff > 0)
    else:
        diff = None
        sc_pass = False

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided = (f"Minimum not reached: {n_cases} cases on {n_days} distinct days, "
                   f"against the plan's 30 of each.")
    elif tstat is not None and tstat >= 2 and sc_pass:
        status = "confirmed"
        decided = ("The mean excess short return has t >= 2, and the larger-forecast half beats "
                   "the smaller half.")
    elif tstat is not None and tstat <= -2:
        status = "rejected"
        decided = "The mean excess short return has t <= -2: the coins rebound against the short."
    elif tstat is not None and tstat >= 2:
        status = "inconclusive"
        decided = ("t >= 2, but the supporting check fails: the larger-forecast half does not beat "
                   "the smaller half.")
    else:
        status = "inconclusive"
        decided = "The t of the mean excess short return lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": {
            "name": main_name,
            "value": mean,
            "statistic": ({"name": "t of the mean, cases summed per day", "value": tstat}
                          if tstat is not None else None),
            "threshold": thr,
        },
        "supporting_check": {
            "name": "larger-half minus smaller-half excess short return (split at median |forecast|)",
            "value": diff,
            "passed": sc_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
