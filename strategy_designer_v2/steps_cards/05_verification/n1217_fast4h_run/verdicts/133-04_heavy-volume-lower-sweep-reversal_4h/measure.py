import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    PERIOD = 6
    MIN_CASES = 150
    PP_COL = "debug_info.components.vol_ratio.post_pipeline_value"

    # ---------------- 1. Situation check ----------------
    n_active = 0
    n_agree = 0
    n_active_unverifiable = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            low = pd.to_numeric(d["low"], errors="coerce")
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            prior_low = low.shift(1).rolling(PERIOD, min_periods=PERIOD).min()
            sweep = (low < prior_low) & (close >= prior_low)
            active = fc != 0
            verifiable = prior_low.notna()
            n_active_unverifiable += int((active & ~verifiable).sum())
            act_v = active & verifiable
            n_active += int(act_v.sum())
            n_agree += int((act_v & sweep & (fc > 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of 3-bar excess return on forecast (vol_ratio post_pipeline_value)"
    main_thr = "confirm: slope > 0 with day-clustered t >= 2 (and top-third mean excess > 0); reject: slope < 0 with t <= -2"
    sup_name = "mean excess 3-bar return of top third of forecast > 0"
    reading = ("Sweep bars are rebuilt per window as low[t] < min(low[t-6..t-1]) and close[t] >= that low, "
               "active bars without 6 prior rows in their window are left out of the agreement; one case per 3-bar grid "
               "cell from each window's first row (the first nonzero-forecast bar in the cell), coin mean = mean of the "
               "non-overlapping grid 3-bar returns over all its windows, t from a day-clustered (UTC date) sandwich "
               "variance with the G/(G-1)*(N-1)/(N-K) correction, and the top third = the ceil(n/3) cases with the "
               "largest forecast.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active), "active bars in situation on long side": int(n_agree)},
            "decided_by": ("Fewer than 90% of the nonzero-forecast bars are long bars whose low pierced the prior "
                           "6-bar low and closed at or above it (agreement "
                           f"{agreement if agreement is None else round(agreement, 4)})."),
            "reading": reading,
        }

    # ---------------- 2. Criterion ----------------
    rows = []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            if PP_COL in d.columns:
                pp = pd.to_numeric(d[PP_COL], errors="coerce").values
            else:
                pp = np.full(len(d), np.nan)
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            # coin drift: non-overlapping grid returns
            for i in range(0, n - H, H):
                c0, c1 = close[i], close[i + H]
                if np.isfinite(c0) and np.isfinite(c1) and c0 > 0:
                    grid_rets.append(c1 / c0 - 1.0)
            # cases: first nonzero forecast bar in each grid cell
            for start in range(0, n, H):
                for t in range(start, min(start + H, n)):
                    if fc[t] != 0:
                        if t + H < n and np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] > 0:
                            x = pp[t] if np.isfinite(pp[t]) else np.nan
                            coin_cases.append((close[t + H] / close[t] - 1.0, x,
                                               ts.iloc[t].strftime("%Y-%m-%d")))
                        break
        if len(grid_rets) == 0:
            continue
        mu = float(np.mean(grid_rets))
        for r, x, day in coin_cases:
            if np.isfinite(x):
                rows.append((r - mu, x, day))

    n_cases = len(rows)
    counts = {"cases across all coins and windows": int(n_cases)}

    if n_cases < MIN_CASES:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": {"name": sup_name, "value": None, "passed": None},
            "counts": counts,
            "decided_by": f"Only {n_cases} cases across all coins and windows, fewer than the plan's minimum of 150.",
            "reading": reading,
        }

    y = np.array([r[0] for r in rows], dtype=float)
    x = np.array([r[1] for r in rows], dtype=float)
    days = np.array([r[2] for r in rows])
    X = np.column_stack([np.ones(n_cases), x])
    XtX = X.T @ X
    beta = np.linalg.solve(XtX, X.T @ y)
    slope = float(beta[1])
    e = y - X @ beta
    bread = np.linalg.inv(XtX)
    uniq = np.unique(days)
    G = len(uniq)
    meat = np.zeros((2, 2))
    for g in uniq:
        m = days == g
        s = X[m].T @ e[m]
        meat += np.outer(s, s)
    K = 2
    corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - K)) if G > 1 else 1.0
    V = corr * bread @ meat @ bread
    se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else float("nan")
    t_stat = float(slope / se) if np.isfinite(se) and se > 0 else float("nan")
    counts["days the cases fall on"] = int(G)

    order = np.argsort(-x, kind="mergesort")
    k = int(np.ceil(n_cases / 3.0))
    top_mean = float(np.mean(y[order[:k]]))
    sup_pass = bool(top_mean > 0)
    counts["top-third cases"] = int(k)

    if np.isfinite(t_stat) and slope > 0 and t_stat >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope is positive with t >= 2 and the top-third mean excess return is above 0 (confirm rule)."
        else:
            status = "inconclusive"
            decided = "The slope is positive with t >= 2 but the top-third mean excess return is at or below 0 (inconclusive rule)."
    elif np.isfinite(t_stat) and slope < 0 and t_stat <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2 (reject rule)."
    else:
        status = "inconclusive"
        decided = "The slope's |t| is below 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": {"name": "slope t, cases clustered by day",
                                       "value": t_stat if np.isfinite(t_stat) else None},
                         "threshold": main_thr},
        "supporting_check": {"name": sup_name, "value": top_mean, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
