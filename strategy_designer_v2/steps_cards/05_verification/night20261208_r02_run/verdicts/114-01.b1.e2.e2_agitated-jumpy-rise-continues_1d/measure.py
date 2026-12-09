import numpy as np
import pandas as pd


def measure(bars):
    H = 14
    RISE_RAW = "debug_info.components.rise28.last_history_value"
    JUMP_RAW = "debug_info.components.jump_share.last_history_value"
    RISE_PP = "debug_info.components.rise28.post_pipeline_value"
    JUMP_PP = "debug_info.components.jump_share.post_pipeline_value"

    def col(df, name):
        if name in df.columns:
            return pd.to_numeric(df[name], errors="coerce")
        return pd.Series(np.nan, index=df.index)

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = col(df, "forecast")
            close = pd.to_numeric(df["close"], errors="coerce")
            rise_raw = col(df, RISE_RAW)
            # recompute the 28-day rise from prices (inside the window) where not recorded
            rise_px = close / close.shift(28) - 1.0
            rise = rise_raw.where(rise_raw.notna(), rise_px)
            active = fc.notna() & (fc != 0)
            situation = rise.notna() & (rise > 0)
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "OLS slope of 14-day excess return on forecast, agitated bars, 14-bar grid"
    main_thr = "confirm t >= 2 with supporting check passed; reject t <= -2; else inconclusive; < 100 independent cases inconclusive"
    supp_name = "jump_share coefficient t in joint regression on both post_pipeline_values (positive, t >= 1)"
    reading = ("The situation is a positive 28-day rise (rise28 raw > 0, recomputed from closes when not recorded) with a long "
               "forecast; the coin's mean 14-day return is taken over the non-overlapping 14-bar grid of all its windows; "
               "'cases of one day pooled' is read as standard errors clustered by UTC day, and the independent cases as the "
               "number of distinct days; regressions include an intercept and drop rows with missing values.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars on a positive 28-day rise"
                           if n_active > 0 else "The forecast is never non-zero, so no bar takes the plan's long position on a 28-day rise"),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = col(df, "forecast").values
            rpp = col(df, RISE_PP).values
            jpp = col(df, JUMP_PP).values
            agit = df["regime_agitation"].astype(str).values if "regime_agitation" in df.columns else np.array([""] * len(df))
            ts = pd.to_datetime(df["timestamp"], utc=True).dt.floor("D")
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                if agit[i] == "agitated":
                    coin_rows.append({"ret": r, "fc": fc[i], "rpp": rpp[i], "jpp": jpp[i],
                                      "day": str(ts.iloc[i])})
        if coin_rets:
            m = float(np.mean(coin_rets))
            for rr in coin_rows:
                rr["ex"] = rr["ret"] - m
                rows.append(rr)

    cases = pd.DataFrame(rows, columns=["ret", "fc", "rpp", "jpp", "day", "ex"])

    def ols_cluster(y, X, groups):
        n, k = X.shape
        if n <= k:
            return None, None
        XtX = X.T @ X
        try:
            bread = np.linalg.inv(XtX)
        except np.linalg.LinAlgError:
            return None, None
        beta = bread @ (X.T @ y)
        u = y - X @ beta
        meat = np.zeros((k, k))
        G = 0
        for g in pd.unique(groups):
            idx = groups == g
            s = X[idx].T @ u[idx]
            meat += np.outer(s, s)
            G += 1
        if G < 2:
            return beta, None
        c = (G / (G - 1.0)) * ((n - 1.0) / (n - k))
        V = c * bread @ meat @ bread
        se = np.sqrt(np.clip(np.diag(V), 0, None))
        t = np.where(se > 0, beta / np.where(se > 0, se, 1), np.nan)
        return beta, t

    m1 = cases.dropna(subset=["ex", "fc"])
    n_cases = int(len(m1))
    n_days = int(m1["day"].nunique()) if n_cases else 0
    slope, t_slope = None, None
    if n_cases > 2:
        X = np.column_stack([np.ones(n_cases), m1["fc"].values.astype(float)])
        b, t = ols_cluster(m1["ex"].values.astype(float), X, m1["day"].values)
        if b is not None:
            slope = float(b[1])
            t_slope = None if (t is None or not np.isfinite(t[1])) else float(t[1])

    m2 = cases.dropna(subset=["ex", "rpp", "jpp"])
    j_coef, j_t, supp_pass = None, None, None
    if len(m2) > 3:
        X2 = np.column_stack([np.ones(len(m2)), m2["rpp"].values.astype(float), m2["jpp"].values.astype(float)])
        b2, t2 = ols_cluster(m2["ex"].values.astype(float), X2, m2["day"].values)
        if b2 is not None:
            j_coef = float(b2[2])
            if t2 is not None and np.isfinite(t2[2]):
                j_t = float(t2[2])
    if j_coef is not None and j_t is not None:
        supp_pass = bool(j_coef > 0 and j_t >= 1.0)
    elif n_cases > 0:
        supp_pass = False

    counts = {"independent cases": n_days, "cases": n_cases, "cases in supporting check": int(len(m2))}

    if n_days < 100:
        status = "not observable"
        decided = f"Fewer than 100 independent cases ({n_days} days with cases), the plan's minimum, so the data could not show the idea."
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_slope <= -2:
        status = "rejected"
        decided = "The slope on the forecast has t <= -2 (the plan's reject rule)."
    elif t_slope >= 2 and supp_pass:
        status = "confirmed"
        decided = "The slope on the forecast has t >= 2 and the jump_share coefficient is positive with t >= 1 (the plan's confirm rule)."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "The slope t >= 2 but the jump_share coefficient is not positive at t >= 1 (the plan's inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "The slope t is between -2 and 2 (the plan's inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": ({"name": "OLS slope t, SE clustered by day", "value": t_slope}
                                       if t_slope is not None else None),
                         "threshold": main_thr},
        "supporting_check": {"name": supp_name, "value": j_t, "passed": supp_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
