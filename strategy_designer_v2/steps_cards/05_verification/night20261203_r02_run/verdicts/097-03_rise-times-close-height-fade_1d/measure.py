import numpy as np
import pandas as pd


def measure(bars):
    H = 2
    BAND = 2.0
    RAW = "debug_info.components.strong_close_rise.last_history_value"

    def fnum(x):
        if x is None:
            return None
        try:
            x = float(x)
        except Exception:
            return None
        return x if np.isfinite(x) else None

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(d["close"], errors="coerce").values
            prev = np.r_[np.nan, close[:-1]]
            up_price = close > prev
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce").values
            else:
                raw = np.full(len(d), np.nan)
            # situation: an up day scored by a positive product (raw > 0); fallback on prices where raw is missing
            situ = np.where(np.isfinite(raw), raw > 0, up_price)
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean 2-day unusual move of short cases (day-pooled)"
    threshold = "confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2"
    reading = ("Short bets are rises of -forecast by >= 2 points from its lowest level since the last bet (reset to 0 "
               "when flat), the first bet in each 2-bar grid cell of a window is the case, its return is close[t+2]/close[t]-1 "
               "inside the window, the drift is the coin's mean non-overlapping 2-bar return over all its windows, the day-pooled t "
               "uses per-day summed deviations with a D/(D-1) correction, the median split puts |forecast| above the median "
               "in the larger half and at or below it in the smaller half, and the plan's 30-day minimum gives 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": fnum(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"distinct days carrying cases": 0},
            "decided_by": ("Fewer than 90% of the active bars are up days (positive rise-times-close-height) "
                           "with a short forecast, so the config does not do what the Fidelity's situation and side say."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    cases = []  # (day, unusual move, |forecast|)
    for coin, wins in bars.items():
        # coin's normal 2-day drift over all windows, non-overlapping grid
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values
            for i in range(0, len(c) - H, H):
                r = c[i + H] / c[i] - 1.0
                if np.isfinite(r):
                    grid_rets.append(r)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            c = pd.to_numeric(d["close"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            days = ts.dt.floor("D").values
            n = len(d)
            bet = np.zeros(n, dtype=bool)
            ref = 0.0
            for i in range(n):
                f = fc[i]
                if f < 0:
                    m = -f
                    if m - ref >= BAND:
                        bet[i] = True
                        ref = m
                    else:
                        ref = min(ref, m)
                else:
                    ref = 0.0
            for start in range(0, n, H):
                idx = [j for j in range(start, min(start + H, n)) if bet[j]]
                if not idx:
                    continue
                t = idx[0]
                if t + H >= n:
                    continue
                r = c[t + H] / c[t] - 1.0
                if not np.isfinite(r):
                    continue
                u = -(r - drift)
                cases.append((days[t], float(u), float(abs(fc[t]))))

    n_cases = len(cases)
    day_list = [x[0] for x in cases]
    n_days = len(set(day_list))
    counts = {"distinct days carrying cases": int(n_days), "cases": int(n_cases)}

    mean_u = None
    tval = None
    if n_cases > 0:
        u = np.array([x[1] for x in cases])
        mean_u = float(u.mean())
        dev = pd.Series(u - mean_u).groupby(pd.Series(day_list)).sum().values
        D = len(dev)
        if D > 1:
            var = (D / (D - 1.0)) * float(np.sum(dev ** 2)) / (n_cases ** 2)
            if var > 0:
                tval = mean_u / np.sqrt(var)

    # supporting check
    sup_val = None
    sup_pass = None
    if n_cases > 0:
        a = np.array([x[2] for x in cases])
        u = np.array([x[1] for x in cases])
        med = float(np.median(a))
        big = u[a > med]
        small = u[a <= med]
        if len(big) > 0 and len(small) > 0:
            sup_val = float(big.mean() - small.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    if n_days < 30:
        status = "not observable"
        decided = f"Only {n_days} distinct days carry cases, below the plan's minimum of 30."
    elif tval is not None and mean_u is not None and mean_u > 0 and tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The mean unusual move is positive with t >= 2 and the larger-|forecast| half fades more than the smaller half."
    elif tval is not None and mean_u is not None and mean_u < 0 and tval <= -2:
        status = "rejected"
        decided = "The mean unusual move is negative with t <= -2."
    else:
        status = "inconclusive"
        if tval is not None and mean_u is not None and mean_u > 0 and tval >= 2:
            decided = "t >= 2 but the larger half does not fade more than the smaller half, which the plan calls inconclusive."
        else:
            decided = "The t lies between -2 and 2 (or cannot be computed), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": fnum(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": fnum(mean_u),
            "statistic": ({"name": "t of the mean, cases pooled by day", "value": fnum(tval)}
                          if fnum(tval) is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean unusual move, larger minus smaller |forecast| half",
            "value": fnum(sup_val),
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
