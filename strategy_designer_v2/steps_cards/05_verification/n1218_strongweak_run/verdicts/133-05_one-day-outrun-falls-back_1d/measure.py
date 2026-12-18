import numpy as np
import pandas as pd


def measure(bars):
    H = 2
    BAND = 2.0
    RAW = "debug_info.components.lead.last_history_value"

    def _raw_from_prices(df):
        # coin's 1-bar log move minus the equal-weighted mean of all run coins' 1-bar log moves (coin included)
        c = pd.to_numeric(df["close"], errors="coerce")
        moves = [np.log(c / c.shift(1))]
        k = 1
        while f"other_close_{k}" in df.columns:
            oc = pd.to_numeric(df[f"other_close_{k}"], errors="coerce")
            moves.append(np.log(oc / oc.shift(1)))
            k += 1
        m = pd.concat(moves, axis=1)
        return moves[0] - m.mean(axis=1, skipna=True)

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            if raw.isna().any():
                raw = raw.fillna(_raw_from_prices(df))
            active = f.notna() & (f != 0)
            n_active += int(active.sum())
            n_agree += int((active & (raw > 0) & (f < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean unusual 2-bar move of short cases, short direction"
    threshold = "confirm: mean > 0 with day-clustered t >= 2 and slope > 0; reject: mean < 0 with t <= -2"
    reading = ("A case is a short bet per the holding-period rule (the forecast's short magnitude rising by >= 2 points "
               "from its lowest level on the short side since its last bet, reset to 0 when flat, starting from 0 each window), "
               "taken once per non-overlapping 2-bar grid cell of each window (its first bet in the cell), with the 2-bar return "
               "from that bar's close inside the window; drift is the coin's mean 2-bar return on the grid of all its windows; "
               "the t clusters cases by UTC day; the plan's 'fewer than 100 distinct days' minimum is applied as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars where the coin's one-day "
                           "return exceeded the group average (raw component > 0, forecast < 0)."),
            "reading": reading,
        }

    # ---------- criterion ----------
    cases = []  # (coin, day, ret, absf)
    drift = {}
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").values
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            # normal drift grid
            for p in range(0, n - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    grid_rets.append(c[p + H] / c[p] - 1.0)
            # bets on the short side
            bet = np.zeros(n, dtype=bool)
            ref = 0.0
            for i in range(n):
                s = -f[i] if f[i] < 0 else 0.0
                if s <= 0:
                    ref = 0.0
                    continue
                if s - ref >= BAND:
                    bet[i] = True
                    ref = s
                else:
                    ref = min(ref, s)
            for start in range(0, n, H):
                idx = [i for i in range(start, min(start + H, n)) if bet[i]]
                if not idx:
                    continue
                i = idx[0]
                if i + H >= n:
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                coin_cases.append((coin, ts.iloc[i].floor("D"), c[i + H] / c[i] - 1.0, abs(f[i])))
        drift[coin] = float(np.mean(grid_rets)) if grid_rets else np.nan
        cases.extend(coin_cases)

    vals, absf, days = [], [], []
    for coin, day, r, af in cases:
        d = drift.get(coin, np.nan)
        if not np.isfinite(d):
            continue
        vals.append(-(r - d))
        absf.append(af)
        days.append(day)
    vals = np.array(vals, dtype=float)
    absf = np.array(absf, dtype=float)
    n_cases = int(len(vals))
    n_days = int(len(set(days)))

    mean = float(vals.mean()) if n_cases > 0 else None
    tstat = None
    if n_cases > 1 and n_days > 1:
        dev = pd.Series(vals - mean).groupby(pd.Index(days)).sum().values
        G = len(dev)
        se = np.sqrt(G / (G - 1) * np.sum(dev ** 2)) / n_cases
        if se > 0:
            tstat = float(mean / se)
    slope = None
    if n_cases > 1 and np.var(absf) > 0:
        x = absf - absf.mean()
        slope = float(np.sum(x * (vals - mean)) / np.sum(x * x))
    slope_ok = None if slope is None else bool(slope > 0)

    counts = {"distinct days carrying cases": n_days, "cases": n_cases}

    if n_days < 100:
        status = "not observable"
        decided = f"Only {n_days} distinct days carry cases, fewer than the plan's minimum of 100."
    elif tstat is None:
        status = "inconclusive"
        decided = "The t of the mean unusual move could not be computed, so neither confirm nor reject is met."
    elif mean > 0 and tstat >= 2 and slope_ok:
        status = "confirmed"
        decided = "Mean unusual move positive with t >= 2 and a positive slope on |forecast| (confirm rule)."
    elif mean < 0 and tstat <= -2:
        status = "rejected"
        decided = "Mean unusual move negative with t <= -2 (reject rule)."
    elif mean > 0 and tstat >= 2:
        status = "inconclusive"
        decided = "A confirming t with a slope on |forecast| of 0 or below (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean,
            "statistic": None if tstat is None else {"name": "t of the mean, cases of one day summed", "value": tstat},
            "threshold": threshold,
        },
        "supporting_check": {"name": "OLS slope of unusual move on |forecast|", "value": slope, "passed": slope_ok},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
