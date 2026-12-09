import numpy as np
import pandas as pd


def measure(bars):
    H = 28
    FD_RAW = "debug_info.components.fall_depth.last_history_value"
    FD_POST = "debug_info.components.fall_depth.post_pipeline_value"
    FS_POST = "debug_info.components.fall_smoothness.post_pipeline_value"

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = d["close"].astype(float).values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            if FD_RAW in d.columns:
                raw = pd.to_numeric(d[FD_RAW], errors="coerce").values
            else:
                raw = np.full(len(d), np.nan)
            # fallback: 28-bar return from prices inside the window
            price_ret = np.full(len(d), np.nan)
            if len(d) > H:
                price_ret[H:] = close[H:] / close[:-H] - 1.0
            ret28 = np.where(np.isnan(raw), price_ret, raw)
            for i in range(len(d)):
                f = fc[i]
                if np.isnan(f) or f == 0:
                    continue
                n_active += 1
                r = ret28[i]
                if (not np.isnan(r)) and r < 0 and f < 0:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    main_name = "clustered-by-date OLS slope of next-28-bar excess return on forecast at grid bar"
    main_thr = "confirm: slope > 0 with t >= 2 and check passes; reject: slope < 0 with t <= -2"
    reading = ("All grid cases with a valid next-28-bar return enter the regressions (forecast 0 included), "
               "the coin's mean 28-bar return is the mean over all its grid cases in all windows, the regressions "
               "have an intercept, and t uses date-clustered standard errors (residual x regressor summed per date) "
               "with a G/(G-1) correction.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"grid cases with forecast below 0": None, "distinct dates": None},
            "decided_by": ("Fewer than 90% of bars with a nonzero forecast are short bars after a negative "
                           "28-day return (the plan's situation and side), so the config does not do what the Fidelity says."),
            "reading": "Situation = raw fall_depth (28-bar return) < 0, from the price return where not recorded; side = short.",
        }

    # ---------- 2. grid cases ----------
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = d["close"].astype(float).values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            fdp = pd.to_numeric(d[FD_POST], errors="coerce").values if FD_POST in d.columns else np.full(len(d), np.nan)
            fsp = pd.to_numeric(d[FS_POST], errors="coerce").values if FS_POST in d.columns else np.full(len(d), np.nan)
            for i in range(0, len(d), H):
                if i + H >= len(d):
                    break
                r = close[i + H] / close[i] - 1.0
                if not np.isfinite(r):
                    continue
                rows.append({
                    "coin": coin, "date": ts.iloc[i].normalize(), "ret": r,
                    "fc": fc[i], "fd": fdp[i], "fs": fsp[i],
                })
    g = pd.DataFrame(rows)
    if len(g) == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": passed},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"grid cases with forecast below 0": 0, "distinct dates": 0},
            "decided_by": "No grid case: the minimum of 100 cases with a forecast below 0 on 30 dates is not reached.",
            "reading": reading,
        }
    g["excess"] = g["ret"] - g.groupby("coin")["ret"].transform("mean")

    neg = g[g["fc"] < 0]
    n_neg = int(len(neg))
    n_dates = int(neg["date"].nunique())
    counts = {"grid cases with forecast below 0": n_neg, "distinct dates": n_dates}

    def clustered_ols(y, X, groups):
        n, k = X.shape
        XtX_inv = np.linalg.pinv(X.T @ X)
        beta = XtX_inv @ (X.T @ y)
        e = y - X @ beta
        u = X * e[:, None]
        ug = pd.DataFrame(u).groupby(np.asarray(groups)).sum().values
        G = ug.shape[0]
        meat = ug.T @ ug
        V = XtX_inv @ meat @ XtX_inv
        if G > 1:
            V = V * G / (G - 1)
        se = np.sqrt(np.maximum(np.diag(V), 0))
        with np.errstate(divide="ignore", invalid="ignore"):
            t = np.where(se > 0, beta / se, np.nan)
        return beta, t

    m = g.dropna(subset=["excess", "fc"])
    slope, t_main = np.nan, np.nan
    if len(m) >= 3 and m["fc"].nunique() > 1:
        X = np.column_stack([np.ones(len(m)), m["fc"].values.astype(float)])
        b, t = clustered_ols(m["excess"].values.astype(float), X, m["date"].values)
        slope, t_main = float(b[1]), float(t[1])

    s = g.dropna(subset=["excess", "fd", "fs"])
    coef_s, t_s = np.nan, np.nan
    if len(s) >= 4 and s["fd"].nunique() > 1 and s["fs"].nunique() > 1:
        X = np.column_stack([np.ones(len(s)), s["fd"].values.astype(float), s["fs"].values.astype(float)])
        b, t = clustered_ols(s["excess"].values.astype(float), X, s["date"].values)
        coef_s, t_s = float(b[2]), float(t[2])
    check_pass = bool(np.isfinite(coef_s) and np.isfinite(t_s) and coef_s > 0 and t_s >= 2)

    def num(x):
        return float(x) if x is not None and np.isfinite(x) else None

    main = {"name": main_name, "value": num(slope),
            "statistic": {"name": "date-clustered OLS t", "value": num(t_main)} if np.isfinite(t_main) else None,
            "threshold": main_thr}
    support = {"name": "smoothness coefficient t (excess on both post_pipeline values, clustered by date)",
               "value": num(t_s), "passed": check_pass}

    if n_neg < 100 or n_dates < 30:
        status = "not observable"
        decided = (f"Minimum not reached: {n_neg} grid cases with a forecast below 0 (need 100) "
                   f"on {n_dates} distinct dates (need 30).")
    elif np.isfinite(t_main) and slope > 0 and t_main >= 2:
        if check_pass:
            status = "confirmed"
            decided = "Main slope positive with t >= 2 and the smoothness coefficient positive with t >= 2: confirm rule."
        else:
            status = "inconclusive"
            decided = "Main t >= 2 but the supporting check (smoothness coefficient > 0 with t >= 2) fails: inconclusive."
    elif np.isfinite(t_main) and slope < 0 and t_main <= -2:
        status = "rejected"
        decided = "Main slope negative with t <= -2: reject rule."
    else:
        status = "inconclusive"
        decided = "Main t between -2 and 2 (or not computable): inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
