import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    BAND = 2.0
    MIN_CASES = 100
    MIN_DAYS = 60

    reading = (
        "Situation = 20-bar close-to-close return > 0 and 1-bar return > 0, recomputed from closes inside each window, "
        "expected side long; active bars in a window's first 20 rows (where r20 cannot be computed without crossing "
        "into unrecorded warm-up) are left out of the agreement share; a bet is a rise of the positive forecast of at "
        "least 2 points from its lowest positive level since the last bet (from 0 after a flat); the case is the first "
        "bet of each 5-row grid cell counted from the window's first row, kept only if close[t+5] exists in the same "
        "window; cases are all bets (no extra regime filter, the forecast is already gated); the coin's mean and usual "
        "5-bar move are the mean and std (ddof 1) of its non-overlapping 5-bar returns on the same grids over all its "
        "windows; the slope is OLS with intercept and its t uses day-clustered (CR1) standard errors; minimum counts "
        "not reached give 'not observable'."
    )

    def _num(s):
        return pd.to_numeric(s, errors="coerce")

    # ---------- 1. situation check ----------
    n_active_checked = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = _num(df["close"]).to_numpy(dtype=float)
            fc = _num(df["forecast"]).fillna(0.0).to_numpy(dtype=float)
            n = len(close)
            r20 = np.full(n, np.nan)
            r1 = np.full(n, np.nan)
            if n > 20:
                r20[20:] = close[20:] / close[:-20] - 1.0
            if n > 1:
                r1[1:] = close[1:] / close[:-1] - 1.0
            active = fc != 0
            determinable = ~np.isnan(r20) & ~np.isnan(r1)
            mask = active & determinable
            situ = (r20 > 0) & (r1 > 0)
            n_active_checked += int(mask.sum())
            n_agree += int((mask & situ & (fc > 0)).sum())

    if n_active_checked > 0:
        agreement = n_agree / n_active_checked
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    main_name = "pooled slope of excess 5-bar return (in usual 5-bar moves) on the forecast at the bet bar"
    threshold = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; otherwise inconclusive"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": (
                f"Only {agreement:.1%} of the active bars are long bars with a positive 20-day return and an up day, "
                "below the 90 % the plan's situation requires."
            ),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    xs, ys, days = [], [], []
    for coin, wins in bars.items():
        # coin's normal drift and usual move over 5 bars
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = _num(df["close"]).to_numpy(dtype=float)
            for p in range(0, len(close) - H, H):
                a, b = close[p], close[p + H]
                if np.isfinite(a) and np.isfinite(b) and a > 0:
                    grid_rets.append(b / a - 1.0)
        if len(grid_rets) < 2:
            continue
        mu = float(np.mean(grid_rets))
        sd = float(np.std(grid_rets, ddof=1))
        if not np.isfinite(sd) or sd <= 0:
            continue

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = _num(df["close"]).to_numpy(dtype=float)
            fc = _num(df["forecast"]).fillna(0.0).to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(close)
            # bets
            bet = np.zeros(n, dtype=bool)
            low = 0.0
            prev_pos = False
            for i in range(n):
                f = fc[i]
                if f <= 0:
                    low = 0.0
                    prev_pos = False
                    continue
                if not prev_pos:
                    low = 0.0
                prev_pos = True
                if f - low >= BAND:
                    bet[i] = True
                    low = f
                else:
                    low = min(low, f)
            # first bet of each grid cell
            for c0 in range(0, n, H):
                idx = np.where(bet[c0:c0 + H])[0]
                if len(idx) == 0:
                    continue
                t = c0 + int(idx[0])
                if t + H >= n:
                    continue
                a, b = close[t], close[t + H]
                if not (np.isfinite(a) and np.isfinite(b) and a > 0):
                    continue
                if pd.isna(ts.iloc[t]):
                    continue
                y = ((b / a - 1.0) - mu) / sd
                xs.append(float(fc[t]))
                ys.append(float(y))
                days.append(ts.iloc[t].normalize())

    n_cases = len(xs)
    n_days = len(set(days))
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}
    sc = {"agreement": (float(agreement) if agreement is not None else None), "passed": True}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        which = []
        if n_cases < MIN_CASES:
            which.append(f"{n_cases} cases < {MIN_CASES}")
        if n_days < MIN_DAYS:
            which.append(f"{n_days} distinct days < {MIN_DAYS}")
        return {
            "status": "not observable",
            "situation_check": sc,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "The plan's minimum count is not reached: " + "; ".join(which) + ".",
            "reading": reading,
        }

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    X = np.column_stack([np.ones_like(x), x])
    XtX = X.T @ X
    try:
        XtX_inv = np.linalg.inv(XtX)
    except np.linalg.LinAlgError:
        return {
            "status": "inconclusive",
            "situation_check": sc,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "The forecast does not vary across cases, so no slope or t can be computed: neither rule is met.",
            "reading": reading,
        }
    beta = XtX_inv @ (X.T @ y)
    u = y - X @ beta
    day_codes = pd.Series(days).astype("int64").to_numpy()
    meat = np.zeros((2, 2))
    for d in np.unique(day_codes):
        m = day_codes == d
        s = X[m].T @ u[m]
        meat += np.outer(s, s)
    G = len(np.unique(day_codes))
    N, K = X.shape
    corr = (G / (G - 1.0)) * ((N - 1.0) / (N - K)) if G > 1 and N > K else 1.0
    V = corr * XtX_inv @ meat @ XtX_inv
    se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
    slope = float(beta[1])
    tval = slope / se if np.isfinite(se) and se > 0 else float("nan")

    if np.isfinite(tval) and slope > 0 and tval >= 2:
        status = "confirmed"
        decided = f"Confirm rule met: the slope is positive ({slope:.4f}) with day-clustered t = {tval:.2f} >= 2."
    elif np.isfinite(tval) and slope < 0 and tval <= -2:
        status = "rejected"
        decided = f"Reject rule met: the slope is negative ({slope:.4f}) with day-clustered t = {tval:.2f} <= -2."
    else:
        status = "inconclusive"
        decided = f"Inconclusive rule met: day-clustered t = {tval:.2f} lies between -2 and 2 (slope {slope:.4f})."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": {"name": "slope t, cases of one day clustered (CR1)",
                          "value": (float(tval) if np.isfinite(tval) else None)},
            "threshold": threshold,
        },
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
