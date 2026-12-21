import numpy as np
import pandas as pd


def measure(bars):
    H = 20
    BAND = 2.0
    MIN_CASES = 30

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    coin_frames = {}
    for coin, wins in bars.items():
        coin_frames[coin] = {}
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True).copy()
            d["forecast"] = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            d["close"] = pd.to_numeric(d["close"], errors="coerce")
            coin_frames[coin][w] = d

            c = d["close"]
            ret = c / c.shift(1) - 1.0
            vol_incl = ret.rolling(20, min_periods=20).std(ddof=1)
            vol_excl = vol_incl.shift(1)
            fs_incl = ret / vol_incl
            fs_excl = ret / vol_excl
            # fall on bar t-2 of at least 2 usual daily moves (either vol convention)
            fall_ok = (fs_incl.shift(2) <= -2.0) | (fs_excl.shift(2) <= -2.0)
            fall_known = fs_incl.shift(2).notna() | fs_excl.shift(2).notna()
            next_ok = c.shift(1) < c.shift(2)
            slide_ok = c < c.shift(2)
            known = fall_known & c.shift(2).notna() & c.shift(1).notna() & c.notna()
            situ = fall_ok & next_ok & slide_ok

            active = (d["forecast"] != 0) & known
            n_active += int(active.sum())
            n_agree += int((active & situ & (d["forecast"] < 0)).sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    reading = ("Situation recomputed from closes inside each window (fall of bar t-2 scaled by the std of 20 daily "
               "returns ending at t-2 or at t-3, either accepted; active bars without enough history left out); "
               "a case is the first short bet (rise of |forecast| of at least 2 points) in each 20-bar grid cell of "
               "its window, weighted by |forecast| at that bar, with its 20-bar return from the signal close inside "
               "the window; drift is the coin's mean 20-bar grid return over all its windows; the t clusters cases "
               "by UTC day; the supporting check compares unweighted means of cases strictly above vs strictly "
               "below the median |forecast|.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": "forecast-weighted mean excess 20-day short return",
                             "value": None, "statistic": None,
                             "threshold": "t >= 2 confirms (with check), t <= -2 rejects"},
            "supporting_check": None,
            "counts": {"cases": None},
            "decided_by": ("Fewer than 90% of active bars are short bars of the plan's situation (sharp fall at t-2, "
                           "close t-1 and close t below the fall day's close): the config does not trade the stated situation."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    cases = []  # (day, weight, excess_short)
    for coin, wins in coin_frames.items():
        # coin's normal drift: mean of non-overlapping 20-bar returns over all windows
        grid_rets = []
        for w, d in wins.items():
            c = d["close"].values
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    grid_rets.append(c[i + H] / c[i] - 1.0)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w, d in wins.items():
            f = d["forecast"].values
            c = d["close"].values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            ref = 0.0
            bets = []
            for i in range(n):
                mag = -f[i] if f[i] < 0 else 0.0
                if mag <= 0:
                    ref = 0.0
                    continue
                if mag - ref >= BAND:
                    bets.append(i)
                    ref = mag
                else:
                    ref = min(ref, mag)
            seen_cells = set()
            for i in bets:
                cell = i // H
                if cell in seen_cells:
                    continue
                seen_cells.add(cell)
                if i + H >= n:
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                r = c[i + H] / c[i] - 1.0
                excess_short = -(r - drift)
                day = ts.iloc[i].floor("D")
                cases.append((day, abs(float(f[i])), float(excess_short)))

    n_cases = len(cases)
    threshold_txt = ("confirm: weighted mean > 0 with t >= 2 and check passes; reject: t <= -2; "
                     "otherwise inconclusive; fewer than 30 cases: not observable")

    if n_cases == 0:
        days_n = 0
    else:
        days_n = len(set(x[0] for x in cases))

    if n_cases < MIN_CASES:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
            "main_measure": {"name": "forecast-weighted mean excess 20-day short return",
                             "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"cases": int(n_cases), "days": int(days_n)},
            "decided_by": f"Only {n_cases} cases over all coins and windows, fewer than the plan's minimum of 30.",
            "reading": reading,
        }

    days = np.array([x[0] for x in cases])
    wts = np.array([x[1] for x in cases], dtype=float)
    xs = np.array([x[2] for x in cases], dtype=float)
    sw = wts.sum()
    m = float((wts * xs).sum() / sw)
    dev = pd.Series(wts * (xs - m)).groupby(pd.Series(days)).sum().values
    G = len(dev)
    t = None
    if G > 1:
        var = (dev ** 2).sum() / sw ** 2 * G / (G - 1)
        se = np.sqrt(var)
        t = float(m / se) if se > 0 else None

    med = float(np.median(wts))
    hi = xs[wts > med]
    lo = xs[wts < med]
    if len(hi) > 0 and len(lo) > 0:
        diff = float(hi.mean() - lo.mean())
        check_pass = diff > 0
    else:
        diff = None
        check_pass = False

    if t is not None and t >= 2 and m > 0:
        if check_pass:
            status = "confirmed"
            decided = "The weighted mean excess short return is positive with t of 2 or more and the supporting check passes."
        else:
            status = "inconclusive"
            decided = "The main measure meets the confirm rule but the supporting check fails."
    elif t is not None and t <= -2:
        status = "rejected"
        decided = "The weighted mean excess short return has t of -2 or less: the coins rose more than their drift after the signals."
    else:
        status = "inconclusive"
        decided = "The t of the weighted mean excess short return is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {"name": "forecast-weighted mean excess 20-day short return",
                         "value": m,
                         "statistic": {"name": "t of weighted mean, clustered by day", "value": t},
                         "threshold": threshold_txt},
        "supporting_check": {"name": "mean excess short return, |forecast| above median minus below median",
                             "value": diff, "passed": bool(check_pass)},
        "counts": {"cases": int(n_cases), "days": int(G),
                   "cases above median": int(len(hi)), "cases below median": int(len(lo))},
        "decided_by": decided,
        "reading": reading,
    }
