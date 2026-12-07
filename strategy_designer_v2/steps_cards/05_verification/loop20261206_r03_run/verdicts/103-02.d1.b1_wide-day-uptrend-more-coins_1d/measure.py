import numpy as np
import pandas as pd


def _ols_slope_clustered(x, y, groups):
    """OLS of y on [1, x]; slope and its t with the cases of one day summed together (cluster-robust by day)."""
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    n = len(x)
    if n < 3 or np.nanstd(x) == 0:
        return None, None, 0
    X = np.column_stack([np.ones(n), x])
    XtX_inv = np.linalg.pinv(X.T @ X)
    beta = XtX_inv @ X.T @ y
    resid = y - X @ beta
    scores = X * resid[:, None]
    sdf = pd.DataFrame(scores, columns=["a", "b"])
    sdf["g"] = list(groups)
    summed = sdf.groupby("g")[["a", "b"]].sum().values
    G = summed.shape[0]
    meat = summed.T @ summed
    k = X.shape[1]
    if G > 1 and n > k:
        corr = (G / (G - 1.0)) * ((n - 1.0) / (n - k))
    else:
        corr = 1.0
    V = corr * (XtX_inv @ meat @ XtX_inv)
    se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
    slope = float(beta[1])
    t = slope / se if (se is not None and np.isfinite(se) and se > 0) else None
    return slope, (float(t) if t is not None and np.isfinite(t) else None), G


def measure(bars):
    H = 5
    LOOK = 20

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    n_undetermined = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = d["close"].astype(float)
            fc = d["forecast"].astype(float).fillna(0.0)
            up20 = close / close.shift(LOOK) - 1.0  # PriceEvolutionComponent, period 20, inside the window
            active = fc != 0
            determinable = up20.notna()
            n_undetermined += int((active & ~determinable).sum())
            act_det = active & determinable
            n_active += int(act_det.sum())
            n_agree += int((act_det & (up20 > 0) & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    reading = ("Situation checked on active bars where the close 20 bars earlier lies in the same window "
               "(close/close[-20]-1 > 0 and forecast > 0; %d earlier active bars left out); drift is the mean of "
               "each coin's non-overlapping 5-bar returns on the window grids over all its windows; the slope is an "
               "OLS with intercept of drift-adjusted 5-bar returns on the forecast, its t clustered by calendar day "
               "(scores summed per day, small-sample factor G/(G-1)*(N-1)/(N-2)); down-close cases are grid cases "
               "with close below the previous close in the same window." % n_undetermined)

    main_name = "slope of 5-bar forward return minus coin drift on the forecast"
    threshold = "confirm: slope > 0 with t >= 2 and down-close slope > 0; reject: slope < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars checked": n_active},
            "decided_by": ("Fewer than 90% of active bars are long bars with the close above its close of 20 bars "
                           "earlier, so the config does not trade the plan's situation on its long side."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    xs, ys, days, down = [], [], [], []
    for coin, wins in bars.items():
        # coin's normal 5-bar drift over all windows (non-overlapping grid)
        all_rets = []
        per_window = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = d["close"].astype(float).values
            n = len(d)
            grid = np.arange(0, n, H)
            for i in grid:
                if i + H < n and np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0:
                    all_rets.append(close[i + H] / close[i] - 1.0)
            per_window.append(d)
        if len(all_rets) == 0:
            continue
        drift = float(np.mean(all_rets))
        for d in per_window:
            close = d["close"].astype(float).values
            fc = d["forecast"].astype(float).fillna(0.0).values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for i in range(0, n, H):
                if fc[i] == 0 or i + H >= n:
                    continue
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0):
                    continue
                r = close[i + H] / close[i] - 1.0 - drift
                xs.append(float(fc[i]))
                ys.append(float(r))
                days.append(str(ts.iloc[i].date()))
                is_down = bool(i >= 1 and np.isfinite(close[i - 1]) and close[i] < close[i - 1])
                down.append(is_down)

    xs = np.array(xs, dtype=float)
    ys = np.array(ys, dtype=float)
    down = np.array(down, dtype=bool)
    days = np.array(days, dtype=object)
    n_cases = int(len(xs))
    n_down = int(down.sum())

    slope, t, n_days = (None, None, 0)
    if n_cases >= 3:
        slope, t, n_days = _ols_slope_clustered(xs, ys, days)
    dslope = None
    if n_down >= 3:
        dslope, _, _ = _ols_slope_clustered(xs[down], ys[down], days[down])

    sup_passed = None if dslope is None else bool(dslope > 0)
    counts = {
        "non-overlapping cases in the condition": n_cases,
        "down-close cases": n_down,
        "days with cases": int(n_days),
    }
    main = {
        "name": main_name,
        "value": slope,
        "statistic": ({"name": "OLS slope t, clustered by day", "value": t} if t is not None else None),
        "threshold": threshold,
    }
    supporting = {"name": "slope on down-close cases above 0", "value": dslope, "passed": sup_passed}

    if n_cases < 100 or n_down < 20:
        status = "not observable"
        which = []
        if n_cases < 100:
            which.append("fewer than 100 non-overlapping cases in the condition (%d)" % n_cases)
        if n_down < 20:
            which.append("fewer than 20 down-close cases (%d)" % n_down)
        decided = "Minimum count not reached: " + " and ".join(which) + "."
    elif slope is None or t is None:
        status = "inconclusive"
        decided = "The main slope or its t could not be estimated, so neither the confirm nor the reject rule is met."
    elif slope > 0 and t >= 2:
        if sup_passed:
            status = "confirmed"
            decided = "The main slope is positive with t >= 2 and the down-close slope is above 0."
        else:
            status = "inconclusive"
            decided = "The main slope is positive with t >= 2 but the down-close slope is at or below 0."
    elif slope < 0 and t <= -2:
        status = "rejected"
        decided = "The main slope is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The main t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
