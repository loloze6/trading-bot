import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    BAND = 2.0
    MIN_CASES = 100
    MIN_DAYS = 50
    PIERCE_COL = "debug_info.components.pierce_depth.last_history_value"
    CLOSE_COL = "debug_info.components.close_depth.last_history_value"

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            high = pd.to_numeric(df["high"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            prior_high = high.rolling(6, min_periods=6).max().shift(1)
            sit_price = ((high > prior_high) & (close < prior_high)).values
            if PIERCE_COL in df.columns and CLOSE_COL in df.columns:
                p_raw = pd.to_numeric(df[PIERCE_COL], errors="coerce").values
                c_raw = pd.to_numeric(df[CLOSE_COL], errors="coerce").values
                have_raw = ~np.isnan(p_raw) & ~np.isnan(c_raw)
                with np.errstate(invalid="ignore"):
                    sit_raw = (p_raw > 0) & (c_raw < 0)
                sit = np.where(have_raw, sit_raw, sit_price)
            else:
                sit = sit_price
            active = f != 0
            n_active += int(active.sum())
            n_agree += int((active & sit & (f < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90
    main_name = "mean unusual 3-bar move of short bets, signed short"
    threshold = "confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars where the high "
                           "pierces the prior 6-bar high and the close is back below it"
                           if n_active > 0 else "The forecast is never non-zero, so the test bets nothing."),
            "reading": "The situation is read from the recorded raw pierce and close-back values where present, else recomputed from prices (6-bar prior high, current bar excluded).",
        }

    # ---------- 2. Criterion ----------
    cases = []  # (unusual, absforecast, day)
    for coin, wins in bars.items():
        # normal drift: mean of non-overlapping 3-bar returns over all windows
        grid_rets = []
        prepared = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").values
            n = len(c)
            for i in range(0, n - H, H):
                if c[i] > 0 and not np.isnan(c[i]) and not np.isnan(c[i + H]):
                    grid_rets.append(c[i + H] / c[i] - 1.0)
            prepared.append(df)
        if not grid_rets:
            continue
        drift = float(np.mean(grid_rets))

        for df in prepared:
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            c = pd.to_numeric(df["close"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(f)
            # detect short bets
            bets = np.zeros(n, dtype=bool)
            ref = 0.0
            prev_short = False
            for i in range(n):
                if f[i] < 0:
                    s = -f[i]
                    if not prev_short:
                        ref = 0.0
                    if s - ref >= BAND:
                        bets[i] = True
                        ref = s
                    else:
                        ref = min(ref, s)
                    prev_short = True
                else:
                    ref = 0.0
                    prev_short = False
            # once per grid cell of H bars: first bet in the cell
            seen = set()
            for i in np.nonzero(bets)[0]:
                cell = i // H
                if cell in seen:
                    continue
                seen.add(cell)
                if i + H >= n:
                    continue
                if np.isnan(c[i]) or np.isnan(c[i + H]) or c[i] <= 0:
                    continue
                r = c[i + H] / c[i] - 1.0
                unusual = -(r - drift)
                cases.append((unusual, abs(f[i]), ts.iloc[i].strftime("%Y-%m-%d")))

    n_cases = len(cases)
    days = sorted(set(d for _, _, d in cases))
    n_days = len(days)
    counts = {"cases": n_cases, "distinct days": n_days}

    reading = ("A case is the first short bet (a fall of the forecast of at least 2 points from its least-short "
               "level since the last short bet, reset at flat or side change) in each 3-bar grid cell of a window, "
               "its return taken from that bar's close; the day-clustered t sums deviations per UTC day with a "
               "D/(D-1) correction; cases exactly at the median |forecast| belong to neither half; a shortfall "
               "of the minimum counts is reported as 'not observable'.")

    if n_cases == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "No short bet case was found, below the plan's minimum of 100 cases on 50 distinct days.",
            "reading": reading,
        }

    u = np.array([x[0] for x in cases], dtype=float)
    a = np.array([x[1] for x in cases], dtype=float)
    d = np.array([x[2] for x in cases])
    mean_u = float(np.mean(u))
    dev = u - mean_u
    day_sums = pd.Series(dev).groupby(d).sum().values
    D = len(day_sums)
    t_val = None
    if D > 1:
        var = float(np.sum(day_sums ** 2)) * D / (D - 1) / (n_cases ** 2)
        se = np.sqrt(var)
        if se > 0:
            t_val = mean_u / se

    med = float(np.median(a))
    above = u[a > med]
    below = u[a < med]
    if len(above) > 0 and len(below) > 0:
        diff = float(np.mean(above) - np.mean(below))
        sup_pass = diff >= 0
        sup_val = diff
    else:
        sup_pass = None
        sup_val = None

    main = {"name": main_name, "value": mean_u,
            "statistic": {"name": "t of the mean, cases clustered by day",
                          "value": float(t_val) if t_val is not None else None},
            "threshold": threshold}
    support = {"name": "mean unusual move above-median |forecast| minus below-median",
               "value": sup_val, "passed": sup_pass}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"The plan needs at least {MIN_CASES} cases on at least {MIN_DAYS} distinct days; "
                   f"the record has {n_cases} cases on {n_days} days.")
    elif t_val is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_u > 0 and t_val >= 2:
        if sup_pass is True:
            status = "confirmed"
            decided = "The mean unusual move is positive with t >= 2 and the supporting check passes."
        else:
            status = "inconclusive"
            decided = "The mean unusual move is positive with t >= 2 but the supporting check fails, which the plan calls inconclusive."
    elif mean_u < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean unusual move is negative with t <= -2: the price moves on in the sweep's direction."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
