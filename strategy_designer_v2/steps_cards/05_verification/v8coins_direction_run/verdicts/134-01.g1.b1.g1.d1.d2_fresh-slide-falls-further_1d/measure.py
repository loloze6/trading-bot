import numpy as np
import pandas as pd


def measure(bars):
    HORIZON = 20
    BAND = 2.0
    MIN_CASES = 30

    # ---------- 1. Situation check ----------
    # The plan's situation: bar t-2's one-day return, in 20-day usual moves, is -2 or less,
    # and close[t] < close[t-2]. The expected side is short (the outcome is a fall).
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            if len(df) == 0:
                continue
            c = df["close"].astype(float).values
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            r1 = pd.Series(c).pct_change()
            sd_incl = r1.rolling(20, min_periods=20).std()
            sd_excl = sd_incl.shift(1)
            z_incl = (r1 / sd_incl).values
            z_excl = (r1 / sd_excl).values
            for t in range(len(df)):
                if f[t] == 0:
                    continue
                if t < 2:
                    # Fall day lies in warm-up: not computable from the record, left out.
                    continue
                zi, ze = z_incl[t - 2], z_excl[t - 2]
                if np.isnan(zi) and np.isnan(ze):
                    continue
                n_active += 1
                fall_ok = (not np.isnan(zi) and zi <= -2.0) or (not np.isnan(ze) and ze <= -2.0)
                slide_ok = c[t] < c[t - 2]
                if fall_ok and slide_ok and f[t] < 0:
                    n_agree += 1

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "mean short-direction 20-bar excess move per case (cases of one day pooled), before costs"
    main_thr = "confirm: mean > 0 with t >= 2 over at least 30 cases and slope > 0; reject: mean < 0 with t <= -2 over at least 30 cases"
    reading = ("Situation recomputed from closes (20-day std of daily returns ending at, or just before, the fall day, either accepted; "
               "bars whose fall day is in warm-up left out); a case is a holding-period short bet (forecast falling by >= 2 points below "
               "its least-negative level since the last bet, from 0 after a flat), first bet per 20-bar grid cell of each window, "
               "with a full 20-bar return inside the window; drift is the coin's mean non-overlapping 20-bar return over all its windows; "
               "t pools the cases of one day (day-clustered standard error); the size of the forecast at entry is |forecast|; "
               "the 'falling calm' regime is not refiltered since the forecast is only active there by code.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"cases": None},
            "decided_by": ("Fewer than 90% of the bars with a nonzero forecast are short bars where bar t-2's one-day return is "
                           "-2 usual moves or less and the close is below bar t-2's close"
                           if agreement is not None else "No active bar could be checked against the plan's situation"),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    # Drift per coin: mean non-overlapping 20-bar return over all windows.
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            c = df["close"].astype(float).values
            for p in range(0, len(c) - HORIZON, HORIZON):
                rets.append(c[p + HORIZON] / c[p] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []  # (day, excess, size)
    for coin, wins in bars.items():
        if np.isnan(drift.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).values
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            ref = 0.0
            seen_cells = set()
            for t in range(len(df)):
                mag = -f[t] if f[t] < 0 else 0.0
                if mag == 0.0:
                    ref = 0.0
                    continue
                if mag - ref >= BAND:
                    ref = mag
                    cell = t // HORIZON
                    if cell in seen_cells:
                        continue
                    seen_cells.add(cell)
                    if t + HORIZON >= len(c):
                        continue
                    r = c[t + HORIZON] / c[t] - 1.0
                    exc = -(r - drift[coin])
                    if not np.isfinite(exc):
                        continue
                    day = ts.iloc[t].floor("D") if pd.notna(ts.iloc[t]) else None
                    cases.append((day, float(exc), float(mag)))
                else:
                    ref = min(ref, mag)

    n = len(cases)
    days = len(set(d for d, _, _ in cases))
    counts = {"cases": n, "days": days}

    if n == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": {"name": "OLS slope of short excess move on |forecast| at entry", "value": None, "passed": None},
            "counts": counts,
            "decided_by": "Fewer than 30 cases (none): the plan's minimum count is not reached.",
            "reading": reading,
        }

    x = np.array([e for _, e, _ in cases])
    s = np.array([m for _, _, m in cases])
    mean = float(x.mean())
    dev = pd.Series(x - mean).groupby([str(d) for d, _, _ in cases]).sum().values
    D = len(dev)
    t_stat = None
    if D > 1:
        var = (dev ** 2).sum() / n ** 2 * D / (D - 1)
        se = np.sqrt(var)
        t_stat = float(mean / se) if se > 0 else None

    slope = None
    if n > 1 and np.var(s) > 0:
        slope = float(np.polyfit(s, x, 1)[0])
    slope_ok = (slope is not None and slope > 0)

    if n < MIN_CASES:
        status = "not observable"
        decided = f"Only {n} cases, fewer than the plan's minimum of 30."
    elif t_stat is not None and mean > 0 and t_stat >= 2 and slope_ok:
        status = "confirmed"
        decided = "Mean short-direction excess move above 0 with t >= 2 over at least 30 cases, and the slope on forecast size above 0."
    elif t_stat is not None and mean < 0 and t_stat <= -2:
        status = "rejected"
        decided = "Mean short-direction excess move below 0 with t <= -2 over at least 30 cases."
    elif t_stat is not None and mean > 0 and t_stat >= 2 and not slope_ok:
        status = "inconclusive"
        decided = "A confirming main measure whose slope on forecast size is not above 0 is inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (or cannot be computed): inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": mean,
                         "statistic": {"name": "t of the mean, cases of one day pooled", "value": t_stat},
                         "threshold": main_thr},
        "supporting_check": {"name": "OLS slope of short excess move on |forecast| at entry", "value": slope,
                             "passed": bool(slope_ok)},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
