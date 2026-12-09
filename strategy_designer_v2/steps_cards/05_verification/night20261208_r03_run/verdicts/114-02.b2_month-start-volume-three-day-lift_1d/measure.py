import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    RATIO = "debug_info.components.wd_vol.last_history_value"
    ALLOC = "postRebalance_current_allocation"

    # ---------- 1. Situation check: 1st-of-month bar, long side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            ts = pd.to_datetime(df["timestamp"], utc=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            is_first = (ts.dt.day == 1).values
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & is_first & (fc > 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "slope of 3-day excess return on the same-weekday volume ratio, first-of-month bars"
    thr = "slope t >= 2 confirms (with positive check); t <= -2 rejects; else inconclusive"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"first-of-month cases": None, "distinct dates": None},
            "decided_by": ("No active bars: the config never takes the plan's long on the 1st of the month."
                           if agreement is None else
                           "Fewer than 90% of the bars with a non-zero forecast are 1st-of-month bars with a long forecast, as the Fidelity's situation and side require."),
            "reading": "The situation is a bar whose UTC timestamp falls on the 1st day of a month, and the expected side is long.",
        }

    # ---------- 2. Cases ----------
    rows = []
    for coin, wins in bars.items():
        # coin's mean 3-day return over all its windows (non-overlapping grid 0, 3, 6, ...)
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            n = len(close)
            for i in range(0, n - H, H):
                c0, c1 = close[i], close[i + H]
                if np.isfinite(c0) and np.isfinite(c1) and c0 > 0:
                    grid_rets.append(c1 / c0 - 1.0)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            ratio = (pd.to_numeric(df[RATIO], errors="coerce").values
                     if RATIO in df.columns else np.full(n, np.nan))
            alloc = (pd.to_numeric(df[ALLOC], errors="coerce").values
                     if ALLOC in df.columns else np.full(n, np.nan))
            first = (ts.dt.day == 1).values
            for i in np.where(first)[0]:
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1) and c0 > 0):
                    continue
                if not np.isfinite(ratio[i]):
                    continue
                coin_cases.append({
                    "coin": coin,
                    "date": ts.iloc[i].normalize(),
                    "ret": c1 / c0 - 1.0,
                    "ratio": float(ratio[i]),
                    "alloc": float(alloc[i]) if np.isfinite(alloc[i]) else np.nan,
                })
        if len(grid_rets) == 0:
            continue
        mu = float(np.mean(grid_rets))
        for c in coin_cases:
            c["excess"] = c["ret"] - mu
            rows.append(c)

    n_cases = len(rows)
    n_dates = len(set(r["date"] for r in rows)) if rows else 0
    counts = {"first-of-month cases": int(n_cases), "distinct dates": int(n_dates)}
    reading = ("Cases are every 1st-of-month bar (UTC date) with a recorded wd_vol ratio and a close 3 bars later in the "
               "same window (they never overlap, so no grid is applied); the coin's mean 3-day return is taken on the "
               "non-overlapping 0,3,6,... grid of all its windows; the slope comes from OLS with intercept and "
               "date-clustered (CR1) standard errors; the check is sum(allocation x excess)/sum(allocation) on those bars.")

    # ---------- 3. Regression with date-clustered SE ----------
    slope = None
    t_slope = None
    if n_cases >= 3 and n_dates >= 2:
        d = pd.DataFrame(rows)
        y = d["excess"].values.astype(float)
        X = np.column_stack([np.ones(len(d)), d["ratio"].values.astype(float)])
        XtX = X.T @ X
        if np.linalg.matrix_rank(XtX) == 2:
            XtX_inv = np.linalg.inv(XtX)
            beta = XtX_inv @ (X.T @ y)
            resid = y - X @ beta
            meat = np.zeros((2, 2))
            for _, idx in d.groupby("date").indices.items():
                s = X[idx].T @ resid[idx]
                meat += np.outer(s, s)
            G = n_dates
            N, K = len(y), 2
            corr = (G / (G - 1.0)) * ((N - 1.0) / (N - K)) if N > K else 1.0
            V = corr * XtX_inv @ meat @ XtX_inv
            se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
            slope = float(beta[1])
            t_slope = float(slope / se) if np.isfinite(se) and se > 0 else None

    # ---------- 4. Supporting check ----------
    check_val = None
    check_pass = None
    if rows:
        a = np.array([r["alloc"] for r in rows], dtype=float)
        x = np.array([r["excess"] for r in rows], dtype=float)
        m = np.isfinite(a) & np.isfinite(x)
        if m.any():
            sa = a[m].sum()
            if sa != 0:
                check_val = float((a[m] * x[m]).sum() / sa)
                check_pass = bool(check_val > 0)
            else:
                check_pass = False

    main = {
        "name": main_name,
        "value": slope,
        "statistic": None if t_slope is None else {"name": "date-clustered OLS slope t", "value": t_slope},
        "threshold": thr,
    }
    supp = {"name": "position-weighted mean excess 3-day return", "value": check_val, "passed": check_pass}
    sit = {"agreement": float(agreement), "passed": True}

    # ---------- 5. Decision ----------
    if n_cases < 300 or n_dates < 60:
        status = "not observable"
        decided = ("Minimum counts not reached: %d first-of-month cases (need 300) over %d distinct dates (need 60)."
                   % (n_cases, n_dates))
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_slope >= 2:
        if check_pass:
            status = "confirmed"
            decided = "Confirm rule met: the slope's t is 2 or more and the position-weighted mean excess return is positive."
        else:
            status = "inconclusive"
            decided = "Inconclusive rule: the slope's t is 2 or more but the supporting check is not positive."
    elif t_slope <= -2:
        status = "rejected"
        decided = "Reject rule met: the slope's t is -2 or less."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: the slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
