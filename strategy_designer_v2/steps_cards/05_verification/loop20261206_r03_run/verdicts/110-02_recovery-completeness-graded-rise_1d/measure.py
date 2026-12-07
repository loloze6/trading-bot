import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    BAND = 2.0

    def situation(df):
        c = df["close"].astype(float).reset_index(drop=True)
        n = len(c)
        # bars since the lowest of the last 8 closes (current bar included)
        bsl = np.full(n, np.nan)
        cv = c.values
        for i in range(7, n):
            w = cv[i - 7:i + 1]
            if np.any(np.isnan(w)):
                continue
            j = int(np.argmin(w[::-1]))  # bars since the (most recent) low
            bsl[i] = j
        bsl_val = 8 - bsl  # BarsSinceLow with max_bars 8: >= 5 <=> low in the last 4 closes
        rng = c.rolling(8, min_periods=8).max() - c.rolling(8, min_periods=8).min()
        usual = c.diff().abs().rolling(30, min_periods=30).mean()
        width = (rng / usual.replace(0, np.nan)).values
        known = ~np.isnan(bsl_val) & ~np.isnan(width)
        sit = known & (bsl_val >= 5) & (width >= 4.5)
        return sit, known

    # ---------- situation check ----------
    n_active, n_agree = 0, 0
    for coin in bars:
        for win in bars[coin]:
            df = bars[coin][win]
            if df is None or len(df) == 0:
                continue
            sit, known = situation(df)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            active = (f != 0) & known
            n_active += int(active.sum())
            n_agree += int((active & sit & (f > 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "mean excess 5-bar return of bets (vs coin's mean 5-bar return)"
    thr = "confirm: mean > 0 with t >= 2 and upper-minus-lower > 0; reject: mean < 0 with t <= -2"
    reading = ("Situation recomputed per window from closes (bars since the 8-close low <= 3 i.e. BarsSinceLow 8-bars >= 5; "
               "8-close range / mean |daily close change| over 30 bars >= 4.5), bars without that history left out of the check; "
               "a case is the first bet (forecast rise >= 2 from its lowest positive level since the last bet, from 0 after flat) "
               "in each 5-bar grid cell from each window's first row, the coin's mean 5-bar return is taken on that grid over all its windows, "
               "the day-clustered t sums deviations per UTC day with a G/(G-1) correction, and the median split puts forecasts "
               "above the median in the upper half and the rest in the lower half.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": "Fewer than 90 % of the bars with a non-zero forecast are long bars of the plan's situation "
                          "(close-low within the last 4 of 8 closes and an 8-day range of at least 4.5 usual daily moves).",
            "reading": reading,
        }

    # ---------- coin's mean 5-bar return on the grid ----------
    coin_mean = {}
    for coin in bars:
        rets = []
        for win in bars[coin]:
            df = bars[coin][win]
            if df is None or len(df) == 0:
                continue
            c = df["close"].astype(float).values
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] != 0:
                    rets.append(c[p + H] / c[p] - 1)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------- cases ----------
    cases = []  # (excess, forecast, day)
    for coin in bars:
        for win in bars[coin]:
            df = bars[coin][win]
            if df is None or len(df) == 0:
                continue
            c = df["close"].astype(float).values
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(c)
            ref = 0.0
            taken_cells = set()
            for i in range(n):
                fi = f[i]
                bet = False
                if fi <= 0:
                    ref = 0.0
                else:
                    if fi - ref >= BAND - 1e-12:
                        bet = True
                        ref = fi
                    else:
                        ref = min(ref, fi)
                if not bet:
                    continue
                cell = i // H
                if cell in taken_cells:
                    continue
                taken_cells.add(cell)
                if i + H >= n or not np.isfinite(c[i]) or not np.isfinite(c[i + H]) or c[i] == 0:
                    continue
                m = coin_mean.get(coin, np.nan)
                if not np.isfinite(m):
                    continue
                r = c[i + H] / c[i] - 1
                cases.append((r - m, float(fi), ts.iloc[i].date().isoformat()))

    n_cases = len(cases)
    days = sorted(set(d for _, _, d in cases))
    n_days = len(days)
    counts = {"cases": n_cases, "distinct days": n_days}

    mean_ex, t_val, diff = None, None, None
    if n_cases > 0:
        x = np.array([e for e, _, _ in cases])
        fv = np.array([fc for _, fc, _ in cases])
        dd = np.array([d for _, _, d in cases])
        mean_ex = float(x.mean())
        dev = pd.Series(x - mean_ex).groupby(dd).sum().values
        G = len(dev)
        if G > 1:
            var = np.sum(dev ** 2) * G / (G - 1) / (n_cases ** 2)
            se = np.sqrt(var)
            t_val = float(mean_ex / se) if se > 0 else None
        med = np.median(fv)
        up, lo = x[fv > med], x[fv <= med]
        if len(up) > 0 and len(lo) > 0:
            diff = float(up.mean() - lo.mean())

    sup_pass = None if diff is None else bool(diff > 0)
    result = {
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {"name": main_name, "value": mean_ex,
                         "statistic": None if t_val is None else {"name": "t of the mean, cases of one day together", "value": t_val},
                         "threshold": thr},
        "supporting_check": {"name": "upper-half minus lower-half mean excess return (median forecast split)",
                             "value": diff, "passed": sup_pass},
        "counts": counts,
        "reading": reading,
    }

    if n_cases < 30 or n_days < 30:
        result["status"] = "not observable"
        result["decided_by"] = ("Minimum not reached: fewer than 30 cases or cases on fewer than 30 distinct days "
                                f"({n_cases} cases, {n_days} days).")
        return result

    if mean_ex is not None and t_val is not None and mean_ex > 0 and t_val >= 2 and sup_pass:
        result["status"] = "confirmed"
        result["decided_by"] = "Confirm: the mean excess return is positive with t >= 2 and the upper-minus-lower difference is above 0."
    elif mean_ex is not None and t_val is not None and mean_ex < 0 and t_val <= -2:
        result["status"] = "rejected"
        result["decided_by"] = "Reject: the mean excess return is negative with t <= -2."
    else:
        result["status"] = "inconclusive"
        if t_val is not None and mean_ex > 0 and t_val >= 2:
            result["decided_by"] = "Inconclusive: a confirming t with an upper-minus-lower difference at or below 0."
        else:
            result["decided_by"] = "Inconclusive: the t lies between -2 and 2."
    return result
