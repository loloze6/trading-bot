import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 20          # horizon in bars
    BAND = 2.0      # forecast fall that makes a bet
    MIN_CASES = 30
    MIN_DAYS = 20

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    n_active_unknown = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            low = pd.to_numeric(d["low"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            prior_low = low.shift(1).rolling(H, min_periods=H).min()
            known = prior_low.notna() & close.notna()
            situation = known & (close < prior_low)
            active = fc != 0
            n_active_unknown += int((active & ~known).sum())
            act_k = active & known
            n_active += int(act_k.sum())
            n_agree += int((act_k & situation & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    reading_check = ("Situation computed from prices as close < min(low) of the prior 20 bars inside the window, "
                     "with active bars in a window's first 20 rows (no full prior 20 bars recorded) left out of the "
                     "agreement")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": "mean short unusual 20-bar move of the cases", "value": None,
                             "statistic": None, "threshold": "mean > 0 with t >= 2 (day-pooled); reject at t <= -2"},
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active), "active bars uncheckable": int(n_active_unknown)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars with the close below "
                           "the prior 20-day low, the plan's situation and side."
                           if n_active > 0 else "No active bar could be checked against the plan's situation."),
            "reading": reading_check + ".",
        }

    # ---------- 2. criterion ----------
    case_moves, case_absf, case_days = [], [], []
    for coin, wins in bars.items():
        # coin's normal drift: mean non-overlapping 20-bar return over all its windows
        grid_rets = []
        prepared = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values.astype(float)
            n = len(close)
            for p in range(0, n - H, H):
                if np.isfinite(close[p]) and np.isfinite(close[p + H]) and close[p] != 0:
                    grid_rets.append(close[p + H] / close[p] - 1.0)
            prepared.append((d, close))
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for d, close in prepared:
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values.astype(float)
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            n = len(close)
            ref = 0.0
            taken_cells = set()
            for t in range(n):
                f = fc[t]
                if f >= 0:
                    ref = 0.0
                    continue
                if f <= ref - BAND:
                    # a short bet
                    ref = f
                    cell = t // H
                    if cell not in taken_cells:
                        taken_cells.add(cell)
                        if t + H < n and np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] != 0:
                            r = close[t + H] / close[t] - 1.0
                            case_moves.append(-(r - drift))
                            case_absf.append(abs(f))
                            case_days.append(ts.iloc[t].strftime("%Y-%m-%d") if pd.notna(ts.iloc[t]) else None)
                else:
                    ref = max(ref, f)

    x = np.array(case_moves, dtype=float)
    absf = np.array(case_absf, dtype=float)
    days = np.array(case_days, dtype=object)
    n_cases = int(len(x))
    n_days = int(len(set(dd for dd in days if dd is not None)))

    mean_val, t_main = None, None
    if n_cases >= 2:
        mean_val = float(np.mean(x))
        dev = pd.Series(x - mean_val).groupby(pd.Series(days)).sum().values
        G = len(dev)
        if G >= 2:
            var_mean = (G / (G - 1.0)) * np.sum(dev ** 2) / (n_cases ** 2)
            if var_mean > 0:
                t_main = float(mean_val / np.sqrt(var_mean))

    diff, t_sup, sup_pass = None, None, None
    if n_cases >= 4:
        med = float(np.median(absf))
        big = x[absf > med]
        small = x[absf <= med]
        if len(big) >= 2 and len(small) >= 2:
            diff = float(np.mean(big) - np.mean(small))
            tt = stats.ttest_ind(big, small, equal_var=False)
            t_sup = float(tt.statistic) if np.isfinite(tt.statistic) else None
            sup_pass = bool(diff > 0)

    counts = {"cases": n_cases, "distinct days": n_days}
    main = {"name": "mean short unusual 20-bar move of the cases",
            "value": mean_val,
            "statistic": {"name": "t of the mean, cases of one day pooled", "value": t_main} if t_main is not None else None,
            "threshold": "confirm: mean > 0 with t >= 2 and supporting difference > 0; reject: t <= -2 or supporting Welch t <= -2"}
    sup = {"name": "larger-|forecast| half minus smaller half, short unusual move (Welch t "
                   + ("%.3f" % t_sup if t_sup is not None else "n/a") + ")",
           "value": diff, "passed": sup_pass}

    reading = (reading_check + "; a case is the first short bet per 20-bar grid cell of each window (forecast falling "
               "at least 2 points below its least-negative level since the last bet, reset at 0), entered at that "
               "bar's close and dropped if 20 bars do not follow in the window; the drift is the coin's mean "
               "non-overlapping 20-bar return over all its windows; the day-pooled t uses a G/(G-1) cluster "
               "correction; the larger half is the cases with |forecast| strictly above the median.")

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = ("The plan's minimum of 30 cases on at least 20 distinct days is not reached "
                   "(%d cases on %d days)." % (n_cases, n_days))
    elif (t_main is not None and t_main <= -2) or (t_sup is not None and t_sup <= -2):
        status = "rejected"
        if t_main is not None and t_main <= -2:
            decided = "Reject rule: the main measure's t is <= -2."
        else:
            decided = "Reject rule: the supporting difference's Welch t is <= -2."
    elif mean_val is not None and t_main is not None and mean_val > 0 and t_main >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "Confirm rule: the mean short unusual move is above 0 with t >= 2 and the supporting difference is above 0."
        else:
            status = "inconclusive"
            decided = "The main measure meets the confirm rule but the supporting difference is not above 0, so inconclusive."
    else:
        status = "inconclusive"
        decided = "Neither the confirm nor the reject rule is met, so the result is inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
