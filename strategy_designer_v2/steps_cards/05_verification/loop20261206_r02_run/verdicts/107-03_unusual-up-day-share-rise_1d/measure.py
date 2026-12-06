import numpy as np
import pandas as pd


def _ols(y, X):
    """OLS with intercept already in X; returns coefficients, standard errors and t."""
    y = np.asarray(y, dtype=float)
    X = np.asarray(X, dtype=float)
    n, k = X.shape
    if n <= k:
        return None, None, None
    XtX = X.T @ X
    try:
        XtX_inv = np.linalg.inv(XtX)
    except np.linalg.LinAlgError:
        XtX_inv = np.linalg.pinv(XtX)
    beta = XtX_inv @ X.T @ y
    resid = y - X @ beta
    s2 = float(resid @ resid) / (n - k)
    se = np.sqrt(np.maximum(np.diag(XtX_inv) * s2, 0.0))
    with np.errstate(divide="ignore", invalid="ignore"):
        t = np.where(se > 0, beta / se, np.nan)
    return beta, se, t


def _f(x):
    if x is None:
        return None
    try:
        x = float(x)
    except Exception:
        return None
    if np.isnan(x) or np.isinf(x):
        return None
    return x


def measure(bars):
    H = 10
    PAST = 20
    SHORT = 20
    LONG = 90
    RAW = "debug_info.components.upshare_excess.last_history_value"

    # ---------------- 1. Situation check ----------------
    # Situation (Fidelity): the 20-day up-close share above the coin's 90-day share
    # (raw value > 0). Outcome is a rise, so the expected side is long.
    n_active = 0
    n_agree = 0
    for coin in sorted(bars.keys()):
        for w in sorted(bars[coin].keys()):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float)
            up = (close > close.shift(1)).astype(float)
            up[close.shift(1).isna()] = np.nan
            share_s = up.rolling(SHORT, min_periods=SHORT).mean()
            share_l = up.rolling(LONG, min_periods=LONG).mean()
            recomputed = share_s - share_l
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
                raw = raw.where(raw.notna(), recomputed)
            else:
                raw = recomputed
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (fc > 0) & raw.notna() & (raw > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of 10-bar forward return minus coin's mean 10-bar return on forecast, rising calm grid cases"
    threshold = "confirm: t >= 2 on >= 100 cases (and supporting coefficient > 0); reject: t <= -2 on >= 100 cases"
    reading = ("Situation bars are those whose raw 20-day minus 90-day up-close share (recorded, else recomputed "
               "from closes within the window) is above 0, on the long side; the coin's mean 10-bar return is the "
               "mean of its forward returns at grid positions 0, 10, 20, ... over all its windows regardless of regime; "
               "cases are rising-calm grid bars with a full 10-bar forward return inside the window and a recorded "
               "forecast; the plan's minimum counts lead to 'not observable' as the workflow requires; the supporting "
               "regression uses the cases that also have 20 past bars in the window.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": _f(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars where the 20-day "
                           "up-close share is above the 90-day share, so the config does not trade the plan's situation."
                           if n_active > 0 else
                           "The record has no bar with a non-zero forecast, so the config never takes the plan's position."),
            "reading": reading,
        }

    # ---------------- 2. Criterion ----------------
    rows = []
    for coin in sorted(bars.keys()):
        coin_grid_rets = []
        coin_rows = []
        for w in sorted(bars[coin].keys()):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            tr = df["regime_trend"].astype(str).values
            ag = df["regime_agitation"].astype(str).values
            n = len(df)
            for p in range(0, n, H):
                if p + H >= n:
                    continue
                c0, c1 = close[p], close[p + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_grid_rets.append(r)
                if tr[p] == "rising" and ag[p] == "calm" and np.isfinite(fc[p]):
                    if p - PAST >= 0 and np.isfinite(close[p - PAST]) and close[p - PAST] != 0:
                        past = c0 / close[p - PAST] - 1.0
                    else:
                        past = np.nan
                    coin_rows.append((coin, w, p, r, float(fc[p]), past))
        if coin_grid_rets:
            mu = float(np.mean(coin_grid_rets))
            for (c, w, p, r, f, past) in coin_rows:
                rows.append((c, w, p, r - mu, f, past))

    n_cases = len(rows)
    n_pos = int(sum(1 for r in rows if r[4] > 0))
    counts = {"grid cases in rising calm": int(n_cases),
              "grid cases in rising calm with forecast above 0": n_pos}

    slope = None
    t_slope = None
    if n_cases >= 3:
        y = np.array([r[3] for r in rows])
        x = np.array([r[4] for r in rows])
        if np.std(x) > 0:
            beta, se, t = _ols(y, np.column_stack([np.ones(len(x)), x]))
            if beta is not None:
                slope = _f(beta[1])
                t_slope = _f(t[1])

    sup_coef = None
    sup_n = 0
    sub = [r for r in rows if np.isfinite(r[5])]
    sup_n = len(sub)
    if sup_n >= 4:
        y2 = np.array([r[3] for r in sub])
        x2 = np.array([r[4] for r in sub])
        p2 = np.array([r[5] for r in sub])
        if np.std(x2) > 0:
            beta2, se2, t2 = _ols(y2, np.column_stack([np.ones(sup_n), x2, p2]))
            if beta2 is not None:
                sup_coef = _f(beta2[1])
    sup_passed = None if sup_coef is None else bool(sup_coef > 0)
    counts["cases in supporting regression"] = int(sup_n)

    main = {"name": main_name,
            "value": slope,
            "statistic": None if t_slope is None else {"name": "OLS t of slope", "value": t_slope},
            "threshold": threshold}
    support = {"name": "forecast coefficient with 20-bar past return as second regressor",
               "value": sup_coef, "passed": sup_passed}

    if n_cases < 100:
        status = "not observable"
        decided = f"Only {n_cases} grid cases in rising calm, fewer than the plan's minimum of 100."
    elif n_pos < 30:
        status = "not observable"
        decided = f"Only {n_pos} rising-calm grid cases with a forecast above 0, fewer than the plan's minimum of 30."
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in the forecast), so neither rule is met."
    elif t_slope >= 2:
        if sup_passed:
            status = "confirmed"
            decided = "The slope has t >= 2 on at least 100 cases and the forecast's coefficient stays above 0 with the past 20-bar return added."
        else:
            status = "inconclusive"
            decided = "The slope has t >= 2 but the forecast's coefficient in the supporting check is 0 or below (or not computable)."
    elif t_slope <= -2:
        status = "rejected"
        decided = "The slope has t <= -2 on at least 100 cases."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": _f(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
