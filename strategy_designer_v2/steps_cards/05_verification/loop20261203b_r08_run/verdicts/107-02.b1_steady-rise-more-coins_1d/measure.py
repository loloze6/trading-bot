import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    RAW = "debug_info.components.steadiness.last_history_value"

    def recompute_raw(close, i, period=20, k=3):
        # Fallback only when the recorded raw value is missing on a bar.
        if i < period:
            return np.nan
        c = close[i - period:i + 1]
        rise = c[-1] / c[0] - 1.0
        if not np.isfinite(rise) or rise <= 0:
            return 0.0
        gains = c[1:] / c[:-1] - 1.0
        top = np.sort(gains[gains > 0])[::-1][:k]
        return 1.0 - top.sum() / rise

    def ols_cluster(y, X, groups):
        # OLS with intercept; standard errors with each day's contributions summed (clustered by day).
        n = len(y)
        Xc = np.column_stack([np.ones(n), X])
        XtX = Xc.T @ Xc
        if np.linalg.matrix_rank(XtX) < Xc.shape[1]:
            return None, None
        XtX_inv = np.linalg.inv(XtX)
        beta = XtX_inv @ Xc.T @ y
        e = y - Xc @ beta
        scores = Xc * e[:, None]
        df = pd.DataFrame(scores)
        df["g"] = groups
        S = df.groupby("g").sum().values
        G = S.shape[0]
        meat = S.T @ S
        corr = G / (G - 1.0) if G > 1 else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
        t = beta[1] / se if np.isfinite(se) and se > 0 else np.nan
        return float(beta[1]), (float(t) if np.isfinite(t) else None)

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            raw = (pd.to_numeric(df[RAW], errors="coerce").values
                   if RAW in df.columns else np.full(len(df), np.nan))
            for i in range(len(df)):
                if not np.isfinite(fc[i]) or fc[i] == 0:
                    continue
                n_active += 1
                r = raw[i]
                if not np.isfinite(r):
                    r = recompute_raw(close, i)
                if np.isfinite(r) and r > 0 and fc[i] > 0:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.9)

    main_name = "slope of coin-demeaned 10-bar forward return on forecast (rising calm, 10-bar grid)"
    thr = "confirm: slope > 0 with t >= 2 (day-clustered); reject: slope < 0 with t <= -2"
    reading = ("Grid cases are all rising-calm grid bars with a non-missing forecast (zeros included); the coin's mean "
               "10-bar return is taken over all grid bars of all its windows; the t sums each day's regression "
               "contributions into one cluster (cluster-robust OLS, G/(G-1) correction); the control is "
               "close[t]/close[t-20]-1 inside the window, rows without it dropped from the controlled regression; "
               "the situation is the recorded raw steadiness value > 0 with a positive forecast (long side).")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of bars with a nonzero forecast have a positive raw steadiness value "
                           "(a 20-day rise not carried wholly by its 3 largest up days) with a long forecast."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_fwd = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            tr = df["regime_trend"].astype(str).values
            ag = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                fwd = close[i + H] / close[i] - 1.0
                if not np.isfinite(fwd):
                    continue
                coin_fwd.append(fwd)
                if tr[i] == "rising" and ag[i] == "calm" and np.isfinite(fc[i]):
                    past = close[i] / close[i - 20] - 1.0 if i >= 20 else np.nan
                    coin_rows.append({"coin": coin, "fwd": fwd, "fc": float(fc[i]),
                                      "past20": past, "day": ts.iloc[i].strftime("%Y-%m-%d")})
        if coin_fwd:
            m = float(np.mean(coin_fwd))
            for r in coin_rows:
                r["excess"] = r["fwd"] - m
                rows.append(r)

    data = pd.DataFrame(rows, columns=["coin", "fwd", "fc", "past20", "day", "excess"])
    n_cases = int(len(data))
    n_days = int(data["day"].nunique()) if n_cases else 0
    counts = {"grid cases": n_cases, "distinct days": n_days}

    if n_cases < 100 or n_days < 30:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": {"name": "forecast slope with past 20-day return as control", "value": None, "passed": None},
            "counts": counts,
            "decided_by": f"The plan's minimum of 100 grid cases over 30 distinct days is not reached ({n_cases} cases, {n_days} days).",
            "reading": reading,
        }

    slope, t = ols_cluster(data["excess"].values.astype(float), data[["fc"]].values.astype(float), data["day"].values)

    d2 = data.dropna(subset=["past20"])
    c_slope = None
    if len(d2) >= 3:
        c_slope, _ = ols_cluster(d2["excess"].values.astype(float),
                                 d2[["fc", "past20"]].values.astype(float), d2["day"].values)
    sup_passed = (c_slope is not None and c_slope > 0)

    if slope is None or t is None:
        status = "inconclusive"
        decided = "The forecast does not vary over the grid cases, so the main slope and its t cannot be computed."
    elif slope > 0 and t >= 2:
        if sup_passed:
            status = "confirmed"
            decided = "The main slope is positive with t >= 2 and the forecast's slope stays positive with the past 20-day return as control."
        else:
            status = "inconclusive"
            decided = "A confirming main slope whose controlled slope is zero or negative is inconclusive."
    elif slope < 0 and t <= -2:
        status = "rejected"
        decided = "The main slope is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The main t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": {"name": "t of slope, day-clustered", "value": t},
                         "threshold": thr},
        "supporting_check": {"name": "forecast slope with past 20-day return as control",
                             "value": c_slope, "passed": bool(sup_passed)},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
