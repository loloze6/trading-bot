import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    BAND = 2.0
    MIN_DAYS = 100
    BRK_COL = "debug_info.components.breakout.last_history_value"
    VOL_COL = "debug_info.components.volume.last_history_value"

    def prep(df):
        df = df.copy().reset_index(drop=True)
        df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
        df = df.sort_values("timestamp").reset_index(drop=True)
        return df

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        prepared[coin] = {}
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = prep(df)
            prepared[coin][w] = df
            high = df["high"].astype(float)
            close = df["close"].astype(float)
            vol = df["volume"].astype(float)
            # recompute from prices, within the window only
            prior_high = high.shift(1).rolling(6, min_periods=6).max()
            brk_price = close - prior_high  # sign is what matters (> 0)
            vol_mean = vol.shift(1).rolling(30, min_periods=30).mean()
            vr_price = vol / vol_mean.replace(0, np.nan)
            brk_raw = df[BRK_COL].astype(float) if BRK_COL in df.columns else pd.Series(np.nan, index=df.index)
            vol_raw = df[VOL_COL].astype(float) if VOL_COL in df.columns else pd.Series(np.nan, index=df.index)
            brk = brk_raw.where(brk_raw.notna(), brk_price)
            vr = vol_raw.where(vol_raw.notna(), vr_price)
            situation = (brk > 0) & (vr >= 1.5)
            f = df["forecast"].astype(float).fillna(0.0)
            active = f != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (f > 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("No active bars in the record." if n_active == 0 else
                           "Fewer than 90% of the bars with a nonzero forecast are long bars of the plan's situation "
                           "(close above the prior 6-bar high with volume at least 1.5x its prior 30-bar mean)."),
            "reading": "Situation taken from the recorded raw component values where present, else recomputed from the window's prices.",
        }

    # ---------- 2. criterion ----------
    cases = []  # (excess, forecast, day)
    for coin, wins in prepared.items():
        # normal 3-bar drift over all windows of the coin, non-overlapping grid
        grid_rets = []
        for w, df in wins.items():
            c = df["close"].astype(float).values
            for i in range(0, len(c) - H, H):
                if c[i] > 0 and np.isfinite(c[i]) and np.isfinite(c[i + H]):
                    grid_rets.append(c[i + H] / c[i] - 1.0)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w, df in wins.items():
            f = df["forecast"].astype(float).fillna(0.0).values
            c = df["close"].astype(float).values
            ts = df["timestamp"]
            n = len(df)
            # long bets: rise of >= BAND from lowest long level since last bet (from 0 after flat/short)
            is_bet = np.zeros(n, dtype=bool)
            ref = 0.0
            for i in range(n):
                fi = f[i]
                if fi <= 0:
                    ref = 0.0
                    continue
                if fi - ref >= BAND:
                    is_bet[i] = True
                    ref = fi
                else:
                    ref = min(ref, fi)
            # once per 3-bar grid cell: first bet in the cell
            for start in range(0, n, H):
                idx = None
                for i in range(start, min(start + H, n)):
                    if is_bet[i]:
                        idx = i
                        break
                if idx is None or idx + H >= n:
                    continue
                if not (np.isfinite(c[idx]) and np.isfinite(c[idx + H]) and c[idx] > 0):
                    continue
                r = c[idx + H] / c[idx] - 1.0
                cases.append((r - drift, f[idx], ts.iloc[idx].date()))

    n_cases = len(cases)
    days = sorted(set(d for _, _, d in cases))
    n_days = len(days)

    mean_ex = None
    t = None
    if n_cases > 0:
        x = np.array([e for e, _, _ in cases], dtype=float)
        mean_ex = float(x.mean())
        if n_days >= 2:
            dev = pd.Series(x - mean_ex, index=[d for _, _, d in cases]).groupby(level=0).sum().values
            G = len(dev)
            se = np.sqrt(G / (G - 1) * np.sum(dev ** 2)) / n_cases
            t = float(mean_ex / se) if se > 0 else None

    sup_val = None
    sup_pass = None
    if n_cases > 0:
        fc = np.array([fv for _, fv, _ in cases], dtype=float)
        x = np.array([e for e, _, _ in cases], dtype=float)
        med = np.median(fc)
        above = x[fc > med]
        below = x[fc < med]
        if len(above) > 0 and len(below) > 0:
            sup_val = float(above.mean() - below.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    main = {
        "name": "mean excess 3-bar return of long bets over the coin's normal 3-bar drift",
        "value": mean_ex,
        "statistic": {"name": "t of the mean, deviations summed per day", "value": t} if t is not None else None,
        "threshold": "confirm: positive with t >= 2 and supporting check passing; reject: negative with t <= -2",
    }
    support = {"name": "mean excess, forecast above median minus below median", "value": sup_val, "passed": sup_pass}
    counts = {"distinct days with cases": n_days, "cases": n_cases}
    reading = ("A case is the first long bet (forecast rise >= 2 points from its lowest long level since the last bet) "
               "in each 3-bar grid cell from the window's first row, its return taken from that bet bar's close; drift is the "
               "mean of the coin's non-overlapping 3-bar grid returns over all its windows; the day-clustered t uses a G/(G-1) "
               "factor so that one case per day gives the ordinary t; cases at the median forecast are left out of the "
               "supporting check; and the plan's 100-day minimum is applied as 'not observable'.")

    if n_days < MIN_DAYS:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": main,
            "supporting_check": support,
            "counts": counts,
            "decided_by": f"Fewer than {MIN_DAYS} distinct days with cases ({n_days}).",
            "reading": reading,
        }

    if t is not None and mean_ex is not None and mean_ex > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The mean excess 3-bar return is positive with t >= 2 and the supporting check passes."
    elif t is not None and mean_ex is not None and mean_ex < 0 and t <= -2:
        status = "rejected"
        decided = "The mean excess 3-bar return is negative with t <= -2."
    elif t is not None and t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting check fails."
    else:
        status = "inconclusive"
        decided = "t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
