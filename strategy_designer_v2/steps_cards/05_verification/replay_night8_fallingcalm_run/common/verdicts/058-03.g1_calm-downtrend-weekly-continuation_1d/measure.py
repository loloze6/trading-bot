import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.ret5.last_history_value"

    # ---------- 1. Situation check ----------
    # The situation is the coin's 5-day return on each bar. The expected side is
    # continuation, so the sign of the 5-day return. The falling-calm regime is
    # checked elsewhere, from the regime columns.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce").values
            else:
                raw = np.full(len(d), np.nan)
            for i in range(len(d)):
                if fc[i] == 0:
                    continue
                n_active += 1
                r = raw[i]
                if not np.isfinite(r):
                    # Not recorded: recompute the 5-bar return from prices, inside the window.
                    if i - H >= 0 and np.isfinite(close[i]) and np.isfinite(close[i - H]) and close[i - H] != 0:
                        r = close[i] / close[i - H] - 1.0
                    else:
                        continue
                if r != 0 and np.sign(r) == np.sign(fc[i]):
                    n_agree += 1

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean of forecast/10 x (next 5-bar return minus the coin's mean 5-bar return), on the non-overlapping 5-bar grid"
    threshold = "confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2; at least 50 distinct days"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast have a forecast whose sign "
                           "matches the sign of the coin's 5-day return, the continuation side the Fidelity names."
                           if n_active > 0 else
                           "No bar has a non-zero forecast, so the config never takes the plan's situation."),
            "reading": "Situation = the sign of the raw 5-day return (ret5 last_history_value, recomputed from closes "
                       "when missing); the expected side is the same sign (continuation); a zero 5-day return counts "
                       "as a disagreement.",
        }

    # ---------- 2. Criterion ----------
    # Coin drift: the mean 5-bar return on each window's non-overlapping grid, all windows together.
    grid = {}
    drift = {}
    for coin, wins in bars.items():
        allr = []
        rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            for i in range(0, len(d), H):
                if i + H >= len(d):
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                allr.append(r)
                rows.append((fc[i], r, ts.iloc[i].normalize()))
        drift[coin] = float(np.mean(allr)) if allr else np.nan
        grid[coin] = rows

    vals = []
    days = []
    for coin, rows in grid.items():
        dr = drift[coin]
        if not np.isfinite(dr):
            continue
        for f, r, day in rows:
            if not np.isfinite(f) or f == 0:
                continue
            vals.append(f / 10.0 * (r - dr))
            days.append(day)

    n_cases = len(vals)
    n_days = int(len(set(days)))
    counts = {"distinct days": n_days, "cases": int(n_cases)}

    mean = None
    tval = None
    if n_cases > 0:
        x = np.asarray(vals, dtype=float)
        mean = float(x.mean())
        dev = pd.Series(x - mean).groupby(pd.Index(days)).sum().values
        G = len(dev)
        if G > 1:
            var_mean = (G / (G - 1.0)) * np.sum(dev ** 2) / (n_cases ** 2)
            se = np.sqrt(var_mean)
            if se > 0:
                tval = float(mean / se)

    stat = {"name": "t of the mean, cases of one day taken together", "value": tval} if tval is not None else None
    main = {"name": main_name, "value": mean, "statistic": stat, "threshold": threshold}
    reading = ("Cases are the grid bars (positions 0, 5, 10, ... of each window) with a non-zero forecast and a "
               "next 5-bar close inside the window. The drift is the coin's mean 5-bar return on those same grids "
               "over all its windows. The t uses a day-clustered standard error (deviations summed per UTC day, "
               "with a G/(G-1) correction). Fewer than 50 distinct days is read as the plan's minimum count, so "
               "the status is 'not observable'.")

    if n_days < 50:
        status = "not observable"
        decided = f"Only {n_days} distinct days of cases, below the plan's minimum of 50 distinct days."
    elif mean is None or tval is None:
        status = "inconclusive"
        decided = "The t of the mean could not be computed, so neither the confirm nor the reject rule is met."
    elif mean > 0 and tval >= 2:
        status = "confirmed"
        decided = "The mean signed excess return is above 0 with t >= 2, over at least 50 distinct days."
    elif mean < 0 and tval <= -2:
        status = "rejected"
        decided = "The mean signed excess return is below 0 with t <= -2, over at least 50 distinct days."
    else:
        status = "inconclusive"
        decided = "The t is between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
