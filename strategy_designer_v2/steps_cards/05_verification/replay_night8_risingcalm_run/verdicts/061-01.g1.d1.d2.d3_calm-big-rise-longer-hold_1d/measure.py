import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    BAND = 2.0
    MIN_DAYS = 30
    RAW = "debug_info.components.rise_in_std.last_history_value"

    # ---------- 1. Situation check: rise day (1-day return / 30-day std > 0), long side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(df["close"], errors="coerce").values
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").values
            else:
                raw = np.full(len(df), np.nan)
            # recompute the sign of the 1-day return where the component is not recorded
            prev = np.concatenate([[np.nan], close[:-1]])
            ret1 = close / prev - 1.0
            rise = np.where(np.isnan(raw), ret1 > 0, raw > 0)
            rise = np.where(np.isnan(raw) & np.isnan(ret1), False, rise)
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & rise & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "mean 10-bar unusual move (return minus coin's normal 10-bar drift) after long bets"
    threshold = "confirm: mean > 0 with day-clustered t >= 2 and supporting check passing; reject: mean < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are rise days "
                           "(1-day return over 30-day std > 0) with a positive (long) forecast, "
                           "so the config does not do what the plan's Fidelity says."
                           if n_active > 0 else "The record has no bar with a non-zero forecast."),
            "reading": "The situation is a rise day (raw rise_in_std > 0, or the 1-day return > 0 where it is not recorded) on the long side.",
        }

    # ---------- 2. Criterion ----------
    cases = []  # (coin, day, forecast, unusual)
    for coin, wins in bars.items():
        # normal 10-bar drift: non-overlapping 10-bar returns over all windows of the coin
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").values
            for i in range(0, len(close) - H, H):
                r = close[i + H] / close[i] - 1.0
                if np.isfinite(r):
                    grid_rets.append(r)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(df["close"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            # bets on the long side: rise of >= BAND from the lowest level since the last bet
            bet = np.zeros(n, dtype=bool)
            low = 0.0
            for i in range(n):
                f = fc[i]
                if f <= 0:
                    low = 0.0
                    continue
                if f - low >= BAND:
                    bet[i] = True
                    low = f
                else:
                    low = min(low, f)
            # one case per 10-bar grid cell: the first bet in the cell
            for start in range(0, n, H):
                idx = np.where(bet[start:start + H])[0]
                if len(idx) == 0:
                    continue
                t = start + int(idx[0])
                if t + H >= n:
                    continue
                r = close[t + H] / close[t] - 1.0
                if not np.isfinite(r) or pd.isna(ts.iloc[t]):
                    continue
                day = ts.iloc[t].normalize()
                cases.append((coin, str(day), float(fc[t]), float(r - drift)))

    n_cases = len(cases)
    days = sorted(set(c[1] for c in cases))
    n_days = len(days)

    mean_u = None
    t_stat = None
    if n_cases > 0:
        u = np.array([c[3] for c in cases])
        mean_u = float(u.mean())
        dev = pd.Series(u - mean_u).groupby([c[1] for c in cases]).sum().values
        G = len(dev)
        if G > 1:
            var = (G / (G - 1)) * np.sum(dev ** 2) / (n_cases ** 2)
            se = np.sqrt(var)
            t_stat = float(mean_u / se) if se > 0 else None

    # supporting check: above-median minus below-median forecast cases
    sup_val = None
    sup_pass = None
    if n_cases > 0:
        f_arr = np.array([c[2] for c in cases])
        u = np.array([c[3] for c in cases])
        med = np.median(f_arr)
        hi = u[f_arr > med]
        lo = u[f_arr < med]
        if len(hi) > 0 and len(lo) > 0:
            sup_val = float(hi.mean() - lo.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    counts = {"distinct case days": n_days, "cases": n_cases}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Fewer than 30 distinct case days over all coins and windows ({n_days})."
    elif t_stat is None:
        status = "inconclusive"
        decided = "The t of the mean unusual move could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_u > 0 and t_stat >= 2 and sup_pass:
        status = "confirmed"
        decided = "The mean unusual move is positive with a t of 2 or more and the supporting check passes."
    elif t_stat >= 2:
        status = "inconclusive"
        decided = "A t of 2 or more with the supporting check failing is inconclusive."
    elif mean_u < 0 and t_stat <= -2:
        status = "rejected"
        decided = "The mean unusual move is negative with a t of -2 or less."
    else:
        status = "inconclusive"
        decided = "The t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": {
            "name": main_name,
            "value": mean_u,
            "statistic": ({"name": "t of the mean, cases of one day taken together", "value": t_stat}
                          if t_stat is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean unusual move above median forecast minus below median",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": ("A case is the first long bet (forecast rise of >= 2 points from its lowest level since the last bet, "
                    "from 0 after a flat) in each 10-bar grid cell from each window's first row, cases without 10 bars "
                    "left in the window are dropped, the normal drift is the mean of each coin's non-overlapping 10-bar "
                    "returns over all its windows, the day-clustered t uses a G/(G-1) correction, and cases exactly at "
                    "the median forecast are in neither half of the supporting check."),
    }
