import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.swings_spanned.last_history_value"
    H = 5
    LOOK = 20
    MIN_CASES = 150

    # ---------- 1. Situation check ----------
    # Fidelity situation: the 20-day climb in current swings. The forecast is clipped at 0,
    # so the situation is a raw ratio > 0. The expected side is long, because the outcome is a rise.
    # The regime is checked by code, not here.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = d["close"].astype(float)
            fc = d["forecast"].astype(float)
            raw = d[RAW].astype(float) if RAW in d.columns else pd.Series(np.nan, index=d.index)
            ret20 = close / close.shift(LOOK) - 1.0  # inside this window only
            # Where the raw value is missing, its sign is the sign of the 20-day return.
            sit_val = raw.where(raw.notna(), ret20)
            active = fc.notna() & (fc != 0)
            agree = active & (fc > 0) & (sit_val > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of excess forward 5-bar return on raw swings-spanned value, controlling raw 20-day return"
    threshold = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; at least 150 independent grid cases"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on long side": n_agree},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are long bars where the raw "
                           "swings-spanned value (20-day climb) is positive."
                           if n_active > 0 else "No bar has a non-zero forecast, so the situation cannot be matched."),
            "reading": "The situation is a positive raw swings-spanned value (the 20-day return when the raw value is unrecorded), held long; the regime is left to code.",
        }

    # ---------- 2. Criterion ----------
    # This is the coin's mean 5-bar return over all its windows, on the non-overlapping grid.
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = df["close"].astype(float).reset_index(drop=True).values
            n = len(c)
            for p in range(0, n - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] != 0:
                    rets.append(c[p + H] / c[p] - 1.0)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    rows = []
    for coin, wins in bars.items():
        m = coin_mean.get(coin, np.nan)
        if not np.isfinite(m):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0 or RAW not in df.columns:
                continue
            d = df.reset_index(drop=True)
            c = d["close"].astype(float).values
            raw = d[RAW].astype(float).values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for p in range(0, n, H):
                if p + H >= n or p - LOOK < 0:
                    continue
                if not np.isfinite(raw[p]):
                    continue
                if not (np.isfinite(c[p]) and np.isfinite(c[p + H]) and np.isfinite(c[p - LOOK])):
                    continue
                if c[p] == 0 or c[p - LOOK] == 0:
                    continue
                y = c[p + H] / c[p] - 1.0 - m
                r20 = c[p] / c[p - LOOK] - 1.0
                rows.append((y, raw[p], r20, ts.iloc[p].strftime("%Y-%m-%d")))

    n_cases = len(rows)
    days = sorted(set(r[3] for r in rows))
    n_days = len(days)
    counts = {"independent grid cases": n_cases, "days (clusters)": n_days}
    reading = ("Cases are bars on each window's 0,5,10,... grid where the raw value is recorded, with a full 5-bar future "
               "and 20 prior bars in the same window; the coin's mean is taken over its whole grid in all windows; "
               "the OLS has an intercept, and its SEs are clustered by UTC date with the CR1 correction.")

    if n_cases < MIN_CASES:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": f"Only {n_cases} independent grid cases, fewer than the plan's minimum of 150.",
            "reading": reading,
        }

    arr = np.array([[r[0], r[1], r[2]] for r in rows], dtype=float)
    y = arr[:, 0]
    X = np.column_stack([np.ones(n_cases), arr[:, 1], arr[:, 2]])
    k = X.shape[1]
    XtX_inv = np.linalg.pinv(X.T @ X)
    beta = XtX_inv @ (X.T @ y)
    resid = y - X @ beta
    groups = np.array([r[3] for r in rows])
    meat = np.zeros((k, k))
    for g in np.unique(groups):
        idx = groups == g
        s = X[idx].T @ resid[idx]
        meat += np.outer(s, s)
    G = n_days
    if G > 1 and n_cases > k:
        corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - k))
    else:
        corr = 1.0
    V = corr * XtX_inv @ meat @ XtX_inv
    se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
    slope = float(beta[1])
    t = float(slope / se) if np.isfinite(se) and se > 0 else np.nan

    if np.isfinite(t) and slope > 0 and t >= 2:
        status = "confirmed"
        decided = f"Confirm: the slope on the raw swings-spanned value is positive with t = {t:.2f} >= 2 on {n_cases} >= 150 grid cases."
    elif np.isfinite(t) and slope < 0 and t <= -2:
        status = "rejected"
        decided = f"Reject: the slope is negative with t = {t:.2f} <= -2 on {n_cases} >= 150 grid cases."
    else:
        status = "inconclusive"
        decided = f"Inconclusive: the slope's t = {t:.2f} lies between -2 and 2 (or cannot be computed) on {n_cases} grid cases."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": {"name": "t of slope, SE clustered by day",
                          "value": t if np.isfinite(t) else None},
            "threshold": threshold,
        },
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
