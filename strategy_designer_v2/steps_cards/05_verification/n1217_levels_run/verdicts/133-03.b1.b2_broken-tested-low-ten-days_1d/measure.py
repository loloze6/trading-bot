import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    BAND = 2.0
    MIN_CASES = 30
    MIN_DAYS = 30
    TCOL = "debug_info.components.touches.last_history_value"

    def window_key(w):
        try:
            return int(str(w).lstrip("w"))
        except Exception:
            return str(w)

    # ---------------- 1. Situation check ----------------
    n_active = 0
    n_agree = 0
    for coin in bars:
        for w in bars[coin]:
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy()
            if TCOL in df.columns:
                tv = pd.to_numeric(df[TCOL], errors="coerce").to_numpy()
            else:
                tv = np.full(len(df), np.nan)
            active = f != 0
            n_active += int(active.sum())
            # situation: close below a swing low touched >= 3 times (the count is >= 3); expected side: short
            sit = np.isfinite(tv) & (tv >= 3)
            n_agree += int((active & sit & (f < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "mean 10-bar excess fall (drift removed, sign flipped) after short bets"
    threshold = "confirm: t >= +2 with positive slope; reject: t <= -2; at least 30 cases over 30 distinct days"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"independent cases": 0, "distinct days": 0},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are short bars where the touch "
                           "count of the broken swing low is 3 or more"
                           + (" (no active bars at all)." if n_active == 0 else ".")),
            "reading": "The situation is read as the recorded touch count (last_history_value) >= 3 with a negative forecast; active bars with no recorded count are counted as not in the situation.",
        }

    # ---------------- 2. Criterion ----------------
    cases = []  # (coin, day, return, touches)
    drift = {}
    for coin in bars:
        grid_rets = []
        for w in sorted(bars[coin], key=window_key):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            n = len(c)
            for p in range(0, n - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    grid_rets.append(c[p + H] / c[p] - 1.0)
        drift[coin] = float(np.mean(grid_rets)) if grid_rets else np.nan

    for coin in bars:
        for w in sorted(bars[coin], key=window_key):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy()
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            ts = pd.to_datetime(df["timestamp"], utc=True)
            days = ts.dt.floor("D").to_numpy()
            if TCOL in df.columns:
                tv = pd.to_numeric(df[TCOL], errors="coerce").to_numpy()
            else:
                tv = np.full(len(df), np.nan)
            n = len(df)
            # bets on the short side
            bet = np.zeros(n, dtype=bool)
            ref = 0.0
            for i in range(n):
                if f[i] < 0:
                    mag = -f[i]
                    if mag - ref >= BAND:
                        bet[i] = True
                        ref = mag
                    else:
                        ref = min(ref, mag)
                else:
                    ref = 0.0
            # one case per 10-bar grid cell: the first bet in the cell
            for start in range(0, n, H):
                idx = np.where(bet[start:start + H])[0]
                if len(idx) == 0:
                    continue
                i = start + int(idx[0])
                if i + H >= n:
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                d = drift.get(coin, np.nan)
                if not np.isfinite(d):
                    continue
                r = c[i + H] / c[i] - 1.0
                x = -(r - d)
                cases.append((coin, days[i], x, tv[i]))

    n_cases = len(cases)
    day_list = [cse[1] for cse in cases]
    n_days = len(set(day_list))
    counts = {"independent cases": n_cases, "distinct days": n_days}

    mean_val = None
    t_val = None
    if n_cases > 0:
        xs = np.array([cse[2] for cse in cases], dtype=float)
        mean_val = float(xs.mean())
        dev = pd.Series(xs - xs.mean()).groupby(pd.Series(day_list)).sum().to_numpy()
        G = len(dev)
        if G > 1:
            var = (G / (G - 1.0)) * float(np.sum(dev ** 2)) / (n_cases ** 2)
            if var > 0:
                t_val = float(mean_val / np.sqrt(var))

    slope = None
    sx = np.array([cse[3] for cse in cases], dtype=float) if n_cases else np.array([])
    sy = np.array([cse[2] for cse in cases], dtype=float) if n_cases else np.array([])
    ok = np.isfinite(sx) & np.isfinite(sy)
    if ok.sum() >= 2 and np.unique(sx[ok]).size >= 2:
        xm = sx[ok] - sx[ok].mean()
        slope = float(np.sum(xm * (sy[ok] - sy[ok].mean())) / np.sum(xm ** 2))
    slope_pass = None if slope is None else bool(slope > 0)

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"The plan's minimum of 30 independent cases over 30 distinct days is not reached "
                   f"({n_cases} cases on {n_days} days).")
    elif t_val is None:
        status = "inconclusive"
        decided = "The t could not be computed (no spread among the cases), so neither the confirm nor the reject rule is met."
    elif t_val >= 2 and slope_pass:
        status = "confirmed"
        decided = "Main-measure t >= +2 and a positive slope of the excess fall on the touch count: the confirm rule."
    elif t_val <= -2:
        status = "rejected"
        decided = "Main-measure t <= -2: the coin rises beyond its drift after the break, the reject rule."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "Main-measure t >= +2 but the slope on the touch count is not positive: the inconclusive rule."
    else:
        status = "inconclusive"
        decided = "Main-measure t lies between -2 and +2: the inconclusive rule."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_val,
            "statistic": None if t_val is None else {"name": "t of the mean, cases of one day taken together", "value": t_val},
            "threshold": threshold,
        },
        "supporting_check": {"name": "OLS slope of excess fall on touch count", "value": slope, "passed": slope_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": ("A case is the first short bet (forecast rise of >= 2 points on the short side) in each 10-bar grid cell "
                    "counted from each window's first row, its 10-bar return taken from that bet's close inside the window, "
                    "the drift is the coin's mean of non-overlapping 10-bar grid returns pooled over all its windows, the t "
                    "uses deviations summed per UTC day with a G/(G-1) correction, the slope is ordinary least squares on "
                    "the recorded touch count at the signal bar, and the plan's 'fewer than 30 cases or 30 days' is reported "
                    "as not observable."),
    }
