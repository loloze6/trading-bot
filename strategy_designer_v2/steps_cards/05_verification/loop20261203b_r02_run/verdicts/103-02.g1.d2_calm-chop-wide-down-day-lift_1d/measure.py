import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    BAND = 2.0
    MIN_CASES = 30
    MIN_DAYS = 30
    RAW = "debug_info.components.width_excess.last_history_value"
    TOL = 1e-9

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(df["close"], errors="coerce")
            high = pd.to_numeric(df["high"], errors="coerce")
            low = pd.to_numeric(df["low"], errors="coerce")
            rng = high - low
            mean20 = rng.rolling(20, min_periods=20).mean()
            width_px = (rng / mean20 - 1.0).values
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").values
            else:
                raw = np.full(len(df), np.nan)
            width = np.where(np.isfinite(raw), raw, width_px)
            prev = close.shift(1).values
            cl = close.values
            for i in range(len(df)):
                if fc[i] == 0:
                    continue
                if not np.isfinite(prev[i]) or not np.isfinite(cl[i]):
                    # the down close cannot be verified on a window's first bar
                    continue
                n_active += 1
                down = cl[i] < prev[i]
                wide = np.isfinite(width[i]) and width[i] >= -TOL
                if down and wide and fc[i] > 0:
                    n_agree += 1
    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)

    reading = ("The situation is a close below the previous close with the component's raw width excess "
               "(range over its 20-bar mean including the bar, minus 1, recomputed from prices where not recorded) "
               "at least 0, long side; active bars whose previous close is not in the window are left out of the "
               "agreement; a case is a forecast rise of at least 2 from its lowest positive level since the last bet "
               "(from 0 after a flat), the first per 3-bar grid cell of each window; the t pools cases per UTC day "
               "(day-clustered standard error with D/(D-1) correction); the slope is an ordinary least-squares slope "
               "of excess return on the forecast at the signal bar.")

    main_name = "mean excess 3-day return after a forecast rise of at least 2"
    threshold = "positive with t >= 2 to confirm; negative with t <= -2 to reject"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the active bars are wide down-close bars with a long forecast "
                           "(agreement %.3f over %d active bars)." % (agreement, n_active)),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rets, fcs, days = [], [], []
    for coin, wins in bars.items():
        # coin's mean 3-day return over all its windows, non-overlapping grid
        grid_rets = []
        cases_coin = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            cl = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for p in range(0, n - H, H):
                if np.isfinite(cl[p]) and np.isfinite(cl[p + H]) and cl[p] > 0:
                    grid_rets.append(cl[p + H] / cl[p] - 1.0)
            ref = 0.0
            used_cells = set()
            for i in range(n):
                f = fc[i]
                if f <= 0:
                    ref = 0.0
                    continue
                bet = (f - ref) >= BAND - TOL
                if bet:
                    ref = f
                    cell = i // H
                    if cell not in used_cells:
                        used_cells.add(cell)
                        if i + H < n and np.isfinite(cl[i]) and np.isfinite(cl[i + H]) and cl[i] > 0:
                            cases_coin.append((cl[i + H] / cl[i] - 1.0, f, ts.iloc[i].floor("D")))
                else:
                    ref = min(ref, f)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))
        for r, f, d in cases_coin:
            rets.append(r - drift)
            fcs.append(f)
            days.append(d)

    x = np.array(rets, dtype=float)
    f_arr = np.array(fcs, dtype=float)
    n_cases = int(len(x))
    n_days = int(len(set(days)))
    counts = {"cases": n_cases, "distinct days": n_days}

    mean_ex = float(np.mean(x)) if n_cases > 0 else None
    t_val = None
    if n_cases > 1 and n_days > 1:
        dev = pd.Series(x - mean_ex).groupby(pd.Series(days)).sum().values
        var = (n_days / (n_days - 1.0)) * float(np.sum(dev ** 2)) / (n_cases ** 2)
        se = np.sqrt(var)
        if se > 0:
            t_val = float(mean_ex / se)

    slope = None
    if n_cases > 2 and np.std(f_arr) > 0:
        slope = float(stats.linregress(f_arr, x).slope)
    slope_pass = None if slope is None else bool(slope > 0)

    main = {"name": main_name, "value": mean_ex,
            "statistic": None if t_val is None else {"name": "t of the mean, cases of one day pooled", "value": t_val},
            "threshold": threshold}
    support = {"name": "slope of excess 3-day return on forecast", "value": slope, "passed": slope_pass}
    sc = {"agreement": agreement, "passed": True}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = ("The minimum of 30 cases on 30 distinct days is not reached (%d cases, %d days)."
                   % (n_cases, n_days))
    elif t_val is None:
        status = "inconclusive"
        decided = "The t of the mean excess return could not be computed, so neither confirm nor reject is met."
    elif mean_ex > 0 and t_val >= 2:
        if slope_pass:
            status = "confirmed"
            decided = ("Confirm rule: mean excess 3-day return positive with t >= 2 over at least 30 cases on "
                       "30 days, and the supporting slope is above 0.")
        else:
            status = "inconclusive"
            decided = "Inconclusive rule: a confirming t with a supporting slope at or below 0."
    elif mean_ex < 0 and t_val <= -2:
        status = "rejected"
        decided = ("Reject rule: mean excess 3-day return negative with t <= -2 over at least 30 cases on "
                   "30 days.")
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: the t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
