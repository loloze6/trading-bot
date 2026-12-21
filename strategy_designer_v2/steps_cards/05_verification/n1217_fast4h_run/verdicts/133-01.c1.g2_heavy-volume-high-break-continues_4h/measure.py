import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    BAND = 2.0
    MIN_CASES = 100
    MIN_DAYS = 60

    # ---------- 1. Situation check: close above the prior 6-bar high (bar t excluded), long ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            high = pd.to_numeric(d["high"], errors="coerce")
            close = pd.to_numeric(d["close"], errors="coerce")
            prior_high = high.shift(1).rolling(6, min_periods=6).max()
            evaluable = prior_high.notna() & close.notna() & fc.notna()
            active = evaluable & (fc != 0)
            situ = close > prior_high
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {
                "name": "mean unusual 3-bar move per case, long",
                "value": None,
                "statistic": None,
                "threshold": "positive with day-pooled t >= 2 to confirm; negative with t <= -2 to reject",
            },
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": (
                "Fewer than 90% of the bars with a non-zero forecast are long bars whose close is above "
                "the highest high of the 6 prior bars, as the plan's Fidelity situation requires."
            ),
            "reading": (
                "The breakout is recomputed per window from the record's highs and closes; bars with "
                "fewer than 6 prior bars in their window are left out of the check."
            ),
        }

    # ---------- 2. Cases: bets (forecast rise >= band from its low since last bet), once per 3-bar grid cell ----------
    cases = []  # (coin, ret, entry_forecast, day)
    drift = {}
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)

            # normal drift samples: non-overlapping grid 0, 3, 6, ...
            for i in range(0, n - H, H):
                c0, c1 = close[i], close[i + H]
                if np.isfinite(c0) and np.isfinite(c1) and c0 > 0:
                    grid_rets.append(c1 / c0 - 1.0)

            # bets (long side only)
            low = 0.0
            bet_idx = []
            for i in range(n):
                f = fc[i]
                if f <= 0:
                    low = 0.0
                    continue
                if f - low >= BAND:
                    bet_idx.append(i)
                    low = f
                else:
                    low = min(low, f)

            seen_cells = set()
            for i in bet_idx:
                cell = i // H
                if cell in seen_cells:
                    continue
                seen_cells.add(cell)
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1) and c0 > 0):
                    continue
                day = ts.iloc[i].strftime("%Y-%m-%d")
                coin_cases.append((c1 / c0 - 1.0, fc[i], day))
        drift[coin] = float(np.mean(grid_rets)) if len(grid_rets) > 0 else np.nan
        for r, f, day in coin_cases:
            if np.isfinite(drift[coin]):
                cases.append((coin, r - drift[coin], f, day))

    n_cases = len(cases)
    days = sorted(set(c[3] for c in cases))
    n_days = len(days)

    mean_u = None
    t_val = None
    if n_cases > 0:
        u = np.array([c[1] for c in cases], dtype=float)
        mean_u = float(u.mean())
        dev = u - mean_u
        day_sums = pd.Series(dev).groupby(pd.Series([c[3] for c in cases])).sum().to_numpy()
        G = len(day_sums)
        if G > 1:
            var = (G / (G - 1.0)) * np.sum(day_sums ** 2) / (n_cases ** 2)
            se = np.sqrt(var)
            t_val = float(mean_u / se) if se > 0 else None

    # supporting check
    sup_val = None
    sup_pass = None
    if n_cases > 0:
        fvals = np.array([c[2] for c in cases], dtype=float)
        u = np.array([c[1] for c in cases], dtype=float)
        med = np.median(fvals)
        hi = u[fvals > med]
        lo = u[fvals < med]
        if len(hi) > 0 and len(lo) > 0:
            sup_val = float(hi.mean() - lo.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided_by = (
            f"The plan needs at least {MIN_CASES} cases on at least {MIN_DAYS} distinct days; "
            f"the record has {n_cases} cases on {n_days} days."
        )
    elif t_val is None:
        status = "inconclusive"
        decided_by = "The day-pooled t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_u > 0 and t_val >= 2 and sup_pass:
        status = "confirmed"
        decided_by = "The mean unusual move is positive with t >= 2 and heavy-volume cases beat thin ones."
    elif mean_u < 0 and t_val <= -2:
        status = "rejected"
        decided_by = "The mean unusual move is negative with t <= -2."
    elif mean_u > 0 and t_val >= 2:
        status = "inconclusive"
        decided_by = "The mean unusual move is positive with t >= 2 but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided_by = "The day-pooled t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": {
            "name": "mean unusual 3-bar move per case, long",
            "value": mean_u,
            "statistic": ({"name": "t of the mean, cases of one day pooled", "value": t_val} if t_val is not None else None),
            "threshold": "positive with t >= 2 (and supporting check) to confirm; negative with t <= -2 to reject",
        },
        "supporting_check": {
            "name": "mean unusual move above-median entry forecast minus below-median",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided_by,
        "reading": (
            "A case is the first bet (forecast rise of at least 2 points from its low since the last bet, from 0 after a flat) "
            "in each 3-bar grid cell counted from each window's first row, needing a close 3 bars later in the same window; "
            "the drift is the coin's mean non-overlapping 3-bar return over all its windows; the day is the signal bar's UTC date "
            "and the day-pooled standard error uses the G/(G-1) correction; cases tied at the median forecast are left out of the "
            "supporting check; and the plan's minimum of 100 cases on 60 days, when not reached, gives 'not observable'."
        ),
    }
