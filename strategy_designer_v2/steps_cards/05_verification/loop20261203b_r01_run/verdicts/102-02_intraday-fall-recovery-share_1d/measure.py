import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    DROP_MIN = 5.0  # open-to-low drop threshold, in percent (config rule "drop gte 5.0")
    MIN_DAYS = 30
    eps = 1e-9

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            o = pd.to_numeric(df["open"], errors="coerce").to_numpy(dtype=float)
            lo = pd.to_numeric(df["low"], errors="coerce").to_numpy(dtype=float)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            with np.errstate(divide="ignore", invalid="ignore"):
                drop = (o - lo) / o * 100.0
            active = f != 0
            situ = np.isfinite(drop) & (drop >= DROP_MIN - eps)
            n_active += int(active.sum())
            n_agree += int((active & situ & (f > 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "cluster-by-day t of the slope of excess 3-bar return on forecast"
    threshold = "confirm if slope t >= 2 and mean excess > 0; reject if slope t <= -2; at least 30 cases on separate days"
    reading = ("Situation = bar with (open-low)/open >= 5 % from prices, side long (forecast > 0); "
               "cases are bars at grid positions 0,3,6,... of each window with forecast > 0 and a close 3 bars later "
               "in the same window; the coin's mean 3-bar return is over the same grid of all its windows; "
               "'cases of one day summed into one' is read as an OLS slope with day-clustered standard errors "
               "(each day's score contributions summed); 'separate days' are distinct UTC dates of the cases; "
               "fewer than 30 such days gives 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on long side": int(n_agree)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are long bars on days with an "
                           "open-to-low drop of at least 5 %, so the config does not trade the plan's situation."
                           if n_active > 0 else "No bar has a non-zero forecast, so the plan's situation is never traded."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    xs, ys, days = [], [], []
    for coin, wins in bars.items():
        coin_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n - H, H):
                c0, c1 = c[i], c[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                if np.isfinite(f[i]) and f[i] > 0:
                    coin_cases.append((r, float(f[i]), ts.iloc[i].strftime("%Y-%m-%d")))
        if len(coin_rets) == 0:
            continue
        mu = float(np.mean(coin_rets))
        for r, fv, d in coin_cases:
            xs.append(fv)
            ys.append(r - mu)
            days.append(d)

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n_cases = int(len(x))
    n_days = int(len(set(days)))

    mean_excess = float(np.mean(y)) if n_cases > 0 else None

    slope = None
    t_slope = None
    if n_cases >= 3 and np.var(x) > 0:
        X = np.column_stack([np.ones(n_cases), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ (X.T @ y)
        resid = y - X @ beta
        slope = float(beta[1])
        dser = pd.Series(days)
        scores = pd.DataFrame(X * resid[:, None]).groupby(dser.values).sum().to_numpy()
        G = scores.shape[0]
        k = 2
        meat = scores.T @ scores
        V = XtX_inv @ meat @ XtX_inv
        if G > 1 and n_cases > k:
            V = V * (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - k))
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else 0.0
        if se > 0:
            t_slope = float(slope / se)

    support_passed = None if mean_excess is None else bool(mean_excess > 0)

    counts = {"cases": n_cases, "cases on separate days": n_days}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided_by = f"Only {n_days} cases on separate days, below the plan's minimum of 30."
    elif t_slope is None:
        status = "inconclusive"
        decided_by = "The slope's t cannot be computed (no variation in the forecast), so neither confirm nor reject is met."
    elif t_slope >= 2 and mean_excess is not None and mean_excess > 0:
        status = "confirmed"
        decided_by = "The slope's t is 2 or more and the mean excess 3-bar return of the cases is above 0."
    elif t_slope <= -2:
        status = "rejected"
        decided_by = "The slope's t is -2 or less."
    elif t_slope >= 2:
        status = "inconclusive"
        decided_by = "The slope's t is 2 or more but the mean excess 3-bar return is 0 or below."
    else:
        status = "inconclusive"
        decided_by = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if t_slope is None else {"name": "slope t, day-clustered", "value": t_slope},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean excess 3-bar return of the cases above 0",
            "value": mean_excess,
            "passed": support_passed,
        },
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
