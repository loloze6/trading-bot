import numpy as np
import pandas as pd


def measure(bars):
    HORIZON = 10
    PERIOD = 90
    SIDE = 2
    BAND = 0.02
    MIN_COUNT = 3
    MIN_DAYS = 30

    def prep(df):
        d = df.copy()
        d["timestamp"] = pd.to_datetime(d["timestamp"], utc=True)
        d = d.sort_values("timestamp", kind="mergesort").reset_index(drop=True)
        return d

    # ---------- 1. Situation check (recomputed from prices) ----------
    def situation_flags(d):
        low = d["low"].to_numpy(dtype=float)
        close = d["close"].to_numpy(dtype=float)
        n = len(d)
        # swing low at j: low[j] is the minimum of the 5 bars j-2..j+2
        piv = np.zeros(n, dtype=bool)
        for j in range(SIDE, n - SIDE):
            w = low[j - SIDE:j + SIDE + 1]
            if np.all(np.isfinite(w)) and low[j] <= w.min():
                piv[j] = True
        checkable = np.zeros(n, dtype=bool)
        sit = np.zeros(n, dtype=bool)
        for t in range(n):
            # bar t excluded: pivots confirmed with bars up to t-1, inside the last 90 bars
            j_lo = t - PERIOD
            j_hi = t - 1 - SIDE
            if j_lo - SIDE < 0:
                continue  # lookback not fully inside the recorded window
            checkable[t] = True
            idx = np.arange(j_lo, j_hi + 1)
            idx = idx[piv[idx]]
            if len(idx) == 0 or not np.isfinite(close[t]):
                continue
            levels = low[idx]
            above = levels[levels >= close[t]]
            if len(above) == 0:
                continue
            nearest = above.min()
            cnt = int(np.sum(np.abs(levels - nearest) / nearest <= BAND))
            sit[t] = cnt >= MIN_COUNT
        return checkable, sit

    n_active = 0
    n_active_checkable = 0
    n_agree_checkable = 0
    n_active_short = 0

    prepared = {}
    for coin, wins in bars.items():
        prepared[coin] = {}
        for w, df in wins.items():
            d = prep(df)
            prepared[coin][w] = d
            if len(d) == 0:
                continue
            f = d["forecast"].to_numpy(dtype=float)
            active = np.isfinite(f) & (f != 0)
            checkable, sit = situation_flags(d)
            n_active += int(active.sum())
            n_active_short += int((active & (f < 0)).sum())
            ac = active & checkable
            n_active_checkable += int(ac.sum())
            n_agree_checkable += int((ac & sit & (f < 0)).sum())

    if n_active_checkable > 0:
        agreement = n_agree_checkable / n_active_checkable
    elif n_active > 0:
        agreement = n_active_short / n_active
    else:
        agreement = None

    reading = ("Situation recomputed as: swing lows (low equal to the minimum of the 5 bars around it) in the 90 bars before "
               "bar t, confirmed by bar t-1, counting those within 2 % of the nearest one at or above the close, >= 3, "
               "judged only on active bars whose 92-bar lookback lies inside the recorded window (all active bars by sign "
               "if none), expected side short; cases are grid bars (0, 10, ... of each window) with forecast < 0 and a "
               "close 10 bars later in the window; the coin's mean 10-bar return is over the same grids of all its windows; "
               "t clusters cases by UTC day with a D/(D-1) correction; halves of |forecast| are the top and bottom "
               "floor(n/2) cases after a stable sort (middle case dropped if odd); the plan's minimum of 30 days is "
               "applied as 'not observable'.")

    threshold_words = "mean excess short return > 0 with t >= 2 to confirm; < 0 with t <= -2 to reject"

    if agreement is None or agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": "mean excess short return over 10 bars", "value": None,
                             "statistic": None, "threshold": threshold_words},
            "supporting_check": None,
            "counts": {"independent cases (days)": 0, "cases": 0},
            "decided_by": ("Fewer than 90 % of the active bars are short bars where the close sits below a swing-low "
                           "cluster of at least 3 lows within 2 % over 90 days"
                           if agreement is not None else "The book never takes a position."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    case_x, case_f, case_day = [], [], []
    for coin, wins in prepared.items():
        grid_rets = []
        coin_cases = []
        for w, d in wins.items():
            n = len(d)
            if n == 0:
                continue
            close = d["close"].to_numpy(dtype=float)
            f = d["forecast"].to_numpy(dtype=float)
            days = d["timestamp"].dt.floor("D")
            for p in range(0, n, HORIZON):
                if p + HORIZON >= n:
                    break
                c0, c1 = close[p], close[p + HORIZON]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                if np.isfinite(f[p]) and f[p] < 0:
                    coin_cases.append((r, f[p], days.iloc[p]))
        if not grid_rets:
            continue
        mu = float(np.mean(grid_rets))
        for r, fv, day in coin_cases:
            case_x.append(-(r - mu))
            case_f.append(abs(fv))
            case_day.append(day)

    n_cases = len(case_x)
    n_days = len(set(case_day))
    x = np.asarray(case_x, dtype=float)

    mean = float(x.mean()) if n_cases > 0 else None
    tval = None
    if n_cases > 1 and n_days > 1:
        dev = pd.Series(x - x.mean()).groupby(pd.Series(case_day)).sum().to_numpy()
        D = len(dev)
        se = np.sqrt(D / (D - 1) * np.sum(dev ** 2)) / n_cases
        if se > 0:
            tval = float(mean / se)

    supp_val, supp_pass = None, None
    if n_cases >= 2:
        order = np.argsort(np.asarray(case_f), kind="mergesort")
        h = n_cases // 2
        lower = x[order[:h]]
        upper = x[order[n_cases - h:]]
        supp_val = float(upper.mean() - lower.mean())
        supp_pass = bool(supp_val > 0)

    counts = {"independent cases (days)": int(n_days), "cases": int(n_cases)}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} independent case days, fewer than the plan's minimum of 30."
    elif tval is not None and mean > 0 and tval >= 2:
        if supp_pass:
            status = "confirmed"
            decided = "The mean excess short return is above 0 with t >= 2 and the upper half of |forecast| beats the lower half."
        else:
            status = "inconclusive"
            decided = "The main measure meets the confirm rule but the supporting check fails."
    elif tval is not None and mean < 0 and tval <= -2:
        status = "rejected"
        decided = "The mean excess short return is below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t of the mean excess short return lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {"name": "mean excess short return over 10 bars",
                         "value": mean,
                         "statistic": ({"name": "t of the mean, cases clustered by day", "value": tval}
                                       if tval is not None else None),
                         "threshold": threshold_words},
        "supporting_check": {"name": "upper-half minus lower-half |forecast| mean excess short return",
                             "value": supp_val, "passed": supp_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
