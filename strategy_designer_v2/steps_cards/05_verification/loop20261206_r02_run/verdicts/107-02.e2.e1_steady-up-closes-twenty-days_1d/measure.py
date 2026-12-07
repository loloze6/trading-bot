import numpy as np
import pandas as pd


RAW_COL = "debug_info.components.up_share.last_history_value"
H = 20
PERIOD = 10


def _recompute_candidates(df):
    """Two literal readings of 'share of up closes over the last 10 bars' minus 0.5, inside one window."""
    close = pd.to_numeric(df["close"], errors="coerce")
    opn = pd.to_numeric(df["open"], errors="coerce")
    d = close.diff()
    up_a = (d > 0).astype(float)
    up_a[d.isna()] = np.nan
    cand_a = up_a.rolling(PERIOD, min_periods=PERIOD).mean() - 0.5
    up_b = (close > opn).astype(float)
    up_b[close.isna() | opn.isna()] = np.nan
    cand_b = up_b.rolling(PERIOD, min_periods=PERIOD).mean() - 0.5
    return cand_a, cand_b


def _cluster_slope_t(x, y, groups):
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    n = len(y)
    X = np.column_stack([np.ones(n), x])
    XtX = X.T @ X
    try:
        XtX_inv = np.linalg.inv(XtX)
    except np.linalg.LinAlgError:
        return None, None, None
    beta = XtX_inv @ (X.T @ y)
    u = y - X @ beta
    meat = np.zeros((2, 2))
    g_arr = np.asarray(groups)
    uniq = pd.unique(g_arr)
    for g in uniq:
        m = g_arr == g
        s = X[m].T @ u[m]
        meat += np.outer(s, s)
    G = len(uniq)
    k = 2
    if G < 2 or n <= k:
        return float(beta[1]), None, None
    corr = (G / (G - 1.0)) * ((n - 1.0) / (n - k))
    V = corr * XtX_inv @ meat @ XtX_inv
    se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else None
    t = float(beta[1] / se) if se else None
    return float(beta[1]), se, t


def measure(bars):
    # ---------- per window frames with raw share (recorded, else recomputed) ----------
    frames = []  # (coin, window, df)
    err_a, err_b = [], []
    for coin in sorted(bars):
        for w in sorted(bars[coin], key=lambda s: (len(str(s)), str(s))):
            df = bars[coin][w].copy().reset_index(drop=True)
            if len(df) == 0:
                continue
            ca, cb = _recompute_candidates(df)
            raw = pd.to_numeric(df[RAW_COL], errors="coerce") if RAW_COL in df.columns else pd.Series(np.nan, index=df.index)
            m = raw.notna() & ca.notna() & cb.notna()
            if m.any():
                err_a.append(np.abs(raw[m] - ca[m]).values)
                err_b.append(np.abs(raw[m] - cb[m]).values)
            df["_raw"] = raw
            df["_ca"] = ca
            df["_cb"] = cb
            frames.append((coin, w, df))

    mae_a = float(np.mean(np.concatenate(err_a))) if err_a else 0.0
    mae_b = float(np.mean(np.concatenate(err_b))) if err_b else np.inf
    use_b = mae_b < mae_a
    for _, _, df in frames:
        fallback = df["_cb"] if use_b else df["_ca"]
        df["_share_c"] = df["_raw"].where(df["_raw"].notna(), fallback)

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    for _, _, df in frames:
        f = pd.to_numeric(df["forecast"], errors="coerce")
        act = f.notna() & (f != 0)
        n_active += int(act.sum())
        agree = act & (f > 0) & (df["_share_c"] > 1e-12)
        n_agree += int(agree.sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    threshold_txt = "confirm if slope t >= 2 (with positive supporting mean); reject if slope t <= -2"
    main_name = "slope of 20-bar excess forward return on 10-day up-close share (rising-calm grid cases, date-clustered SE)"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": "Fewer than 90% of bars with a non-zero forecast are long bars where more than half of the last 10 closes were up, as the plan's situation requires.",
            "reading": "The situation is a 10-day up-close share above one half with a long forecast; the regime is left to code.",
        }

    # ---------- grid cases ----------
    rows = []
    coin_grid_rets = {}
    for coin, w, df in frames:
        close = pd.to_numeric(df["close"], errors="coerce").values
        n = len(df)
        for i in range(0, n, H):
            if i + H >= n:
                continue
            c0, c1 = close[i], close[i + H]
            if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                continue
            r = c1 / c0 - 1.0
            coin_grid_rets.setdefault(coin, []).append(r)
            rows.append({
                "coin": coin,
                "date": str(pd.Timestamp(df["timestamp"].iloc[i]).normalize().date()) if "timestamp" in df.columns else f"{w}_{i}",
                "ret": r,
                "share": df["_share_c"].iloc[i] + 0.5 if pd.notna(df["_share_c"].iloc[i]) else np.nan,
                "forecast": pd.to_numeric(pd.Series([df["forecast"].iloc[i]]), errors="coerce").iloc[0],
                "regime_ok": (str(df["regime_trend"].iloc[i]) == "rising") and (str(df["regime_agitation"].iloc[i]) == "calm"),
            })
    cases = pd.DataFrame(rows, columns=["coin", "date", "ret", "share", "forecast", "regime_ok"])
    coin_mean = {c: float(np.mean(v)) for c, v in coin_grid_rets.items()}
    if len(cases):
        cases["excess"] = cases["ret"] - cases["coin"].map(coin_mean)
    else:
        cases["excess"] = []

    reg = cases[cases["regime_ok"].astype(bool) & cases["share"].notna() & cases["excess"].notna()] if len(cases) else cases
    n_cases = int(len(reg))
    n_dates = int(reg["date"].nunique()) if n_cases else 0

    slope, se, t = (None, None, None)
    if n_cases >= 3 and reg["share"].nunique() > 1:
        slope, se, t = _cluster_slope_t(reg["share"].values, reg["excess"].values, reg["date"].values)

    sup = cases[(cases["forecast"] > 0) & cases["excess"].notna()] if len(cases) else cases
    sup_mean = float(sup["excess"].mean()) if len(sup) else None
    sup_pass = bool(sup_mean is not None and sup_mean > 0)

    counts = {"grid cases in the regime": n_cases, "distinct dates": n_dates,
              "supporting grid bars with forecast above 0": int(len(sup))}

    if n_cases < 60 or n_dates < 20:
        status = "not observable"
        decided = (f"Minimum not reached: {n_cases} grid cases in the regime (need 60) and "
                   f"{n_dates} distinct dates (need 20).")
    elif t is None:
        status = "inconclusive"
        decided = "The slope's clustered t could not be computed, so neither confirm nor reject is met."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The main slope's t is 2 or more and the supporting mean excess return is positive."
    elif t <= -2:
        status = "rejected"
        decided = "The main slope's t is -2 or less: a higher share is followed by a weaker 20-day rise than holding."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting mean is not positive, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2, which the plan calls inconclusive."

    reading = ("Situation = share above one half on the long side (regime left to code); cases are rising/calm grid bars "
               "(positions 0, 20, ... of each window) with a 20-bar forward return inside the window; the share is the "
               "recorded raw value + 0.5, recomputed from prices where not recorded (up close read as "
               + ("close above open" if use_b else "close above previous close")
               + ", the reading that matches the recorded values better); the excess removes the coin's mean "
               "non-overlapping 20-bar return over all its windows; the supporting check uses all grid bars with forecast above 0; "
               "the plan's minimum counts are treated as 'not observable' per the workflow.")

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": {"name": "slope t, standard errors clustered by date", "value": t} if t is not None else None,
            "threshold": threshold_txt,
        },
        "supporting_check": {
            "name": "mean excess 20-bar forward return on grid bars with forecast above 0",
            "value": sup_mean,
            "passed": sup_pass if sup_mean is not None else False,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
