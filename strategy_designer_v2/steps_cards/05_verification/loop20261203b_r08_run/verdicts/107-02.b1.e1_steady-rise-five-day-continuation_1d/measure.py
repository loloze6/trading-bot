import numpy as np
import pandas as pd


def _ols(y, X):
    """OLS with intercept already in X. Returns (coefs, t-stats) or (None, None)."""
    n, k = X.shape
    if n <= k:
        return None, None
    XtX = X.T @ X
    try:
        XtX_inv = np.linalg.inv(XtX)
    except np.linalg.LinAlgError:
        return None, None
    beta = XtX_inv @ (X.T @ y)
    resid = y - X @ beta
    dof = n - k
    s2 = float(resid @ resid) / dof
    se = np.sqrt(np.clip(np.diag(XtX_inv) * s2, 0, None))
    with np.errstate(divide="ignore", invalid="ignore"):
        t = np.where(se > 0, beta / se, np.nan)
    return beta, t


def measure(bars):
    H = 5
    LOOK = 20
    RAW = "debug_info.components.evenness.last_history_value"

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            raw = (pd.to_numeric(df[RAW], errors="coerce").values
                   if RAW in df.columns else np.full(len(df), np.nan))
            n = len(df)
            for i in range(n):
                if fc[i] == 0:
                    continue
                n_active += 1
                if not np.isnan(raw[i]):
                    sit = raw[i] > 0
                elif i >= LOOK:
                    sit = close[i] > close[i - LOOK]
                else:
                    sit = False
                if sit and fc[i] > 0:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "slope t of 5-bar forward return minus coin's mean 5-bar return on the forecast"
    threshold = "confirm if t >= 2 and supporting forecast slope > 0; reject if t <= -2; else inconclusive"
    sup_name = "forecast slope with the past 20-bar return added as regressor"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are long bars whose 20-bar window rose "
                           "(positive evenness residual), as the plan's situation requires"
                           if n_active > 0 else "No bar has a non-zero forecast, so the situation is never traded."),
            "reading": "The situation is a 20-bar window that rose, read as a positive raw evenness residual (or the close above its 20-bar-earlier close where the raw value is missing), on the long side.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_grid_rets = []
        coin_rows = []
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                fwd = close[i + H] / close[i] - 1.0
                if not np.isfinite(fwd):
                    continue
                coin_grid_rets.append(fwd)
                if rt[i] == "rising" and ra[i] == "calm" and np.isfinite(fc[i]):
                    past = close[i] / close[i - LOOK] - 1.0 if i >= LOOK else np.nan
                    coin_rows.append((coin, fwd, float(fc[i]), past))
        if coin_grid_rets and coin_rows:
            mu = float(np.mean(coin_grid_rets))
            for c, fwd, f, past in coin_rows:
                rows.append((c, fwd - mu, f, past))

    cases = len(rows)
    coins = len(set(r[0] for r in rows))
    counts = {"non-overlapping in-regime cases": int(cases), "coins": int(coins)}

    t_main = None
    slope_main = None
    sup_slope = None
    sup_passed = None
    if cases >= 3:
        y = np.array([r[1] for r in rows])
        f = np.array([r[2] for r in rows])
        X = np.column_stack([np.ones(cases), f])
        b, t = _ols(y, X)
        if b is not None and np.isfinite(t[1]):
            slope_main = float(b[1])
            t_main = float(t[1])
        p = np.array([r[3] for r in rows])
        m = np.isfinite(p)
        if m.sum() >= 4:
            X2 = np.column_stack([np.ones(int(m.sum())), f[m], p[m]])
            b2, _ = _ols(y[m], X2)
            if b2 is not None:
                sup_slope = float(b2[1])
                sup_passed = bool(sup_slope > 0)

    reading = ("Cases are bars at grid positions 0,5,10,... of each window with a full 5-bar forward return in the window "
               "and regime_trend 'rising' and regime_agitation 'calm'; the coin's mean 5-bar return is over all its grid "
               "bars of all windows; one pooled OLS with intercept over all coins; the supporting regression drops cases "
               "without 20 prior bars in the window; the plan's minimum-count clause is reported as 'not observable'.")

    if cases < 100 or coins < 6:
        status = "not observable"
        decided = (f"Minimum counts not reached: {cases} non-overlapping in-regime cases (need 100) on "
                   f"{coins} coins (need 6).")
    elif t_main is None:
        status = "inconclusive"
        decided = "The forecast slope's t could not be computed (no variation in the forecast), which meets neither confirm nor reject."
    elif t_main >= 2 and sup_passed:
        status = "confirmed"
        decided = "Confirm rule: slope t is 2 or more and the forecast's slope stays above 0 with the past 20-bar return added."
    elif t_main <= -2:
        status = "rejected"
        decided = "Reject rule: slope t is -2 or less."
    elif t_main >= 2:
        status = "inconclusive"
        decided = "Inconclusive rule: t is 2 or more but the supporting forecast slope is at or below 0 (or not computable)."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: slope t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope_main,
            "statistic": ({"name": "OLS slope t", "value": t_main} if t_main is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {"name": sup_name, "value": sup_slope, "passed": sup_passed},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
