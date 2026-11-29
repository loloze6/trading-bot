import numpy as np
import pandas as pd


def _to_utc(ts):
    s = pd.Series(ts)
    if pd.api.types.is_numeric_dtype(s):
        v = float(np.nanmax(np.abs(s.values))) if len(s) else 0.0
        unit = "ns" if v > 1e17 else ("us" if v > 1e14 else ("ms" if v > 1e11 else "s"))
        return pd.to_datetime(s, unit=unit, utc=True)
    return pd.to_datetime(s, utc=True)


def measure(bars):
    H = 5
    BAND = 2.0
    PERIOD = 30
    THR = -0.8

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float)
            fc = df["forecast"].astype(float).fillna(0.0)
            hi = close.rolling(PERIOD, min_periods=PERIOD).max()
            lo = close.rolling(PERIOD, min_periods=PERIOD).min()
            half = (hi - lo) / 2.0
            mid = (hi + lo) / 2.0
            pos = pd.Series(np.where(half > 0, (close - mid) / half.replace(0, np.nan), 0.0), index=df.index)
            pos[hi.isna()] = np.nan
            reg = df["regime"].astype(str) if "regime" in df.columns else pd.Series([""] * len(df))
            for i in range(len(df)):
                f = fc.iloc[i]
                if f == 0:
                    continue
                n_active += 1
                p = pos.iloc[i]
                if np.isnan(p):
                    in_sit = reg.iloc[i] == "mean_reversion"
                else:
                    in_sit = p <= THR + 1e-9
                if in_sit and f < 0:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean unusual 5-bar move per short case vs holding the coin"
    thr_words = "mean > 0 with day-clustered t >= 2 to confirm; mean < 0 with t <= -2 to reject"
    reading = ("Donchian position recomputed as (close - mid)/(half range) over the window's last 30 closes including the current one, "
               "falling back to the recorded regime on the first 29 bars of a window; a case is the first short bet (rise of |forecast| "
               "on the short side by >= 2 from its trough since the last bet, reset at flat) in each 5-bar grid cell from the window's "
               "first row; drift is the coin's mean non-overlapping 5-bar return over all its windows; t is cluster-robust by UTC day "
               "with G/(G-1) correction; the flatter half is |forecast| above the median, the other half at or below; the plan's "
               "30-distinct-day count is applied as the minimum count (not observable).")

    if n_active == 0 or not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement) if agreement is not None else 0.0, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr_words},
            "supporting_check": None,
            "counts": {"distinct days carrying cases": 0},
            "decided_by": ("No active bars in the record." if n_active == 0 else
                           "Fewer than 90% of the bars with a non-zero forecast are short bars with the close in the bottom tenth "
                           "of its 30-day closing range (Donchian position <= -0.8)."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    cases = []  # (coin, day, return, |forecast|)
    drift = {}
    for coin, wins in bars.items():
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            fc = df["forecast"].astype(float).fillna(0.0).values
            days = _to_utc(df["timestamp"]).dt.floor("D").astype(str).values
            n = len(df)
            for i in range(0, n - H, H):
                if np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0:
                    grid_rets.append(close[i + H] / close[i] - 1.0)
            trough = 0.0
            bet = np.zeros(n, dtype=bool)
            for i in range(n):
                s = max(-fc[i], 0.0)
                if s <= 0:
                    trough = 0.0
                    continue
                if s - trough >= BAND - 1e-12:
                    bet[i] = True
                    trough = s
                else:
                    trough = min(trough, s)
            for c0 in range(0, n, H):
                idx = [i for i in range(c0, min(c0 + H, n)) if bet[i]]
                if not idx:
                    continue
                i = idx[0]
                if i + H >= n:
                    continue
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0):
                    continue
                cases.append((coin, days[i], close[i + H] / close[i] - 1.0, abs(fc[i])))
        drift[coin] = float(np.mean(grid_rets)) if grid_rets else np.nan

    rows = [(c, d, -(r - drift[c]), a) for (c, d, r, a) in cases if np.isfinite(drift.get(c, np.nan))]
    n_cases = len(rows)
    n_days = len(set(r[1] for r in rows))
    counts = {"distinct days carrying cases": int(n_days), "cases": int(n_cases)}

    if n_cases == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": float(agreement), "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr_words},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "No cases: fewer than 30 distinct days carrying cases.",
            "reading": reading,
        }

    u = np.array([r[2] for r in rows])
    a = np.array([r[3] for r in rows])
    dkeys = [r[1] for r in rows]
    mean_u = float(np.mean(u))
    dev = pd.Series(u - mean_u).groupby(pd.Series(dkeys)).sum().values
    G = len(dev)
    t = None
    if G > 1:
        var = np.sum(dev ** 2) / (n_cases ** 2) * G / (G - 1)
        se = np.sqrt(var)
        t = float(mean_u / se) if se > 0 else None

    med = float(np.median(a))
    hi_m = u[a > med]
    lo_m = u[a <= med]
    diff = float(np.mean(hi_m) - np.mean(lo_m)) if len(hi_m) and len(lo_m) else None
    sup_pass = (diff > 0) if diff is not None else None

    main = {"name": main_name, "value": mean_u,
            "statistic": {"name": "t of the mean, cases clustered by day", "value": t} if t is not None else None,
            "threshold": thr_words}
    sup = {"name": "mean unusual move, flatter half (|forecast| above median) minus other half",
           "value": diff, "passed": sup_pass}

    if n_days < 30:
        status = "not observable"
        decided = f"Only {n_days} distinct days carry cases, below the plan's 30."
    elif t is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_u > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "Mean unusual move positive with t >= 2 and the flatter half falls more (difference > 0)."
    elif mean_u > 0 and t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the flatter half does not fall more (difference not above 0)."
    elif mean_u < 0 and t <= -2:
        status = "rejected"
        decided = "Mean unusual move negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
