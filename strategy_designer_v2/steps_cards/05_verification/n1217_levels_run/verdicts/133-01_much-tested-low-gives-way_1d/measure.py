import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    BAND_FC = 2.0
    PERIOD = 90
    SIDE = 2
    NEAR = 0.02
    MIN_CLUSTER = 3
    FALL = 5
    MIN_CASES = 30
    RAW_COL = "debug_info.components.tested_low.last_history_value"

    # ---------------- 1. Situation check ----------------
    def situation_flags(df):
        low = df["low"].astype(float).to_numpy()
        close = df["close"].astype(float).to_numpy()
        n = len(df)
        swing = np.zeros(n, dtype=bool)
        for i in range(SIDE, n - SIDE):
            seg = low[i - SIDE:i + SIDE + 1]
            if np.all(np.isfinite(seg)) and low[i] <= np.min(seg):
                swing[i] = True
        flags = np.zeros(n, dtype=bool)
        full = np.zeros(n, dtype=bool)
        for t in range(n):
            full[t] = t >= PERIOD - 1 + SIDE
            c = close[t]
            if not np.isfinite(c) or c <= 0:
                continue
            if t < FALL or not (c < close[t - FALL]):
                continue
            lo = max(0, t - PERIOD + 1)
            hi = t - SIDE
            if hi < lo:
                continue
            idx = np.arange(lo, hi + 1)
            idx = idx[swing[idx]]
            if len(idx) == 0:
                continue
            lv = low[idx]
            if not np.any(np.abs(lv - c) / c <= NEAR):
                continue
            below = lv[lv <= c]
            if len(below) == 0:
                continue
            nearest = below.max()
            if nearest <= 0:
                continue
            cnt = int(np.sum(np.abs(lv - nearest) / nearest <= NEAR))
            if cnt >= MIN_CLUSTER:
                flags[t] = True
        return flags, full

    agree_full = active_full = 0
    agree_all = active_all = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy()
            flags, full = situation_flags(df)
            act = fc != 0
            ok = act & flags & (fc < 0)
            active_all += int(act.sum())
            agree_all += int(ok.sum())
            active_full += int((act & full).sum())
            agree_full += int((ok & full).sum())

    if active_full > 0:
        agreement = agree_full / active_full
    elif active_all > 0:
        agreement = agree_all / active_all
    else:
        agreement = None

    reading_check = ("situation recomputed from prices (swing low = low that is the minimum of the 5 bars centred on it, "
                     "confirmed 2 bars later, within the last 90 bars; 'within 2 %' relative to the close for the touch and to "
                     "the nearest swing low at or under the close for the cluster), judged on active bars with a full 90-bar "
                     "lookback inside their window (all active bars if none)")

    if agreement is None or agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": "mean unusual 5-bar move, signed short", "value": None, "statistic": None,
                             "threshold": "mean > 0 with t >= 2 confirms (with supporting check); mean < 0 with t <= -2 rejects"},
            "supporting_check": None,
            "counts": {"cases": 0},
            "decided_by": ("fewer than 90 % of the bars with a non-zero forecast are short bars where the close fell over 5 bars "
                           "near a confirmed 90-bar swing low whose cluster holds at least 3 swing lows"
                           if agreement is not None else "no bar has a non-zero forecast"),
            "reading": reading_check,
        }

    # ---------------- 2. Criterion ----------------
    cases = []  # (day, unusual, raw)
    for coin, wins in bars.items():
        # coin's normal 5-bar drift: non-overlapping grid over all windows
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = df["close"].astype(float).to_numpy()
            for p in range(0, len(c) - H, H):
                if c[p] > 0 and np.isfinite(c[p]) and np.isfinite(c[p + H]):
                    grid_rets.append(c[p + H] / c[p] - 1.0)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy()
            c = df["close"].astype(float).to_numpy()
            raw = (pd.to_numeric(df[RAW_COL], errors="coerce").to_numpy()
                   if RAW_COL in df.columns else np.full(len(df), np.nan))
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            trough = 0.0
            bets = []
            for t in range(n):
                f = fc[t]
                if f < 0:
                    s = -f
                    if s - trough >= BAND_FC:
                        bets.append(t)
                        trough = s
                    else:
                        trough = min(trough, s)
                else:
                    trough = 0.0
            seen = set()
            for t in bets:
                cell = t // H
                if cell in seen:
                    continue
                seen.add(cell)
                if t + H >= n:
                    continue
                if not (np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0):
                    continue
                r = c[t + H] / c[t] - 1.0
                unusual = -(r - drift)
                cases.append((ts.iloc[t].strftime("%Y-%m-%d"), float(unusual),
                              float(raw[t]) if np.isfinite(raw[t]) else np.nan))

    n_cases = len(cases)
    vals = np.array([x[1] for x in cases]) if n_cases else np.array([])
    days = [x[0] for x in cases]
    n_days = len(set(days))

    mean = float(vals.mean()) if n_cases else None
    tstat = None
    if n_cases >= 2:
        dev = pd.Series(vals - mean).groupby(pd.Series(days)).sum().to_numpy()
        G = len(dev)
        if G >= 2:
            var = np.sum(dev ** 2) * G / (G - 1)
            se = np.sqrt(var) / n_cases
            if se > 0:
                tstat = float(mean / se)

    # supporting check
    sup_val = None
    sup_pass = None
    rv = np.array([x[2] for x in cases]) if n_cases else np.array([])
    if n_cases:
        m = np.isfinite(rv)
        if m.sum() >= 2:
            med = np.median(rv[m])
            up = vals[m][rv[m] > med]
            lo = vals[m][rv[m] <= med]
            if len(up) > 0 and len(lo) > 0:
                sup_val = float(up.mean() - lo.mean())
                sup_pass = bool(sup_val > 0)

    threshold = "mean > 0 with t >= 2 and supporting check passed confirms; mean < 0 with t <= -2 rejects; otherwise inconclusive"
    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"only {n_cases} cases across all coins and windows, fewer than the plan's minimum of 30"
    elif tstat is None:
        status = "inconclusive"
        decided = "the t of the mean unusual move could not be computed, so it meets neither the confirm nor the reject rule"
    elif mean > 0 and tstat >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "the mean unusual move is positive with t >= 2 and the upper tested_low half beats the lower half"
        else:
            status = "inconclusive"
            decided = "t >= 2 but the supporting check (upper half minus lower half above 0) fails, which the plan calls inconclusive"
    elif mean < 0 and tstat <= -2:
        status = "rejected"
        decided = "the mean unusual move is negative with t <= -2: the coin rose more than its drift after tested lows"
    else:
        status = "inconclusive"
        decided = "the t of the mean unusual move lies between -2 and 2, which the plan calls inconclusive"

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": "mean unusual 5-bar move, signed short",
            "value": mean,
            "statistic": None if tstat is None else {"name": "t of the mean, same-day cases summed", "value": tstat},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean unusual move, upper minus lower half of tested_low raw value",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": {"cases": int(n_cases), "days": int(n_days)},
        "decided_by": decided,
        "reading": (reading_check + "; cases are short-forecast rises of >= 2 points from the lowest short level since the last "
                    "rise (reset at flat or long), the first per 5-bar cell of each window counted from its first row, dropped "
                    "when 5 bars do not remain in the window; the median split puts values above the median in the upper half "
                    "and the rest in the lower half; the plan's 30-case minimum, when unmet, gives 'not observable'."),
    }
