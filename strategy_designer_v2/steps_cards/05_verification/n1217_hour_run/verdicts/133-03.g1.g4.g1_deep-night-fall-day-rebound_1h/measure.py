import numpy as np
import pandas as pd


def measure(bars):
    H = 24
    MIN_DAYS = 200
    RAW = "debug_info.components.night_fall.last_history_value"

    def to_utc(ts):
        s = pd.Series(ts)
        if pd.api.types.is_numeric_dtype(s):
            v = s.astype(float)
            mx = np.nanmax(np.abs(v.values)) if len(v) else 0
            unit = "ns" if mx > 1e17 else ("us" if mx > 1e14 else ("ms" if mx > 1e11 else "s"))
            return pd.to_datetime(v, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    def cluster_t(y, X, groups, idx):
        # OLS with cluster-robust (by day) variance, CR1 small-sample factor
        y = np.asarray(y, float)
        X = np.asarray(X, float)
        n, k = X.shape
        g = pd.Series(groups).astype(str).values
        ug = np.unique(g)
        G = len(ug)
        if n <= k or G < 2:
            return np.nan, np.nan
        XtX = X.T @ X
        try:
            bread = np.linalg.inv(XtX)
        except np.linalg.LinAlgError:
            return np.nan, np.nan
        beta = bread @ (X.T @ y)
        e = y - X @ beta
        meat = np.zeros((k, k))
        df = pd.DataFrame(X * e[:, None])
        sums = df.groupby(g).sum().values
        for s in sums:
            meat += np.outer(s, s)
        c = (G / (G - 1.0)) * ((n - 1.0) / (n - k))
        V = c * bread @ meat @ bread
        se = np.sqrt(V[idx, idx]) if V[idx, idx] > 0 else np.nan
        b = beta[idx]
        t = b / se if (se is not None and np.isfinite(se) and se > 0) else np.nan
        return float(b), float(t)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    cases = []        # (coin, day, forecast, ret)
    drift_rets = {}   # coin -> list of non-overlapping 24-bar returns

    for coin, wins in bars.items():
        drift_rets.setdefault(coin, [])
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            ts = to_utc(d["timestamp"]).reset_index(drop=True)
            close_time = ts + pd.Timedelta(hours=1)  # bar closes one hour after its start
            close_hour = close_time.dt.hour.values
            close = d["close"].astype(float).values
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            n = len(d)

            # raw component value; recompute the 4-bar return sign from prices where missing
            raw = pd.to_numeric(d[RAW], errors="coerce").values if RAW in d.columns else np.full(n, np.nan)
            ret4 = np.full(n, np.nan)
            if n > 4:
                ret4[4:] = close[4:] / close[:-4] - 1.0
            fall = np.where(np.isfinite(raw), raw < 0, np.where(np.isfinite(ret4), ret4 < 0, False))

            sit_hour = np.isin(close_hour, [1, 2])
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & sit_hour & fall & (fc > 0)).sum())

            # forward 24-bar return inside the window
            fwd = np.full(n, np.nan)
            if n > H:
                fwd[:-H] = close[H:] / close[:-H] - 1.0

            # drift grid: positions 0, 24, 48, ... from the window's first row
            for p in range(0, n - H, H):
                r = fwd[p]
                if np.isfinite(r):
                    drift_rets[coin].append(r)

            # candidate cases: situation bars with positive forecast
            day = close_time.dt.strftime("%Y-%m-%d").values
            cand = np.where(sit_hour & (fc > 0))[0]
            best = {}
            for i in cand:  # in time order: ties keep the earlier bar
                dy = day[i]
                if dy not in best or fc[i] > fc[best[dy]]:
                    best[dy] = i
            for dy, i in best.items():
                if np.isfinite(fwd[i]):
                    cases.append((coin, dy, float(fc[i]), float(fwd[i])))

    agreement = (n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)

    main_name = "slope of excess 24-bar return on forecast (one case per coin-day)"
    thr = "confirm: slope t >= 2 (clustered by day) and mean excess > 0; reject: slope t <= -2 or mean excess t (by day) <= -2"
    reading = ("Bar close = timestamp + 1h and the day is the UTC date of that close; the fall is the sign of the raw "
               "component (4-bar return from closes where unrecorded); per coin-day the situation bar with the larger "
               "positive forecast is kept (earlier bar on ties) and dropped if its 24-bar return leaves the window; "
               "drift is the coin's mean 24-bar return on the non-overlapping grid of all its windows; OLS with intercept "
               "and CR1 cluster-robust t by day for both the slope and the mean.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars closing at 01:00 or "
                           "02:00 UTC after a 4-bar fall, as the Fidelity's situation requires."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    drift = {c: (float(np.mean(v)) if len(v) else np.nan) for c, v in drift_rets.items()}
    cd = pd.DataFrame(cases, columns=["coin", "day", "f", "ret"])
    if len(cd):
        cd["drift"] = cd["coin"].map(drift)
        cd["excess"] = cd["ret"] - cd["drift"]
        cd = cd.dropna(subset=["f", "excess"])
    n_cases = int(len(cd))
    n_days = int(cd["day"].nunique()) if n_cases else 0

    slope, t_slope, mean_ex, t_mean = None, None, None, None
    if n_cases >= 3:
        X = np.column_stack([np.ones(n_cases), cd["f"].values])
        s, ts_ = cluster_t(cd["excess"].values, X, cd["day"].values, 1)
        slope = s if np.isfinite(s) else None
        t_slope = ts_ if np.isfinite(ts_) else None
    if n_cases >= 2:
        m, tm = cluster_t(cd["excess"].values, np.ones((n_cases, 1)), cd["day"].values, 0)
        mean_ex = m if np.isfinite(m) else None
        t_mean = tm if np.isfinite(tm) else None
    elif n_cases == 1:
        mean_ex = float(cd["excess"].iloc[0])

    sup_pass = None if mean_ex is None else bool(mean_ex > 0)
    counts = {"distinct days with cases": n_days, "cases (coin-days)": n_cases}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} distinct days with cases, fewer than the 200 the plan requires."
    elif t_slope is not None and t_slope >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the mean excess return is positive."
    elif (t_slope is not None and t_slope <= -2) or (t_mean is not None and t_mean <= -2):
        status = "rejected"
        decided = "The slope's t is -2 or less, or the mean excess return's t by day is -2 or less."
    else:
        status = "inconclusive"
        if t_slope is not None and t_slope >= 2:
            decided = "The slope's t is 2 or more but the mean excess return is not positive, so neither rule is met."
        else:
            decided = "Neither the confirm nor the reject rule is met (slope t between -2 and 2, mean t above -2)."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if t_slope is None else {"name": "OLS slope t, clustered by day", "value": float(t_slope)},
            "threshold": thr,
        },
        "supporting_check": {
            "name": "mean excess 24-bar return over all cases > 0"
                    + ("" if t_mean is None else f" (t by day = {t_mean:.3f})"),
            "value": mean_ex,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
