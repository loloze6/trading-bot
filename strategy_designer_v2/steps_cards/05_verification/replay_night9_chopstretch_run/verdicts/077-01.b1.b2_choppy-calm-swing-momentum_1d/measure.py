import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 7
    COMP = "swing_move"
    THRESH_T = 2.0
    MIN_CASES, MIN_LONG, MIN_SHORT = 100, 30, 30

    def to_time(s):
        if pd.api.types.is_numeric_dtype(s):
            v = pd.Series(s).astype(float)
            mx = np.nanmax(np.abs(v.values)) if len(v) else 0
            unit = "ns" if mx > 1e17 else ("us" if mx > 1e14 else ("ms" if mx > 1e11 else "s"))
            return pd.to_datetime(v, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    def parse_comp(x):
        if isinstance(x, str):
            try:
                x = json.loads(x)
            except Exception:
                return np.nan
        if isinstance(x, dict):
            c = x.get(COMP)
            if isinstance(c, str):
                try:
                    c = json.loads(c)
                except Exception:
                    return np.nan
            if isinstance(c, dict):
                v = c.get("last_history_value")
                try:
                    return float(v) if v is not None else np.nan
                except Exception:
                    return np.nan
        return np.nan

    def raw_values(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            raw = pd.to_numeric(df[flat], errors="coerce")
        elif "debug_info.components" in df.columns:
            raw = df["debug_info.components"].apply(parse_comp).astype(float)
        else:
            raw = pd.Series(np.nan, index=df.index)
        # recompute from prices where the component is not recorded (inside the window only)
        close = df["close"].astype(float)
        r = close.pct_change()
        vol = r.rolling(30).std()
        ret14 = close / close.shift(14) - 1
        rec = ret14 / (vol * np.sqrt(14))
        rec = rec.replace([np.inf, -np.inf], np.nan)
        return raw.where(raw.notna(), rec)

    # ---------- 1. situation check ----------
    n_active, n_agree = 0, 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            raw = raw_values(df)
            active = fc != 0
            n_active += int(active.sum())
            agree = active & raw.notna() & (raw != 0) & (np.sign(raw) == np.sign(fc))
            n_agree += int(agree.sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "slope of 7-bar forward excess return (minus coin's normal 7-bar drift) on the forecast"
    thr_words = "t >= 2 confirms (with both sides carrying); t <= -2 rejects; else inconclusive"
    reading = ("Situation = a nonzero 14-day swing-scaled move (raw last_history_value, recomputed from closes where missing) "
               "with forecast sign equal to its sign; drift = coin's mean 7-bar return over all grid bars of all its windows; "
               "slope by OLS with intercept on all grid cases, t from standard errors clustered by UTC day (cases of one day "
               "combined, G/(G-1) correction); the plan's 'fewer cases is inconclusive' minimum is reported as 'not observable' "
               "per the workflow; no extra regime filter beyond nonzero forecast.")

    if n_active > 0 and not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr_words},
            "supporting_check": None,
            "counts": {"grid cases with nonzero forecast": None, "long cases": None, "short cases": None},
            "decided_by": ("Fewer than 90% of active bars have a forecast whose sign matches the sign of the 14-day "
                           "swing-scaled move (rise long, fall short) the Fidelity describes."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_grid = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            ts = to_time(df["timestamp"])
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                coin_grid.append((c1 / c0 - 1.0, fc[i], ts.iloc[i].normalize()))
        if not coin_grid:
            continue
        drift = float(np.mean([g[0] for g in coin_grid]))
        for ret, f, day in coin_grid:
            if f != 0 and np.isfinite(f):
                rows.append((ret - drift, float(f), day))

    n_cases = len(rows)
    n_long = sum(1 for r in rows if r[1] > 0)
    n_short = sum(1 for r in rows if r[1] < 0)
    counts = {"grid cases with nonzero forecast": n_cases, "long cases": n_long, "short cases": n_short}

    slope, t, n_days = None, None, 0
    long_mean = short_mean = None
    if n_cases >= 3:
        d = pd.DataFrame(rows, columns=["y", "x", "day"])
        xc = d["x"] - d["x"].mean()
        sxx = float((xc ** 2).sum())
        if sxx > 0:
            slope = float((xc * d["y"]).sum() / sxx)
            intercept = d["y"].mean() - slope * d["x"].mean()
            e = d["y"] - intercept - slope * d["x"]
            score = (xc * e).groupby(d["day"]).sum()
            G = len(score)
            n_days = G
            if G > 1:
                var = float((score ** 2).sum()) / sxx ** 2 * G / (G - 1)
                if var > 0:
                    t = slope / np.sqrt(var)
        if n_long > 0:
            long_mean = float(d.loc[d["x"] > 0, "y"].mean())
        if n_short > 0:
            short_mean = float(d.loc[d["x"] < 0, "y"].mean())
    counts["days with cases"] = n_days

    long_ok = long_mean is not None and long_mean > 0
    short_ok = short_mean is not None and short_mean < 0
    sup_pass = bool(long_ok and short_ok)
    sup = {"name": "mean excess return >0 on longs and <0 on shorts (value: long mean minus short mean)",
           "value": (long_mean - short_mean) if (long_mean is not None and short_mean is not None) else None,
           "passed": sup_pass if (long_mean is not None and short_mean is not None) else None}

    stat = {"name": "slope t (day-clustered)", "value": float(t)} if t is not None else None
    mm = {"name": main_name, "value": slope, "statistic": stat, "threshold": thr_words}
    sc = {"agreement": float(agreement) if agreement is not None else None, "passed": passed}

    if n_cases < MIN_CASES or n_long < MIN_LONG or n_short < MIN_SHORT:
        miss = []
        if n_cases < MIN_CASES:
            miss.append("%d grid cases < 100" % n_cases)
        if n_long < MIN_LONG:
            miss.append("%d long cases < 30" % n_long)
        if n_short < MIN_SHORT:
            miss.append("%d short cases < 30" % n_short)
        return {"status": "not observable", "situation_check": sc, "main_measure": mm,
                "supporting_check": sup, "counts": counts,
                "decided_by": "Minimum count not reached: " + "; ".join(miss) + ".",
                "reading": reading}

    if t is None:
        status, why = "inconclusive", "The slope's t could not be computed."
    elif t >= THRESH_T and sup_pass:
        status, why = "confirmed", "The slope's t is 2 or more and the excess return carries on both the long and the short side."
    elif t <= -THRESH_T:
        status, why = "rejected", "The slope's t is -2 or less: larger swing-scaled moves are followed by reversals."
    elif t >= THRESH_T:
        status, why = "inconclusive", "The slope's t is 2 or more but one side fails the supporting check."
    else:
        status, why = "inconclusive", "The slope's t is between -2 and 2."

    return {"status": status, "situation_check": sc, "main_measure": mm,
            "supporting_check": sup, "counts": counts, "decided_by": why, "reading": reading}
