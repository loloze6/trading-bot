import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    BAND = 2.0
    MIN_CASES = 30
    MIN_DAYS = 20
    RAW = "debug_info.components.broken_low.last_history_value"

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            reg = df["regime"].astype(str).values if "regime" in df.columns else np.array([""] * len(df))
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").values
            else:
                raw = np.full(len(df), np.nan)
            active = f != 0
            # situation: detector's count rule (touches >= 3 -> 'trending') holds and a
            # tested swing-low level stands above the close (raw proximity value present and > 0)
            situ = (reg == "trending") & np.isfinite(raw) & (raw > 0)
            n_active += int(active.sum())
            n_agree += int((active & situ & (f < 0)).sum())
    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.90)

    main_name = "mean unusual 5-bar move, short direction, per case"
    thr = "confirm: mean > 0 with day-clustered t >= 2 over >= 30 cases and >= 20 days, slope > 0; reject: mean < 0 with t <= -2"
    reading = ("Situation bars are read as the detector's regime 'trending' (its rule is touches >= 3; the detector's count "
               "is not recorded) with a recorded positive broken_low raw value (a swing-low level above the close), on the short side; "
               "a case is the first short bet (forecast magnitude rising >= 2 points from its lowest level since the last bet) in each "
               "5-bar grid cell from each window's first row, its 5-bar return dropped if it leaves the window; the day-clustered t uses "
               "per-day summed deviations with a D/(D-1) correction; the slope is the OLS slope of the unusual move on |forecast| at the signal bar.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the active bars are short bars below a 3+-touch swing-low level "
                           "(detector regime 'trending' with a positive broken_low value): the config does not do what the Fidelity says."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    # coin drift: mean non-overlapping 5-bar return over all windows
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    rets.append(c[p + H] / c[p] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []  # (day, unusual, |forecast|)
    for coin, wins in bars.items():
        if not np.isfinite(drift.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            c = pd.to_numeric(df["close"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            # bets
            bet = np.zeros(n, dtype=bool)
            side = 0
            trough = 0.0
            for i in range(n):
                s = int(np.sign(f[i]))
                a = abs(f[i])
                if s == 0:
                    side, trough = 0, 0.0
                    continue
                if s != side:
                    side, trough = s, 0.0
                else:
                    trough = min(trough, a)
                if a - trough >= BAND:
                    bet[i] = True
                    trough = a
            # one case per grid cell, short bets only
            for start in range(0, n, H):
                end = min(start + H, n)
                idx = [i for i in range(start, end) if bet[i] and f[i] < 0]
                if not idx:
                    continue
                t = idx[0]
                if t + H >= n:
                    continue
                if not (np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0):
                    continue
                r = c[t + H] / c[t] - 1.0
                unusual = -(r - drift[coin])
                day = ts.iloc[t]
                day = str(day.date()) if pd.notna(day) else f"{coin}-{w}-{t}"
                cases.append((day, float(unusual), float(abs(f[t]))))

    n_cases = len(cases)
    days = sorted(set(d for d, _, _ in cases))
    n_days = len(days)
    counts = {"cases": n_cases, "distinct days": n_days}

    mean = None
    tval = None
    slope = None
    if n_cases > 0:
        x = np.array([u for _, u, _ in cases])
        a = np.array([q for _, _, q in cases])
        mean = float(x.mean())
        dev = pd.Series(x - mean).groupby([d for d, _, _ in cases]).sum().values
        D = len(dev)
        if D > 1:
            var = (dev ** 2).sum() * D / (D - 1)
            se = np.sqrt(var) / n_cases
            tval = float(mean / se) if se > 0 else None
        if n_cases > 1 and np.var(a) > 0:
            slope = float(np.cov(a, x, ddof=1)[0, 1] / np.var(a, ddof=1))

    slope_pass = None if slope is None else bool(slope > 0)

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = f"The plan's minimum of {MIN_CASES} cases and {MIN_DAYS} distinct days is not reached ({n_cases} cases, {n_days} days)."
    elif tval is None:
        status = "inconclusive"
        decided = "The t of the mean unusual move could not be computed, so neither the confirm nor the reject rule is met."
    elif mean > 0 and tval >= 2 and slope_pass:
        status = "confirmed"
        decided = "The mean unusual move is above 0 with t >= 2 over at least 30 cases and the supporting slope is positive."
    elif mean > 0 and tval >= 2:
        status = "inconclusive"
        decided = "A confirming t with a supporting slope that is not positive is inconclusive."
    elif mean < 0 and tval <= -2:
        status = "rejected"
        decided = "The mean unusual move is below 0 with t <= -2 over at least 30 cases: the breaks snap back."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean,
            "statistic": None if tval is None else {"name": "t of the mean, cases of one day summed", "value": tval},
            "threshold": thr,
        },
        "supporting_check": {"name": "slope of unusual move on |forecast|", "value": slope, "passed": slope_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
