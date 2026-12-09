import numpy as np
import pandas as pd


def measure(bars):
    H = 14
    P = 28
    RAW = "debug_info.components.smooth_fall.last_history_value"

    def ols(y, X):
        y = np.asarray(y, float)
        X = np.asarray(X, float)
        n, k = X.shape
        if n <= k:
            return None, None
        try:
            XtX_inv = np.linalg.inv(X.T @ X)
        except np.linalg.LinAlgError:
            return None, None
        beta = XtX_inv @ X.T @ y
        resid = y - X @ beta
        s2 = float(resid @ resid) / (n - k)
        se = np.sqrt(np.diag(XtX_inv) * s2)
        with np.errstate(divide="ignore", invalid="ignore"):
            t = beta / se
        return beta, t

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = df["close"].astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            ret = close / close.shift(P) - 1.0
            net = (close - close.shift(P)).abs()
            path = close.diff().abs().rolling(P, min_periods=P).sum()
            er = net / path.replace(0, np.nan)
            recomputed = ret * er
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
                raw = raw.where(raw.notna(), recomputed)
            else:
                raw = recomputed
            active = fc.notna() & (fc != 0)
            situation = raw < 0  # coin fell over 28 days (return x ER < 0)
            agree = active & situation & (fc < 0)  # short side expected
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "pooled OLS slope of 14-bar excess return on forecast (grid bars with forecast < 0)"
    main_thr = "confirm: slope > 0 with t >= 2 on >= 100 cases; reject: slope < 0 with t <= -2 on >= 100 cases"
    supp_name = "forecast coefficient in OLS of excess return on forecast and 28-day return"
    reading = ("Situation read as raw component (28-day return x efficiency ratio) < 0 with forecast < 0; "
               "coin mean 14-bar return taken over all non-overlapping grid bars of all its windows; "
               "OLS with intercept and classical standard errors; supporting regression uses the grid bars "
               "where the 28-day return is computable inside the window; fewer than 100 cases gives "
               "'not observable' as the workflow requires.")

    if agreement is None:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": {"name": supp_name, "value": None, "passed": None},
            "counts": {"grid bars with forecast < 0": 0},
            "decided_by": "No bar has a non-zero forecast, so the idea could not be observed.",
            "reading": reading,
        }

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are bars where the coin fell over "
                           "28 days (return x efficiency ratio < 0) with a short forecast, as the Fidelity requires."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_grid_rets = []
        coin_rows = []
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0):
                    continue
                r = close[i + H] / close[i] - 1.0
                coin_grid_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] < 0:
                    r28 = np.nan
                    if i - P >= 0 and np.isfinite(close[i - P]) and close[i - P] > 0:
                        r28 = close[i] / close[i - P] - 1.0
                    coin_rows.append((coin, fc[i], r, r28))
        if coin_grid_rets:
            mu = float(np.mean(coin_grid_rets))
            for c, f, r, r28 in coin_rows:
                rows.append((c, f, r - mu, r28))

    n_cases = len(rows)
    counts = {"grid bars with forecast < 0": n_cases}

    slope = t_main = None
    if n_cases >= 3:
        f = np.array([r[1] for r in rows])
        y = np.array([r[2] for r in rows])
        beta, t = ols(y, np.column_stack([np.ones(n_cases), f]))
        if beta is not None:
            slope, t_main = float(beta[1]), float(t[1])

    supp_coef = supp_t = None
    sub = [r for r in rows if np.isfinite(r[3])]
    counts["supporting regression cases"] = len(sub)
    if len(sub) >= 4:
        f2 = np.array([r[1] for r in sub])
        y2 = np.array([r[2] for r in sub])
        r28 = np.array([r[3] for r in sub])
        beta2, t2 = ols(y2, np.column_stack([np.ones(len(sub)), f2, r28]))
        if beta2 is not None:
            supp_coef, supp_t = float(beta2[1]), float(t2[1])
    supp_pass = None
    if supp_coef is not None and supp_t is not None and np.isfinite(supp_t):
        supp_pass = bool(supp_coef > 0 and supp_t >= 2)

    if n_cases < 100:
        status = "not observable"
        decided = f"Only {n_cases} grid bars with forecast < 0, below the plan's minimum of 100 cases."
    elif slope is None or t_main is None or not np.isfinite(t_main):
        status = "inconclusive"
        decided = "The main slope's t could not be computed, which meets neither the confirm nor the reject rule."
    elif slope > 0 and t_main >= 2:
        if supp_pass:
            status = "confirmed"
            decided = ("Main slope positive with t >= 2 on at least 100 cases and the forecast keeps a positive "
                       "coefficient with t >= 2 beside the 28-day return: the confirm rule.")
        else:
            status = "inconclusive"
            decided = ("Main slope positive with t >= 2 but the supporting check fails: the plan calls a confirm "
                       "with a failed supporting check inconclusive.")
    elif slope < 0 and t_main <= -2:
        status = "rejected"
        decided = "Main slope negative with t <= -2 on at least 100 cases: the reject rule."
    else:
        status = "inconclusive"
        decided = "Main t between -2 and 2 (or slope sign not matching): the plan's inconclusive rule."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "OLS t of slope", "value": t_main} if t_main is not None else None),
            "threshold": main_thr,
        },
        "supporting_check": {"name": supp_name + " (t >= 2, positive)", "value": supp_t, "passed": supp_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
