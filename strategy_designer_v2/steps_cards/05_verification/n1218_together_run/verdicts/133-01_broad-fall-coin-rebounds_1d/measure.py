import re
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    BAND = 2.0
    MIN_DAYS = 30
    FD = "debug_info.components.fall_depth.last_history_value"
    FS = "debug_info.components.fall_share.last_history_value"

    def ser(df, col):
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=float)
        return np.full(len(df), np.nan)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = ser(df, "forecast")
            close = ser(df, "close")
            raw_ret = ser(df, FD)
            raw_share = ser(df, FS)
            other_cols = [c for c in df.columns if re.fullmatch(r"other_close_\d+", str(c))]
            others = [ser(df, c) for c in other_cols]
            for t in range(len(df)):
                if not np.isfinite(f[t]) or f[t] == 0:
                    continue
                n_active += 1
                r = raw_ret[t]
                if not np.isfinite(r) and t >= 3 and close[t - 3] > 0:
                    r = close[t] / close[t - 3] - 1.0
                s = raw_share[t]
                if not np.isfinite(s) and t >= 3:
                    valid = 0
                    down = 0
                    for oc in others:
                        if np.isfinite(oc[t]) and np.isfinite(oc[t - 3]) and oc[t - 3] > 0:
                            valid += 1
                            if oc[t] / oc[t - 3] - 1.0 < 0:
                                down += 1
                    s = down / valid if valid > 0 else np.nan
                if np.isfinite(r) and np.isfinite(s) and r < 0 and s > 0.5 and f[t] > 0:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    main_name = "mean unusual 5-bar move after long cases (return minus coin's mean non-overlapping 5-bar return)"
    stat_name = "t of the mean, cases of one day pooled (deviations summed per day)"
    thr = "confirm: mean > 0 with t >= 2 over >= 30 independent days and supporting check passes; reject: mean < 0 with t <= -2 over >= 30 independent days"
    sup_name = "mean unusual move, top half by forecast minus bottom half (> 0)"
    reading = ("Each grid cell of 5 rows (positions 0,5,10,... per window) counts once, at its first bet bar (a rise of the positive forecast of >= 2 points from its lowest level since the last bet, from 0 after a flat or side change), with the return from that bar's close over 5 bars inside the window; "
               "the t uses day-clustered deviations with a D/(D-1) correction; halves are the n//2 highest and n//2 lowest forecasts (middle case dropped when odd); "
               "fewer than 30 independent days is reported as 'not observable' per the workflow's minimum-count rule.")

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": {"name": sup_name, "value": None, "passed": None},
            "counts": {"independent days": 0, "cases": 0},
            "decided_by": "The forecast is never active, so there are no cases and fewer than 30 independent days.",
            "reading": reading,
        }

    passed = agreement >= 0.9
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Only %.1f%% of active bars are long bars where the coin's 3-bar return is below 0 and the other coins' 3-bar fall share is above 0.5 (the plan's situation and side), under the 90%% required."
                           % (100.0 * agreement)),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    cases = []  # (unusual move, forecast, day)
    for coin, wins in bars.items():
        # coin's normal drift: mean non-overlapping 5-bar return over all windows
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = ser(df.reset_index(drop=True), "close")
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    grid_rets.append(c[p + H] / c[p] - 1.0)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = ser(df, "forecast")
            c = ser(df, "close")
            days = pd.to_datetime(df["timestamp"], utc=True).dt.strftime("%Y-%m-%d").to_numpy()
            n = len(df)
            bet = np.zeros(n, dtype=bool)
            prev_pos = False
            low = 0.0
            for t in range(n):
                ft = f[t] if np.isfinite(f[t]) else 0.0
                if ft <= 0:
                    prev_pos = False
                    low = 0.0
                    continue
                if not prev_pos:
                    low = 0.0
                prev_pos = True
                if ft - low >= BAND:
                    bet[t] = True
                    low = ft
                else:
                    low = min(low, ft)
            for start in range(0, n, H):
                idx = [t for t in range(start, min(start + H, n)) if bet[t]]
                if not idx:
                    continue
                t = idx[0]
                if t + H >= n:
                    continue
                if not (np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0):
                    continue
                ret = c[t + H] / c[t] - 1.0
                cases.append((ret - drift, float(f[t]), days[t]))

    n_cases = len(cases)
    day_set = sorted(set(d for _, _, d in cases))
    n_days = len(day_set)

    mean_u = None
    tval = None
    if n_cases > 0:
        x = np.array([u for u, _, _ in cases], dtype=float)
        mean_u = float(x.mean())
        if n_days >= 2:
            dev = pd.Series(x - mean_u).groupby(pd.Series([d for _, _, d in cases])).sum().to_numpy()
            se = np.sqrt(n_days / (n_days - 1.0) * np.sum(dev ** 2)) / n_cases
            if se > 0:
                tval = float(mean_u / se)

    sup_val = None
    sup_pass = None
    if n_cases >= 2:
        order = sorted(range(n_cases), key=lambda i: (cases[i][1], i))
        k = n_cases // 2
        bottom = [cases[i][0] for i in order[:k]]
        top = [cases[i][0] for i in order[n_cases - k:]]
        sup_val = float(np.mean(top) - np.mean(bottom))
        sup_pass = bool(sup_val > 0)

    counts = {"independent days": int(n_days), "cases": int(n_cases)}
    stat = {"name": stat_name, "value": tval} if tval is not None else None

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = "The cases fall on %d independent days, fewer than the plan's minimum of 30." % n_days
    elif tval is not None and mean_u > 0 and tval >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The mean unusual move is positive with t >= 2 over at least 30 independent days and the top half by forecast beats the bottom half."
        else:
            status = "inconclusive"
            decided = "A positive t >= 2 whose supporting check (top half minus bottom half > 0) fails is inconclusive."
    elif tval is not None and mean_u < 0 and tval <= -2:
        status = "rejected"
        decided = "The mean unusual move is negative with t <= -2 over at least 30 independent days."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (or cannot be computed), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {"name": main_name, "value": mean_u, "statistic": stat, "threshold": thr},
        "supporting_check": {"name": sup_name, "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
