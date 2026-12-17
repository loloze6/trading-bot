import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    BAND = 2.0
    MIN_CASES = 30
    RAW = "debug_info.components.broken_low.last_history_value"

    def to_day(ts):
        if pd.api.types.is_numeric_dtype(ts):
            mx = float(np.nanmax(ts.values)) if len(ts) else 0.0
            unit = "ms" if mx > 1e11 else "s"
            d = pd.to_datetime(ts, unit=unit, utc=True)
        else:
            d = pd.to_datetime(ts, utc=True)
        return d.dt.floor("D")

    def recompute_situation(low, close, period=90, side=2):
        # True where close is below at least one confirmed swing low of the prior `period` bars (bar t excluded)
        n = len(close)
        out = np.zeros(n, dtype=bool)
        is_swing = np.zeros(n, dtype=bool)
        for j in range(side, n - side):
            seg = low[j - side:j + side + 1]
            if np.all(np.isfinite(seg)) and low[j] == np.min(seg):
                is_swing[j] = True
        for t in range(n):
            lo = max(0, t - period)
            js = [j for j in range(lo, t) if is_swing[j] and j + side <= t - 1]
            if js and np.isfinite(close[t]):
                out[t] = bool(np.any(low[js] > close[t]))
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(df["close"], errors="coerce").values
            low = pd.to_numeric(df["low"], errors="coerce").values
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").values
            else:
                raw = np.full(len(df), np.nan)
            active = fc != 0
            if not active.any():
                continue
            sit = np.where(np.isfinite(raw), raw > 0, False)
            missing = ~np.isfinite(raw) & active
            if missing.any():
                rec = recompute_situation(low, close)
                sit = np.where(missing, rec, sit)
            n_active += int(active.sum())
            n_agree += int((active & sit & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "mean short-direction 10-bar excess return per case (vs coin's mean 10-bar return)"
    thr = "confirm t >= 2 (and slope > 0), reject t <= -2, over at least 30 independent cases"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": (f"Only {agreement:.1%} of the bars with a non-zero forecast are short bars with the close "
                           f"below a prior-90-bar swing low (raw broken_low > 0), under the 90% required."),
            "reading": "Situation taken as raw broken_low > 0 (close under a prior 90-bar swing low) with a negative forecast; regime not part of this check.",
        }

    # ---------- 2. coin mean 10-bar return (grid, all windows) ----------
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    rets.append(c[p + H] / c[p] - 1.0)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------- 3. cases ----------
    cases = []  # (day, short excess, |forecast|)
    for coin, wins in bars.items():
        mu = coin_mean.get(coin, np.nan)
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            calm = (df["regime_agitation"].astype(str).values == "calm")
            fc_eff = np.where(calm, fc, 0.0)
            close = pd.to_numeric(df["close"], errors="coerce").values
            days = to_day(df["timestamp"]).values
            n = len(df)
            bet = np.zeros(n, dtype=bool)
            ref = 0.0
            for t in range(n):
                s = max(-fc_eff[t], 0.0)
                if s <= 0:
                    ref = 0.0
                    continue
                if s - ref >= BAND:
                    bet[t] = True
                    ref = s
                else:
                    ref = min(ref, s)
            for cell in range(0, n, H):
                idx = np.where(bet[cell:cell + H])[0]
                if len(idx) == 0:
                    continue
                t = cell + int(idx[0])
                if t + H >= n or not np.isfinite(mu):
                    continue
                if not (np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] > 0):
                    continue
                r = close[t + H] / close[t] - 1.0
                cases.append((days[t], -(r - mu), abs(fc[t])))

    n_cases = len(cases)
    n_days = len(set(c[0] for c in cases))
    counts = {"cases": int(n_cases), "independent cases (distinct days)": int(n_days)}
    reading = ("Bets are rises of the short forecast of >= 2 points (from its lowest level since the last bet, 0 after flat) "
               "counted only on bars whose regime_agitation is calm, first bet per 10-bar grid cell of each window, cases "
               "without 10 bars left in the window dropped; 'independent cases' is the number of distinct days the cases "
               "fall on, and the t uses day-clustered errors.")

    if n_cases == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": passed},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": {"name": "OLS slope of short excess on |forecast|", "value": None, "passed": None},
            "counts": counts,
            "decided_by": "No case: the minimum of 30 independent cases is not reached.",
            "reading": reading,
        }

    x = np.array([c[1] for c in cases], dtype=float)
    f = np.array([c[2] for c in cases], dtype=float)
    d = pd.Series([c[0] for c in cases])
    mean = float(np.mean(x))
    dev = pd.Series(x - mean).groupby(d.values).sum().values
    D = len(dev)
    t_stat = None
    if D > 1:
        var = (D / (D - 1)) * np.sum(dev ** 2) / (n_cases ** 2)
        se = np.sqrt(var)
        if se > 0:
            t_stat = float(mean / se)

    slope = None
    if n_cases >= 2 and np.ptp(f) > 0:
        slope = float(np.polyfit(f, x, 1)[0])
    slope_ok = (slope is not None and slope > 0)

    if n_days < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_days} independent cases (days), under the plan's minimum of 30."
    elif t_stat is not None and t_stat >= 2 and slope_ok:
        status = "confirmed"
        decided = "Mean short-direction excess return has t >= 2 over at least 30 independent cases and the slope is above 0."
    elif t_stat is not None and t_stat <= -2:
        status = "rejected"
        decided = "Mean short-direction excess return has t <= -2 over at least 30 independent cases: broken calm lows snap back."
    elif t_stat is not None and t_stat >= 2:
        status = "inconclusive"
        decided = "A confirming t with a slope at or below 0 is neither a confirm nor a reject."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, neither a confirm nor a reject."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": {"name": main_name, "value": mean,
                         "statistic": ({"name": "t of the mean, cases summed per day", "value": t_stat}
                                       if t_stat is not None else None),
                         "threshold": thr},
        "supporting_check": {"name": "OLS slope of short excess on |forecast|", "value": slope,
                             "passed": bool(slope_ok)},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
