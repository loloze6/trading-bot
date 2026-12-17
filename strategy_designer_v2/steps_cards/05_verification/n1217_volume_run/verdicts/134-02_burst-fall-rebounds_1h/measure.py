import numpy as np
import pandas as pd


def measure(bars):
    H = 48
    BAND = 2.0
    MIN_DAYS = 30
    FALL_COL = "debug_info.components.fall_size.last_history_value"
    SHARE_COL = "debug_info.components.burst_share.last_history_value"

    def to_ts(s):
        if np.issubdtype(s.dtype, np.number):
            unit = "ms" if s.dropna().abs().max() > 1e11 else "s"
            return pd.to_datetime(s, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float)
            vol = df["volume"].astype(float)
            fc = df["forecast"].astype(float).fillna(0.0)

            # recomputed raw values (used only where the recorded value is missing)
            fall_re = close / close.shift(24) - 1.0
            vol_sum = vol.rolling(24, min_periods=24).sum()
            top2 = vol.rolling(24, min_periods=24).apply(
                lambda a: np.sort(a)[-2:].sum(), raw=True)
            share_re = top2 / vol_sum.replace(0, np.nan)

            fall = df[FALL_COL].astype(float) if FALL_COL in df.columns else pd.Series(np.nan, index=df.index)
            share = df[SHARE_COL].astype(float) if SHARE_COL in df.columns else pd.Series(np.nan, index=df.index)
            fall = fall.where(fall.notna(), fall_re)
            share = share.where(share.notna(), share_re)

            situation = (fall < 0) & (share >= 0.5 - 1e-12)
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "mean excess 48-bar return of cases over the coin's normal 48-bar drift"
    threshold = "confirm: mean > 0 with day-pooled t >= 2 and check passing; reject: mean < 0 with t <= -2"
    sup_name = "mean excess of cases with forecast above the cases' median minus below it"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"distinct days with cases": None, "cases": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars of the plan's "
                           "situation (24-bar return below 0 and top-2 hourly volumes at least half the 24-bar volume)"
                           if n_active > 0 else "The record has no bar with a non-zero forecast."),
            "reading": "Situation computed from the recorded raw component values, recomputed from prices where missing.",
        }

    # ---------- 2. criterion ----------
    cases = []  # (coin, day, signed excess, forecast)
    for coin, wins in bars.items():
        # normal drift: mean of non-overlapping 48-bar returns over all windows of the coin
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = df["close"].astype(float).to_numpy()
            for i in range(0, len(c) - H, H):
                if c[i] > 0 and np.isfinite(c[i]) and np.isfinite(c[i + H]):
                    grid_rets.append(c[i + H] / c[i] - 1.0)
        if not grid_rets:
            continue
        drift = float(np.mean(grid_rets))

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).to_numpy()
            fc = df["forecast"].astype(float).fillna(0.0).to_numpy()
            ts = to_ts(df["timestamp"])
            n = len(df)

            # bets: rise of the forecast on its side of at least the band from its lowest level since last bet
            bets = []
            side_prev = 0
            base = 0.0
            for i in range(n):
                f = fc[i]
                side = 1 if f > 0 else (-1 if f < 0 else 0)
                if side == 0:
                    side_prev = 0
                    base = 0.0
                    continue
                mag = abs(f)
                if side != side_prev:
                    base = 0.0
                if mag - base >= BAND - 1e-12:
                    bets.append((i, side))
                    base = mag
                else:
                    base = min(base, mag)
                side_prev = side

            # once per 48-bar grid cell: the first bet in the cell
            seen = set()
            for i, side in bets:
                cell = i // H
                if cell in seen:
                    continue
                seen.add(cell)
                if i + H >= n:
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                r = c[i + H] / c[i] - 1.0
                ex = side * (r - drift)
                day = ts.iloc[i].strftime("%Y-%m-%d")
                cases.append((coin, day, ex, fc[i]))

    n_cases = len(cases)
    days = sorted(set(cd[1] for cd in cases))
    n_days = len(days)
    counts = {"distinct days with cases": n_days, "cases": n_cases}

    mean_ex = None
    t = None
    if n_cases > 0:
        x = np.array([cd[2] for cd in cases])
        mean_ex = float(x.mean())
        if n_days >= 2:
            dser = pd.Series(x - mean_ex, index=[cd[1] for cd in cases]).groupby(level=0).sum()
            G = len(dser)
            var = (dser.to_numpy() ** 2).sum() * G / (G - 1)
            se = np.sqrt(var) / n_cases
            t = float(mean_ex / se) if se > 0 else None

    sup_val = None
    sup_pass = None
    if n_cases > 0:
        f = np.array([cd[3] for cd in cases])
        x = np.array([cd[2] for cd in cases])
        med = np.median(f)
        hi = x[f > med]
        lo = x[f < med]
        if len(hi) > 0 and len(lo) > 0:
            sup_val = float(hi.mean() - lo.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    reading = ("A case is the first long bet (forecast rise of at least 2 points from its low since the last bet) in "
               "each 48-bar grid cell of a window; the day-pooled t sums the cases' deviations per UTC day of the "
               "signal bar; cases tied at the median forecast are left out of the supporting check; fewer than 30 "
               "days gives 'not observable'.")

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} distinct days with cases, below the plan's minimum of 30."
    elif t is None:
        status = "inconclusive"
        decided = "The t of the mean excess return could not be computed."
    elif mean_ex > 0 and t >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The mean excess 48-bar return is positive with a t of 2 or more and the supporting check passes."
        else:
            status = "inconclusive"
            decided = "A confirming t with the supporting check failing is inconclusive."
    elif mean_ex < 0 and t <= -2:
        status = "rejected"
        decided = "The mean excess 48-bar return is negative with a t of -2 or less."
    else:
        status = "inconclusive"
        decided = "The t of the mean excess 48-bar return lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_ex,
            "statistic": {"name": "t of the mean, cases of one day pooled", "value": t} if t is not None else None,
            "threshold": threshold,
        },
        "supporting_check": {"name": sup_name, "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
