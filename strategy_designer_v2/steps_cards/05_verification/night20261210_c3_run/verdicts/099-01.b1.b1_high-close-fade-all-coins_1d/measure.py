import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "close_loc"
    H = 2
    MIN_CASES = 100

    def _to_dt(s):
        if pd.api.types.is_numeric_dtype(s):
            v = pd.to_numeric(s, errors="coerce")
            mx = np.nanmax(v.values) if len(v) else 0
            unit = "ms" if mx > 1e11 else "s"
            return pd.to_datetime(v, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True, errors="coerce")

    def _comp_field(df, field):
        flat = "debug_info.components.%s.%s" % (COMP, field)
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").reset_index(drop=True)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].values):
                d = v
                if isinstance(d, str):
                    try:
                        d = json.loads(d)
                    except Exception:
                        d = None
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, dict):
                        x = c.get(field)
                        try:
                            out[i] = float(x) if x is not None else np.nan
                        except Exception:
                            out[i] = np.nan
        return pd.Series(out)

    def _raw_from_prices(df):
        h = df["high"].astype(float).values
        l = df["low"].astype(float).values
        c = df["close"].astype(float).values
        rng = h - l
        with np.errstate(invalid="ignore", divide="ignore"):
            r = np.where(rng > 0, (c - l) / rng, np.nan)
        return pd.Series(r)

    def _post_from_raw(raw):
        vals = raw.values.astype(float)
        out = np.full(len(vals), np.nan)
        for t in range(len(vals)):
            if np.isnan(vals[t]):
                continue
            past = vals[max(0, t - 60):t]
            past = past[~np.isnan(past)]
            if len(past) < 20:
                s = 0.0
            else:
                m = np.mean(np.abs(past))
                s = 0.0 if m == 0 else float(np.clip(vals[t] * 10.0 / m, -20, 20))
            s = -s
            out[t] = min(s, 0.0)
        return pd.Series(out)

    # ---------- per-coin preparation ----------
    prepared = {}
    for coin, wins in bars.items():
        prepared[coin] = {}
        for w, df in wins.items():
            d = df.reset_index(drop=True).copy()
            raw_rec = _comp_field(d, "last_history_value")
            post_rec = _comp_field(d, "post_pipeline_value")
            raw_px = _raw_from_prices(d)
            raw = raw_rec.where(raw_rec.notna(), raw_px)
            post_re = _post_from_raw(raw_px)
            post = post_rec.where(post_rec.notna(), post_re)
            d["_raw"] = raw.values
            d["_post"] = post.values
            d["_ts"] = _to_dt(d["timestamp"]).values
            prepared[coin][w] = d

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in prepared.items():
        for w, d in wins.items():
            f = pd.to_numeric(d["forecast"], errors="coerce")
            active = f.notna() & (f != 0)
            situ = pd.Series(d["_raw"]).notna()  # close location defined, any day
            agree = active & situ & (f < 0)       # short side expected (a fall)
            n_active += int(active.sum())
            n_agree += int(agree.sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "OLS slope of excess 2-bar return on close_loc post_pipeline_value"
    thr = "slope > 0 with t >= 2 confirms (with top-minus-bottom < 0); t <= -2 rejects; else inconclusive"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"independent 2-bar cases in the regime": None, "active bars": n_active},
            "decided_by": ("Fewer than 90% of the active bars are short bars with a defined close location "
                           "(any day, short side expected by the plan's Fidelity); "
                           "no active bars" if n_active == 0 else
                           "Fewer than 90% of the active bars are short bars with a defined close location, "
                           "the plan's situation (any day) on its short side."),
            "reading": "Situation taken as every bar with a defined close location; side short.",
        }

    # ---------- cases ----------
    rows = []
    for coin, wins in prepared.items():
        all_rets = []
        coin_cases = []
        for w, d in wins.items():
            c = d["close"].astype(float).values
            n = len(d)
            for t in range(0, n, H):
                if t + H >= n:
                    break
                r = c[t + H] / c[t] - 1.0
                if not np.isfinite(r):
                    continue
                all_rets.append(r)
                if (str(d["regime_trend"].iloc[t]) == "rising"
                        and str(d["regime_agitation"].iloc[t]) == "calm"):
                    coin_cases.append((r, d["_post"].iloc[t], d["_raw"].iloc[t], d["_ts"].iloc[t]))
        if not all_rets:
            continue
        mu = float(np.mean(all_rets))
        for r, fpp, raw, ts in coin_cases:
            rows.append({"coin": coin, "ex": r - mu, "f": fpp, "raw": raw,
                         "day": pd.Timestamp(ts).floor("D") if pd.notna(ts) else pd.NaT})

    cases = pd.DataFrame(rows, columns=["coin", "ex", "f", "raw", "day"])
    reg = cases.dropna(subset=["ex", "f", "day"])
    n_cases = int(len(reg))
    n_days = int(reg["day"].nunique()) if n_cases else 0

    slope = None
    tstat = None
    if n_cases >= 3 and reg["f"].var() > 0:
        X = np.column_stack([np.ones(n_cases), reg["f"].values.astype(float)])
        y = reg["ex"].values.astype(float)
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        u = y - X @ beta
        groups = reg["day"].values
        meat = np.zeros((2, 2))
        G = 0
        for g in pd.unique(groups):
            m = groups == g
            s = X[m].T @ u[m]
            meat += np.outer(s, s)
            G += 1
        k = 2
        corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - k)) if G > 1 else np.nan
        V = corr * XtX_inv @ meat @ XtX_inv
        se = float(np.sqrt(V[1, 1])) if np.isfinite(V[1, 1]) and V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        tstat = float(slope / se) if np.isfinite(se) and se > 0 else None

    # supporting check: thirds by raw close location
    sc = cases.dropna(subset=["ex", "raw"])
    diff = None
    if len(sc) >= 3:
        rk = sc["raw"].rank(method="first")
        terc = pd.qcut(rk, 3, labels=[0, 1, 2])
        top = sc["ex"][terc == 2].mean()
        bot = sc["ex"][terc == 0].mean()
        diff = float(top - bot)
    sup_pass = (diff < 0) if diff is not None else None

    counts = {"independent 2-bar cases in the regime": n_cases, "days of the cases": n_days}
    reading = ("Cases are rising-calm bars on each window's 0,2,4,... grid with a 2-bar return inside the window; "
               "the forecast is the recorded close_loc post_pipeline_value, recomputed from prices only where not recorded; "
               "the mean is the coin's mean 2-bar return on the same grid over all its windows; day-clustered SEs use the "
               "CR1 small-sample factor; thirds are equal-count rank terciles of the raw close location; the plan's "
               "minimum of 100 cases is applied as 'not observable' per the workflow.")

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = "Fewer than 100 independent 2-bar cases in the regime (%d)." % n_cases
    elif tstat is None or slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed."
    elif slope > 0 and tstat >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope is positive with t >= 2 and the top-minus-bottom difference is below 0."
        else:
            status = "inconclusive"
            decided = "The slope t >= 2 but the top-minus-bottom difference is not below 0."
    elif slope < 0 and tstat <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The slope t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": ({"name": "slope t, SEs clustered by day", "value": tstat}
                                       if tstat is not None else None),
                         "threshold": thr},
        "supporting_check": {"name": "mean excess 2-bar return, top third minus bottom third of raw close location",
                             "value": diff, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
