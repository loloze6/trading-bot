import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "low_freshness"
    H = 5
    MIN_CASES = 60
    MIN_DAYS = 30
    THRESH_T = 2.0

    # ---------- helpers ----------
    def _component_values(df, comp, key):
        col = "debug_info.components.%s.%s" % (comp, key)
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce")
        out = pd.Series(np.nan, index=df.index, dtype=float)
        if "debug_info.components" not in df.columns:
            return out
        vals = []
        for v in df["debug_info.components"].values:
            x = np.nan
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(comp)
                if isinstance(c, str):
                    try:
                        c = json.loads(c)
                    except Exception:
                        c = None
                if isinstance(c, dict):
                    try:
                        x = float(c.get(key)) if c.get(key) is not None else np.nan
                    except Exception:
                        x = np.nan
            vals.append(x)
        return pd.Series(vals, index=df.index, dtype=float)

    def _raw_from_prices(df):
        # 30 minus bars since the lowest low of the last 30 bars (inside the window only)
        low = pd.to_numeric(df["low"], errors="coerce").values
        n = len(low)
        out = np.full(n, np.nan)
        for i in range(n):
            s = max(0, i - 29)
            seg = low[s:i + 1]
            if np.all(np.isnan(seg)):
                continue
            # most recent occurrence of the minimum
            m = np.nanmin(seg)
            idx = np.where(seg == m)[0][-1] + s
            out[i] = 30 - (i - idx)
        return pd.Series(out, index=df.index)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _component_values(df, COMP, "last_history_value")
            if raw.isna().any():
                raw = raw.fillna(_raw_from_prices(df))
            active = fc.notna() & (fc != 0)
            in_sit = raw.notna() & (raw >= 1) & (raw <= 30)
            ok = active & in_sit & (fc > 0)
            n_active += int(active.sum())
            n_agree += int(ok.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.9)
    reading = ("Situation = a recorded (or price-recomputed) 30-day-low freshness value between 1 and 30 with a long forecast; "
               "the slope t pools one day's cases by clustering the OLS standard error on the UTC day (per-day sums of score terms, G/(G-1) correction); "
               "regime cases are bars with regime_trend 'falling' and regime_agitation 'agitated'; thirds are split by forecast rank with ties broken by record order; "
               "the plan's minimum counts, when not reached, give 'not observable'.")
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": "slope t of excess 5-bar return on forecast", "value": None,
                             "statistic": None, "threshold": "t >= 2 confirm, t <= -2 reject"},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Only %.1f%% of active bars are long bars of the plan's situation (a 30-day low of age 0-29 days, long side); "
                           "the config's forecast does not follow the Fidelity." % (100 * agreement)),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_grid_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            rt = df["regime_trend"].astype(str).str.lower().values
            ra = df["regime_agitation"].astype(str).str.lower().values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_grid_rets.append(r)
                if rt[i] == "falling" and ra[i] == "agitated" and np.isfinite(fc[i]) and fc[i] > 0:
                    day = ts.iloc[i].floor("D") if pd.notna(ts.iloc[i]) else None
                    if day is None:
                        continue
                    coin_rows.append((coin, w, i, day, float(fc[i]), r))
        if coin_rows and coin_grid_rets:
            mu = float(np.mean(coin_grid_rets))
            for (c, w, i, day, f, r) in coin_rows:
                rows.append({"coin": c, "window": w, "pos": i, "day": day, "f": f, "ex": r - mu})

    n_cases = len(rows)
    cases = pd.DataFrame(rows, columns=["coin", "window", "pos", "day", "f", "ex"])
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"grid cases": n_cases, "distinct days": n_days}

    slope = None
    t = None
    diff = None
    if n_cases >= 3:
        x = cases["f"].values.astype(float)
        y = cases["ex"].values.astype(float)
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        if sxx > 0:
            b = float(np.sum(xc * (y - y.mean())) / sxx)
            a = y.mean() - b * x.mean()
            e = y - a - b * x
            score = pd.Series(xc * e).groupby(cases["day"].values).sum().values
            G = len(score)
            if G > 1:
                var = (G / (G - 1.0)) * float(np.sum(score ** 2)) / sxx ** 2
                if var > 0:
                    t = b / np.sqrt(var)
            slope = b
        # top third minus bottom third
        order = cases.reset_index(drop=True)
        rk = order["f"].rank(method="first")
        k = n_cases // 3
        if k >= 1:
            srt = np.argsort(rk.values, kind="mergesort")
            bottom = order["ex"].values[srt[:k]]
            top = order["ex"].values[srt[-k:]]
            diff = float(np.mean(top) - np.mean(bottom))

    main = {"name": "slope t of excess 5-bar return on forecast (day-pooled)",
            "value": None if slope is None else float(slope),
            "statistic": None if t is None else {"name": "day-clustered OLS slope t", "value": float(t)},
            "threshold": "t >= 2 (with top-minus-bottom third > 0) confirms; t <= -2 rejects"}
    sup_pass = None if diff is None else bool(diff > 0)
    sup = {"name": "top-third minus bottom-third mean excess 5-bar return",
           "value": diff, "passed": sup_pass}
    sc = {"agreement": None if agreement is None else float(agreement), "passed": True}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = ("Minimum counts not reached: %d grid cases (need 60) on %d distinct days (need 30)."
                   % (n_cases, n_days))
    elif t is None or not np.isfinite(t):
        status = "inconclusive"
        decided = "The slope t could not be computed (no variation in the forecast), so neither confirm nor reject applies."
    elif t >= THRESH_T and sup_pass:
        status = "confirmed"
        decided = "The slope t is 2 or more and the top-minus-bottom-third difference is above 0."
    elif t >= THRESH_T:
        status = "inconclusive"
        decided = "The slope t is 2 or more but the top-minus-bottom-third difference is at or below 0."
    elif t <= -THRESH_T:
        status = "rejected"
        decided = "The slope t is -2 or less: rises grow as the low ages."
    else:
        status = "inconclusive"
        decided = "The slope t is between -2 and 2."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
