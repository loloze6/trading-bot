import re
import numpy as np
import pandas as pd


def measure(bars):
    H = 5             # plan horizon, bars
    BAND = 2.0        # holding-period band (forecast points), forecast.md 7
    Z_WIN, Z_MIN = 60, 20
    MIN_CASE_DAYS = 30
    GAP_COL = "debug_info.components.gap_behind.last_history_value"

    def other_close_cols(df):
        cols = [c for c in df.columns if re.fullmatch(r"other_close_\d+", str(c))]
        return sorted(cols, key=lambda c: int(c.split("_")[-1]))

    total_active = 0
    total_agree = 0
    cases = []  # dicts: rel, absf, day

    for coin in sorted(bars.keys()):
        for win in sorted(bars[coin].keys(), key=lambda w: str(w)):
            df = bars[coin][win]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            n = len(df)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float).values
            ocols = other_close_cols(df)
            if ocols:
                O = df[ocols].apply(pd.to_numeric, errors="coerce").astype(float).values
            else:
                O = np.full((n, 0), np.nan)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).astype(float).values

            # ---- the gap, recomputed from prices (inside the window only) ----
            with np.errstate(divide="ignore", invalid="ignore"):
                coin_l5 = np.full(n, np.nan)
                coin_l5[H:] = np.log(close[H:] / close[:-H])
                oth_l5 = np.full(O.shape, np.nan)
                if O.shape[1] > 0 and n > H:
                    oth_l5[H:] = np.log(O[H:] / O[:-H])
            gap = np.full(n, np.nan)
            for i in range(n):
                row = oth_l5[i]
                row = row[np.isfinite(row)]
                if len(row) == 0 or not np.isfinite(coin_l5[i]):
                    continue
                k = max(1, int(np.ceil(len(row) / 3.0)))
                lead = np.sort(row)[::-1][:k]
                gap[i] = lead.mean() - coin_l5[i]
            if GAP_COL in df.columns:
                rec = pd.to_numeric(df[GAP_COL], errors="coerce").astype(float).values
                gap = np.where(np.isfinite(rec), rec, gap)
            gs = pd.Series(gap)
            mu = gs.rolling(Z_WIN, min_periods=Z_MIN).mean()
            sd = gs.rolling(Z_WIN, min_periods=Z_MIN).std(ddof=1)
            z = ((gs - mu) / sd.replace(0, np.nan)).values
            situation = np.isfinite(z) & (z >= 2.0 - 1e-9)

            active = fc != 0
            total_active += int(active.sum())
            total_agree += int((active & situation & (fc < 0)).sum())

            # ---- bets on the negative side (forecast.md 7) ----
            bet = np.zeros(n, dtype=bool)
            ref = 0.0
            prev_side = 0
            for i in range(n):
                f = fc[i]
                side = -1 if f < 0 else (1 if f > 0 else 0)
                if side != -1:
                    ref = 0.0
                    prev_side = side
                    continue
                m = -f
                if prev_side != -1:
                    ref = 0.0
                if m - ref >= BAND - 1e-12:
                    bet[i] = True
                    ref = m
                else:
                    ref = min(ref, m)
                prev_side = -1

            # ---- cases: first bet in each 5-bar grid cell ----
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            for g in range(0, n, H):
                idx = [i for i in range(g, min(g + H, n)) if bet[i]]
                if not idx:
                    continue
                t = idx[0]
                if t + H >= n:
                    continue
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r_coin = c1 / c0 - 1.0
                rets = [r_coin]
                for j in range(O.shape[1]):
                    a, b = O[t, j], O[t + H, j]
                    if np.isfinite(a) and np.isfinite(b) and a > 0:
                        rets.append(b / a - 1.0)
                rel = r_coin - float(np.mean(rets))
                if pd.isna(ts.iloc[t]):
                    continue
                cases.append({"rel": rel, "absf": abs(fc[t]),
                              "day": ts.iloc[t].strftime("%Y-%m-%d")})

    agreement = (total_agree / total_active) if total_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    reading = ("Situation = gap (leaders = top ceil(n/3) of the other coins with data, mean 5-day log move, minus "
               "the coin's) with a rolling 60-bar z-score (min 20, current bar included) >= 2, short side; a case is "
               "the first negative-side bet (rise of at least 2 points) in each 5-bar grid cell, its return taken from "
               "that bar's close; the market is the equal-weight mean of the coin and other coins' simple 5-day "
               "returns; t is the mean over its standard error with deviations summed per day; 'larger' cases are "
               "those strictly above the median absolute forecast; fewer than 30 case-days is 'not observable'.")
    threshold = "confirm t <= -2 (with supporting check < 0); reject t >= +2"
    mm_name = "mean 5-day return of the coin minus the market after a short case"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(total_active), "active bars in situation on short side": int(total_agree)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are bars where the gap's z-score is "
                           "2 or more with a negative forecast."),
            "reading": reading,
        }

    rel = np.array([c["rel"] for c in cases], dtype=float)
    absf = np.array([c["absf"] for c in cases], dtype=float)
    days = np.array([c["day"] for c in cases])
    n_cases = int(len(rel))
    n_days = int(len(np.unique(days))) if n_cases else 0

    mean_rel = float(rel.mean()) if n_cases else None
    t_val = None
    if n_cases and n_days >= 2:
        dev = pd.Series(rel - mean_rel).groupby(days).sum().values
        var_sum = float(np.sum(dev ** 2)) * n_days / (n_days - 1)
        se = np.sqrt(var_sum) / n_cases
        if se > 0:
            t_val = float(mean_rel / se)

    sup_val = None
    if n_cases:
        med = float(np.median(absf))
        big = rel[absf > med]
        small = rel[absf <= med]
        if len(big) and len(small):
            sup_val = float(big.mean() - small.mean())
    sup_pass = None if sup_val is None else bool(sup_val < 0)

    counts = {"independent case-days": n_days, "cases": n_cases}
    main = {"name": mm_name, "value": mean_rel,
            "statistic": None if t_val is None else {"name": "t of the mean, by day", "value": t_val},
            "threshold": threshold}
    support = {"name": "larger-forecast cases minus smaller-forecast cases, relative return",
               "value": sup_val, "passed": sup_pass}

    if n_days < MIN_CASE_DAYS:
        status = "not observable"
        decided = f"Only {n_days} independent case-days, below the plan's minimum of 30."
    elif t_val is None:
        status = "inconclusive"
        decided = "The t of the mean relative return could not be computed (zero spread)."
    elif t_val <= -2:
        if sup_pass:
            status = "confirmed"
            decided = "The mean relative return has t <= -2 and the supporting check is below 0."
        else:
            status = "inconclusive"
            decided = "The mean relative return has t <= -2 but the supporting check is not below 0."
    elif t_val >= 2:
        status = "rejected"
        decided = "The mean relative return has t >= +2: the laggard catches up with the market."
    else:
        status = "inconclusive"
        decided = "The t of the mean relative return lies between -2 and +2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
