import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    BAND = 2.0
    PERIOD = 60
    RAW = "debug_info.components.clearance.last_history_value"
    POST = "debug_info.components.clearance.post_pipeline_value"

    def to_day(ts):
        s = pd.Series(ts)
        if pd.api.types.is_numeric_dtype(s):
            mx = float(np.nanmax(s.values)) if len(s) else 0.0
            unit = "ms" if mx > 1e11 else "s"
            d = pd.to_datetime(s, unit=unit, utc=True)
        else:
            d = pd.to_datetime(s, utc=True)
        return d.dt.strftime("%Y-%m-%d").values

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            raw = (pd.to_numeric(df[RAW], errors="coerce").values
                   if RAW in df.columns else np.full(len(df), np.nan))
            n = len(df)
            for i in range(n):
                if fc[i] == 0:
                    continue
                n_active += 1
                # breakout from prices where the 60 prior closes are in the window
                if i >= PERIOD:
                    price_bo = close[i] > np.max(close[i - PERIOD:i])
                else:
                    price_bo = None
                raw_bo = (not np.isnan(raw[i])) and raw[i] > 0
                if price_bo is None:
                    situ = raw_bo
                else:
                    situ = bool(price_bo) and raw_bo
                if situ and fc[i] > 0:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.90)

    main_name = "mean 10-bar excess return of cases over the coin's rising-calm grid mean"
    threshold = "confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2"
    reading = ("Bets follow the holding-period rule (a rise of the positive forecast of at least 2 points from its "
               "lowest level since the last bet, from 0 after a flat), the first bet in each 10-bar grid cell of a window "
               "is the case, the benchmark is each case's own coin's mean 10-bar return over its grid bars whose "
               "regime_trend is rising and regime_agitation calm across all its windows, the t clusters cases by UTC day, "
               "and the plan's minimums of 30 cases and 30 distinct days are applied as minimum counts (not observable).")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of the bars with a nonzero forecast are long bars on which the close beats "
                           "the prior 60 closes with a nonzero breakout component, as the Fidelity's situation requires."),
            "reading": reading,
        }

    # ---------- 2. benchmark: per coin mean 10-bar return on rising-calm grid bars ----------
    bench = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            tr = df["regime_trend"].astype(str).values
            ag = df["regime_agitation"].astype(str).values
            for i in range(0, len(df), H):
                if i + H >= len(df):
                    break
                if tr[i] == "rising" and ag[i] == "calm":
                    r = close[i + H] / close[i] - 1.0
                    if np.isfinite(r):
                        rets.append(r)
        bench[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------- 3. cases ----------
    cases = []  # (excess, forecast post value, day)
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            post = (pd.to_numeric(df[POST], errors="coerce").values
                    if POST in df.columns else np.full(len(df), np.nan))
            days = to_day(df["timestamp"])
            n = len(df)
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
            for start in range(0, n, H):
                idx = np.where(bet[start:start + H])[0]
                if len(idx) == 0:
                    continue
                t = start + int(idx[0])
                if t + H >= n:
                    continue
                r = close[t + H] / close[t] - 1.0
                b = bench.get(coin, np.nan)
                if not (np.isfinite(r) and np.isfinite(b)):
                    continue
                cases.append((r - b, post[t], days[t]))

    n_cases = len(cases)
    day_list = [c[2] for c in cases]
    n_days = len(set(day_list))
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    mean_ex = None
    t_stat = None
    if n_cases > 0:
        x = np.array([c[0] for c in cases], dtype=float)
        mean_ex = float(np.mean(x))
        dev = pd.Series(x - mean_ex).groupby(pd.Series(day_list)).sum().values
        D = len(dev)
        if D > 1:
            var_mean = (D / (D - 1.0)) * np.sum(dev ** 2) / (n_cases ** 2)
            if var_mean > 0:
                t_stat = float(mean_ex / np.sqrt(var_mean))

    slope = None
    if n_cases > 0:
        xs = np.array([c[1] for c in cases], dtype=float)
        ys = np.array([c[0] for c in cases], dtype=float)
        ok = np.isfinite(xs) & np.isfinite(ys)
        xs, ys = xs[ok], ys[ok]
        if len(xs) >= 2 and np.var(xs) > 0:
            slope = float(np.sum((xs - xs.mean()) * (ys - ys.mean())) / np.sum((xs - xs.mean()) ** 2))
    slope_pass = (slope is not None) and (slope > 0)

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided = (f"The plan's minimum of 30 cases on at least 30 distinct days is not reached "
                   f"({n_cases} cases on {n_days} days).")
    elif t_stat is None:
        status = "inconclusive"
        decided = "The t of the mean excess return could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_ex > 0 and t_stat >= 2 and slope_pass:
        status = "confirmed"
        decided = "The mean excess return is above 0 with t >= 2 and the forecast slope is positive (confirm rule)."
    elif mean_ex < 0 and t_stat <= -2:
        status = "rejected"
        decided = "The mean excess return is below 0 with t <= -2 (reject rule)."
    elif t_stat >= 2 and not slope_pass:
        status = "inconclusive"
        decided = "t >= 2 but the forecast slope is at or below 0, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "|t| < 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_ex,
            "statistic": ({"name": "t of the mean, cases summed per day", "value": t_stat}
                          if t_stat is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {"name": "OLS slope of excess return on post_pipeline_value", "value": slope,
                             "passed": (bool(slope_pass) if slope is not None else None)},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
