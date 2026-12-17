import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    PERIOD = 90
    SIDE = 2
    BAND = 0.02
    MIN_TESTS = 3
    BET_BAND = 2.0
    MIN_CASES = 30
    RAW = "debug_info.components.break_depth.last_history_value"

    def swing_low_flags(low):
        n = len(low)
        flags = np.zeros(n, dtype=bool)
        for i in range(SIDE, n - SIDE):
            neigh = np.r_[low[i - SIDE:i], low[i + 1:i + SIDE + 1]]
            if np.all(np.isfinite(neigh)) and np.isfinite(low[i]) and np.all(low[i] < neigh):
                flags[i] = True
        return flags

    def nearest_cluster_count(t, close, low, flags):
        # lookback: bars t-PERIOD .. t-1 (bar t excluded); a swing low at i needs i+SIDE <= t-1
        start = t - PERIOD
        end = t - 1 - SIDE
        if end < start:
            return 0
        idx = np.arange(start, end + 1)
        idx = idx[flags[idx]]
        if len(idx) == 0:
            return 0
        lows = low[idx]
        c = close[t]
        above = lows[lows >= c]
        if len(above) == 0:
            return 0
        L = above.min()
        return int(np.sum(np.abs(lows - L) / L <= BAND))

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            if len(df) == 0:
                continue
            close = df["close"].to_numpy(dtype=float)
            low = df["low"].to_numpy(dtype=float)
            fc = df["forecast"].to_numpy(dtype=float)
            raw = df[RAW].to_numpy(dtype=float) if RAW in df.columns else np.full(len(df), np.nan)
            flags = swing_low_flags(low)
            for t in range(len(df)):
                if not np.isfinite(fc[t]) or fc[t] == 0:
                    continue
                n_active += 1
                if t >= PERIOD:
                    in_sit = nearest_cluster_count(t, close, low, flags) >= MIN_TESTS
                else:
                    # not enough recorded history to rebuild the 90-bar cluster: use the raw component
                    in_sit = bool(np.isfinite(raw[t]) and raw[t] >= 0)
                if in_sit and fc[t] < 0:
                    n_agree += 1
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean excess 10-bar fall after short bets (return minus coin's mean 10-bar return, sign flipped)"
    threshold = "confirm t >= 2 with larger-|forecast| half falling more; reject t <= -2; at least 30 cases"
    reading = ("Situation rebuilt from prices as the swing-low cluster (2-bar pivots, +/-2 % of the lowest swing low "
               "at or above the close, bars t-90..t-1) holding >= 3 lows, falling back to the recorded raw "
               "break_depth (present and >= 0) on bars with under 90 bars of window history; cases are the first "
               "short bet per 10-bar grid cell of each window, the larger half is |forecast| strictly above the "
               "median and the smaller half the rest, and the plan's 'fewer than 30 cases' is treated as the "
               "minimum count (not observable).")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are short bars on which the close "
                           "sits at or below a 90-day swing-low cluster of 3 or more bounces."),
            "reading": reading,
        }

    # ---------- 2. coin drift: mean non-overlapping 10-bar return over all windows ----------
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            c = df["close"].to_numpy(dtype=float)
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    rets.append(c[p + H] / c[p] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------- 3. cases ----------
    cases = []  # (day, excess fall, |forecast|)
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            if len(df) == 0:
                continue
            c = df["close"].to_numpy(dtype=float)
            fc = df["forecast"].to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            side = 0
            ref = 0.0
            bet_bars = []
            for t in range(len(df)):
                f = fc[t]
                if not np.isfinite(f) or f == 0:
                    side = 0
                    ref = 0.0
                    continue
                if f > 0:
                    side = 1
                    ref = 0.0
                    continue
                mag = -f
                if side != -1:
                    side = -1
                    ref = 0.0
                if mag - ref >= BET_BAND:
                    bet_bars.append(t)
                    ref = mag
                else:
                    ref = min(ref, mag)
            seen_cells = set()
            for t in bet_bars:
                cell = t // H
                if cell in seen_cells:
                    continue
                seen_cells.add(cell)
                if t + H >= len(c):
                    continue
                if not (np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0):
                    continue
                if not np.isfinite(drift.get(coin, np.nan)):
                    continue
                r = c[t + H] / c[t] - 1.0
                x = -(r - drift[coin])
                cases.append((ts.iloc[t].normalize(), float(x), float(abs(fc[t]))))

    n_cases = len(cases)
    days = sorted(set(d for d, _, _ in cases))
    n_days = len(days)
    counts = {"cases": int(n_cases), "days": int(n_days)}

    mean_x = None
    t_stat = None
    if n_cases > 0:
        xs = np.array([x for _, x, _ in cases])
        mean_x = float(xs.mean())
        if n_days > 1:
            dev = pd.Series(xs - mean_x, index=[d for d, _, _ in cases]).groupby(level=0).sum().to_numpy()
            var = (n_days / (n_days - 1.0)) * np.sum(dev ** 2) / (n_cases ** 2)
            if var > 0:
                t_stat = float(mean_x / np.sqrt(var))

    sup_val = None
    sup_pass = None
    if n_cases > 0:
        af = np.array([a for _, _, a in cases])
        xs = np.array([x for _, x, _ in cases])
        med = np.median(af)
        big = xs[af > med]
        small = xs[af <= med]
        if len(big) > 0 and len(small) > 0:
            sup_val = float(big.mean() - small.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    main = {"name": main_name, "value": mean_x,
            "statistic": ({"name": "t of the mean, same-day cases together", "value": t_stat}
                          if t_stat is not None else None),
            "threshold": threshold}
    sup = {"name": "larger-|forecast| half minus smaller half, mean excess fall", "value": sup_val, "passed": sup_pass}
    sc = {"agreement": agreement, "passed": True}

    if n_cases < MIN_CASES:
        return {"status": "not observable", "situation_check": sc, "main_measure": main,
                "supporting_check": sup, "counts": counts,
                "decided_by": f"Only {n_cases} cases, below the plan's minimum of 30 cases.",
                "reading": reading}

    tv = t_stat if t_stat is not None else 0.0
    if tv >= 2 and sup_pass:
        status = "confirmed"
        decided = "The mean excess fall has t >= 2 and the larger-forecast half falls more than the smaller half."
    elif tv <= -2:
        status = "rejected"
        decided = "The mean excess fall has t <= -2: the coin rises against the short beyond its drift."
    elif tv >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the larger-forecast half does not fall more than the smaller half."
    else:
        status = "inconclusive"
        decided = "The t of the mean excess fall lies between -2 and 2."

    return {"status": status, "situation_check": sc, "main_measure": main,
            "supporting_check": sup, "counts": counts, "decided_by": decided, "reading": reading}
