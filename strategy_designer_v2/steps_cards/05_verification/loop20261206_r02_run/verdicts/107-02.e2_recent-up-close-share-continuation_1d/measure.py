import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    RAW = "debug_info.components.up_share.last_history_value"

    def _ols_cluster(y, X, groups):
        # Least squares with an intercept already in X; standard errors clustered by day
        # (each day's score contributions summed into one case).
        X = np.asarray(X, float)
        y = np.asarray(y, float)
        n, k = X.shape
        XtX = X.T @ X
        try:
            XtX_inv = np.linalg.inv(XtX)
        except np.linalg.LinAlgError:
            return None, None, None
        beta = XtX_inv @ (X.T @ y)
        e = y - X @ beta
        g = pd.Series(groups).astype(str).values
        uniq = pd.unique(g)
        G = len(uniq)
        if G < 2 or n <= k:
            return beta, None, G
        meat = np.zeros((k, k))
        df_s = pd.DataFrame(X * e[:, None])
        df_s["g"] = g
        sums = df_s.groupby("g", sort=False).sum().values
        for s in sums:
            meat += np.outer(s, s)
        corr = (G / (G - 1.0)) * ((n - 1.0) / (n - k))
        V = corr * XtX_inv @ meat @ XtX_inv
        se = np.sqrt(np.clip(np.diag(V), 0, None))
        return beta, se, G

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float)
            up = (close.diff() > 0).astype(float)
            up[close.diff().isna()] = np.nan
            recomputed = up.rolling(H, min_periods=H).mean()
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
                raw = raw.where(raw.notna(), recomputed)
            else:
                raw = recomputed
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw > 0) & (fc > 0)
            n_agree += int(agree.sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    main_name = "OLS slope of next-10-bar return minus coin's mean 10-bar return on forecast, grid bars in rising calm regime"
    main_thr = "confirm t >= 2 (with supporting slope > 0), reject t <= -2, on at least 100 grid cases"
    reading = ("Bars of the situation are bars whose raw 10-bar up-close share (recorded, else recomputed from closes "
               "inside the window) is above 0 with a positive forecast; grid cases are rising-calm grid bars with a "
               "non-missing forecast (zero forecasts included) and a 10-bar forward return inside the window; holding is "
               "the coin's mean return over every window's non-overlapping 10-bar grid; the t uses standard errors "
               "clustered by UTC day (each day's cases summed into one); the supporting regression uses grid cases "
               "with a full 10-bar past return inside the window.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars with a positive 10-bar "
                           "up-close share, so the config does not trade the plan's situation on its side."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    # Holding: coin's mean 10-bar return over all windows (non-overlapping grid)
    hold_mean = {}
    rows = []
    for coin, wins in bars.items():
        all_rets = []
        per_win = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            nb = len(df)
            for p in range(0, nb, H):
                if p + H < nb and close[p] > 0 and np.isfinite(close[p]) and np.isfinite(close[p + H]):
                    all_rets.append(close[p + H] / close[p] - 1.0)
            per_win.append(df)
        hold_mean[coin] = float(np.mean(all_rets)) if len(all_rets) else np.nan

        for df in per_win:
            close = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            days = ts.dt.floor("D").astype(str).values
            nb = len(df)
            for p in range(0, nb, H):
                if p + H >= nb:
                    continue
                if not (rt[p] == "rising" and ra[p] == "calm"):
                    continue
                if not np.isfinite(fc[p]):
                    continue
                if not (np.isfinite(close[p]) and np.isfinite(close[p + H]) and close[p] > 0):
                    continue
                fwd = close[p + H] / close[p] - 1.0
                past = (close[p] / close[p - H] - 1.0) if (p - H >= 0 and close[p - H] > 0) else np.nan
                rows.append({
                    "coin": coin, "day": days[p], "fc": float(fc[p]),
                    "y": fwd - hold_mean[coin], "past": past,
                })

    data = pd.DataFrame(rows, columns=["coin", "day", "fc", "y", "past"])
    data = data[np.isfinite(data["y"])] if len(data) else data
    n_cases = int(len(data))
    n_days = int(data["day"].nunique()) if n_cases else 0

    slope = None
    t_main = None
    if n_cases >= 3 and data["fc"].nunique() > 1:
        X = np.column_stack([np.ones(n_cases), data["fc"].values])
        beta, se, _ = _ols_cluster(data["y"].values, X, data["day"].values)
        if beta is not None:
            slope = float(beta[1])
            if se is not None and se[1] > 0:
                t_main = float(beta[1] / se[1])

    supp_slope = None
    supp_t = None
    d2 = data[np.isfinite(data["past"])] if n_cases else data
    n_supp = int(len(d2))
    if n_supp >= 4 and d2["fc"].nunique() > 1:
        X2 = np.column_stack([np.ones(n_supp), d2["fc"].values, d2["past"].values])
        beta2, se2, _ = _ols_cluster(d2["y"].values, X2, d2["day"].values)
        if beta2 is not None:
            supp_slope = float(beta2[1])
            if se2 is not None and se2[1] > 0:
                supp_t = float(beta2[1] / se2[1])
    supp_passed = None if supp_slope is None else bool(supp_slope > 0)

    counts = {"grid cases in the regime": n_cases, "days of the grid cases": n_days,
              "grid cases with past 10-bar return": n_supp}

    if n_cases < 100:
        status = "not observable"
        decided_by = f"Only {n_cases} grid cases in the rising calm regime, fewer than the plan's minimum of 100."
    elif t_main is None:
        status = "inconclusive"
        decided_by = "The slope's t could not be computed on the grid cases, so neither the confirm nor the reject rule is met."
    elif t_main >= 2 and supp_passed:
        status = "confirmed"
        decided_by = "Main slope t >= 2 on at least 100 grid cases and the forecast's slope stays above 0 with the past 10-bar return controlled."
    elif t_main <= -2:
        status = "rejected"
        decided_by = "Main slope t <= -2 on at least 100 grid cases: a higher share is followed by weaker returns than holding."
    elif t_main >= 2:
        status = "inconclusive"
        decided_by = "Main slope t >= 2, but the forecast's slope turns to 0 or below (or cannot be estimated) once the past rise is controlled."
    else:
        status = "inconclusive"
        decided_by = "Main slope t lies between -2 and 2 on at least 100 grid cases."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if t_main is None else {"name": "slope t, day-clustered", "value": t_main},
            "threshold": main_thr,
        },
        "supporting_check": {
            "name": "forecast slope with past 10-bar return added (must be > 0)",
            "value": supp_slope,
            "passed": supp_passed,
        },
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
