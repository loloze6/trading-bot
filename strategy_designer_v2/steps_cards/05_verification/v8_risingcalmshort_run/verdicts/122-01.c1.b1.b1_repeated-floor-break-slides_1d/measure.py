import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 20          # horizon in bars (plan)
    BAND = 2.0      # a bet is a rise of at least 2 forecast points (plan)
    PERIOD = 20     # floor: the lowest low of the previous 20 bars (Fidelity)
    MIN_CASES = 30
    MIN_DAYS = 20

    # ---------------- 1. situation check ----------------
    n_active = 0
    n_agree = 0
    cases = []       # (coin, day, forward return, |forecast|)
    drift = {}

    for coin, windows in bars.items():
        grid_rets = []
        for wname, df in windows.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            low = pd.to_numeric(df["low"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)

            # Situation: close below the lowest low of the previous 20 bars, computed inside the window.
            prior_low = low.shift(1).rolling(PERIOD, min_periods=PERIOD).min().to_numpy(dtype=float)
            computable = ~np.isnan(prior_low) & ~np.isnan(close)
            situation = np.zeros(n, dtype=bool)
            situation[computable] = close[computable] < prior_low[computable]

            active = (fc != 0) & computable
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc < 0)).sum())

            # The coin's drift: non-overlapping 20-bar returns on the grid of each window.
            for p in range(0, n - H, H):
                if p + H < n and np.isfinite(close[p]) and np.isfinite(close[p + H]) and close[p] > 0:
                    grid_rets.append(close[p + H] / close[p] - 1.0)

            # Bets on the short side: a rise of |forecast| of at least the band from its lowest level since the last bet.
            ref = 0.0
            bet_flags = np.zeros(n, dtype=bool)
            for i in range(n):
                f = fc[i]
                if f >= 0:
                    ref = 0.0
                    continue
                a = -f
                if a - ref >= BAND:
                    bet_flags[i] = True
                    ref = a
                else:
                    ref = min(ref, a)

            # One case per 20-bar grid cell: the first bet in the cell.
            for cell_start in range(0, n, H):
                idx = np.where(bet_flags[cell_start:cell_start + H])[0]
                if len(idx) == 0:
                    continue
                i = cell_start + int(idx[0])
                if i + H >= n:
                    continue
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0):
                    continue
                r = close[i + H] / close[i] - 1.0
                day = ts.iloc[i].strftime("%Y-%m-%d") if pd.notna(ts.iloc[i]) else None
                if day is None:
                    continue
                cases.append((coin, day, r, abs(fc[i])))
        drift[coin] = float(np.mean(grid_rets)) if len(grid_rets) else np.nan

    agreement = (n_agree / n_active) if n_active > 0 else 0.0
    passed = n_active > 0 and agreement >= 0.90

    reading = ("Floor recomputed per window from the prior 20 lows (bars with fewer than 20 prior bars in the window are left out of the "
               "agreement); a case is the first short bet in each 20-bar grid cell with a full 20-bar return in its window; the day "
               "t sums deviations from the mean per day with a D/(D-1) correction; the larger-size half is cases with |forecast| "
               "strictly above the median, the smaller half the rest; minimum counts not reached give 'not observable'.")

    main_name = "mean unusual move per short bet over 20 bars (signed for the short)"
    main_thr = "confirm: mean > 0 with day-clustered t >= 2 and larger-minus-smaller difference > 0; reject: t <= -2 or difference Welch t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars of the situation, short": int(n_agree)},
            "decided_by": ("Fewer than 90% of the bars with a nonzero forecast are short bars where the close is below the "
                           "prior 20-bar low, so the config does not trade the plan's situation on its side."),
            "reading": reading,
        }

    # ---------------- 2. criterion ----------------
    u, sizes, days = [], [], []
    for coin, day, r, s in cases:
        d = drift.get(coin, np.nan)
        if not np.isfinite(d):
            continue
        u.append(-(r - d))
        sizes.append(s)
        days.append(day)
    u = np.array(u, dtype=float)
    sizes = np.array(sizes, dtype=float)
    n_cases = int(len(u))
    n_days = int(len(set(days)))
    counts = {"cases": n_cases, "distinct days": n_days}

    mean_u = float(np.mean(u)) if n_cases else None
    t_main = None
    if n_cases >= 2:
        dev = pd.Series(u - mean_u).groupby(pd.Series(days)).sum().to_numpy()
        D = len(dev)
        var = float(np.sum(dev ** 2)) / (n_cases ** 2)
        if D > 1:
            var *= D / (D - 1)
        if var > 0:
            t_main = float(mean_u / np.sqrt(var))

    diff, t_welch = None, None
    if n_cases >= 2:
        med = float(np.median(sizes))
        big = u[sizes > med]
        small = u[sizes <= med]
        if len(big) >= 1 and len(small) >= 1:
            diff = float(np.mean(big) - np.mean(small))
        if len(big) >= 2 and len(small) >= 2:
            tw = stats.ttest_ind(big, small, equal_var=False).statistic
            if np.isfinite(tw):
                t_welch = float(tw)

    sup_pass = None if diff is None else bool(diff > 0)
    main_block = {"name": main_name, "value": mean_u,
                  "statistic": None if t_main is None else {"name": "t of the mean, cases of one day summed", "value": t_main},
                  "threshold": main_thr}
    sup_block = {"name": "larger-size half minus smaller-size half mean unusual move", "value": diff, "passed": sup_pass}
    if t_welch is not None:
        sup_block["welch_t"] = t_welch

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = f"The plan needs at least {MIN_CASES} cases on at least {MIN_DAYS} distinct days; the record has {n_cases} cases on {n_days} days."
    elif (t_main is not None and t_main <= -2) or (t_welch is not None and t_welch <= -2):
        status = "rejected"
        if t_main is not None and t_main <= -2:
            decided = "Reject: the mean unusual move has t <= -2 (the coin rises more than its drift after breaks)."
        else:
            decided = "Reject: the larger-minus-smaller difference has Welch t <= -2 (recent breaks fall less)."
    elif mean_u is not None and mean_u > 0 and t_main is not None and t_main >= 2 and diff is not None and diff > 0:
        status = "confirmed"
        decided = "Confirm: the mean unusual move is positive with t >= 2 and the larger-size half exceeds the smaller-size half."
    else:
        status = "inconclusive"
        if mean_u is not None and mean_u > 0 and t_main is not None and t_main >= 2:
            decided = "Inconclusive: the main measure meets the confirm rule but the size difference is not positive (Welch t above -2)."
        else:
            decided = "Inconclusive: the main t is between -2 and 2 and no reject rule is met."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main_block,
        "supporting_check": sup_block,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
