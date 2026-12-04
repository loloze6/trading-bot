import numpy as np
import pandas as pd


def _clustered_ols(y, X, groups):
    """OLS with standard errors clustered by group, using the Stata small-sample correction.
    Returns (beta, se), or (None, None) if the fit cannot be made."""
    y = np.asarray(y, dtype=float)
    X = np.asarray(X, dtype=float)
    n, k = X.shape
    if n <= k:
        return None, None
    XtX = X.T @ X
    try:
        XtX_inv = np.linalg.inv(XtX)
    except np.linalg.LinAlgError:
        return None, None
    beta = XtX_inv @ (X.T @ y)
    u = y - X @ beta
    g = pd.Series(np.asarray(groups))
    codes, uniq = pd.factorize(g)
    G = len(uniq)
    if G < 2:
        return beta, None
    # Sum of X_g' u_g within each cluster.
    scores = X * u[:, None]
    S = np.zeros((G, k))
    np.add.at(S, codes, scores)
    meat = S.T @ S
    V = XtX_inv @ meat @ XtX_inv
    V *= (G / (G - 1.0)) * ((n - 1.0) / (n - k))
    se = np.sqrt(np.clip(np.diag(V), 0, None))
    return beta, se


def measure(bars):
    H = 5
    MIN_CASES = 60
    LHV = "debug_info.components.below_age.last_history_value"

    # ---------- 1. Situation check ----------
    # The situation is a close below its 200-day SMA (raw MovingAverageAgeComponent value -n < 0).
    # The expected side is long (forecast > 0).
    active_total = 0
    active_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            act = fc.notna() & (fc != 0)
            if LHV in df.columns:
                raw = pd.to_numeric(df[LHV], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            situ = raw.notna() & (raw < 0)
            agree = act & situ & (fc > 0)
            active_total += int(act.sum())
            active_agree += int(agree.sum())
    agreement = (active_agree / active_total) if active_total > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "slope of 5-bar forward excess return (minus holding) on forecast, in-regime bars, non-overlapping grid"
    main_thr = "confirm: slope > 0 with day-clustered t >= 2 on >= 60 cases; reject: slope < 0 with t <= -2 on >= 60 cases"
    reading = ("Situation = raw below_age value < 0 (close below its 200-day SMA) with forecast > 0, and missing raw "
               "values count as disagreement; in-regime = regime_trend 'falling' and regime_agitation 'agitated' on grid "
               "bars 0,5,10,... of each window, with all coins pooled and in-regime bars with forecast 0 kept; the "
               "regression has an intercept, and the clustered-by-day t uses the Stata G/(G-1)*(N-1)/(N-K) correction; "
               "holding is each coin's mean non-overlapping 5-bar return over all its windows; depth is "
               "100*(max of the last 90 closes inside the window, including the bar, minus close)/that max, left "
               "missing (so the row is dropped from the supporting regression) when fewer than 90 closes exist in "
               "the window.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": active_total},
            "decided_by": ("Fewer than 90% of bars with a nonzero forecast are long bars where the close has stayed "
                           "below its 200-day SMA (raw below_age < 0), as the Fidelity's situation requires."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        # The holding return is the coin's mean non-overlapping 5-bar return over all its windows.
        all_rets = []
        per_window = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            n = len(df)
            grid = np.arange(0, n, H)
            grid = grid[grid + H < n]
            fwd = close[grid + H] / close[grid] - 1.0
            all_rets.extend([r for r in fwd if np.isfinite(r)])
            per_window.append((df, close, grid, fwd))
        if len(all_rets) == 0:
            continue
        hold = float(np.mean(all_rets))
        for df, close, grid, fwd in per_window:
            cs = pd.Series(close)
            hi90 = cs.rolling(90, min_periods=90).max().to_numpy()
            depth = 100.0 * (hi90 - close) / hi90
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            day = ts.dt.floor("D").astype(str).to_numpy()
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy()
            rt = df["regime_trend"].astype(str).to_numpy()
            ra = df["regime_agitation"].astype(str).to_numpy()
            for i, t in enumerate(grid):
                if rt[t] != "falling" or ra[t] != "agitated":
                    continue
                r = fwd[i]
                if not np.isfinite(r) or not np.isfinite(fc[t]):
                    continue
                rows.append({"coin": coin, "day": day[t], "excess": r - hold,
                             "forecast": fc[t], "depth": depth[t]})

    d = pd.DataFrame(rows, columns=["coin", "day", "excess", "forecast", "depth"])
    n_cases = int(len(d))

    slope = t_main = None
    if n_cases >= 3:
        X = np.column_stack([np.ones(n_cases), d["forecast"].to_numpy()])
        b, se = _clustered_ols(d["excess"].to_numpy(), X, d["day"].to_numpy())
        if b is not None:
            slope = float(b[1])
            if se is not None and se[1] > 0:
                t_main = float(b[1] / se[1])

    ds = d.dropna(subset=["depth"])
    n_sup = int(len(ds))
    coef_s = t_s = None
    if n_sup >= 4:
        Xs = np.column_stack([np.ones(n_sup), ds["forecast"].to_numpy(), ds["depth"].to_numpy()])
        bs, ses = _clustered_ols(ds["excess"].to_numpy(), Xs, ds["day"].to_numpy())
        if bs is not None:
            coef_s = float(bs[1])
            if ses is not None and ses[1] > 0:
                t_s = float(bs[1] / ses[1])
    sup_passed = bool(coef_s is not None and t_s is not None and coef_s > 0 and t_s >= 2)

    counts = {
        "non-overlapping in-regime cases": n_cases,
        "in-regime days": int(d["day"].nunique()) if n_cases else 0,
        "supporting-check cases (depth available)": n_sup,
    }

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Fewer than 60 non-overlapping in-regime cases ({n_cases})."
    elif slope is None or t_main is None:
        status = "inconclusive"
        decided = "The main slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and t_main >= 2:
        if sup_passed:
            status = "confirmed"
            decided = ("The main slope is positive with t >= 2 on at least 60 cases, and the depth-controlled "
                       "forecast coefficient stays positive with t >= 2.")
        else:
            status = "inconclusive"
            decided = ("The main slope is positive with t >= 2, but the depth-controlled forecast coefficient fails "
                       "the check (it is not positive with t >= 2).")
    elif slope < 0 and t_main <= -2:
        status = "rejected"
        decided = "The main slope is negative with t <= -2 on at least 60 cases."
    else:
        status = "inconclusive"
        decided = "The main t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "OLS t, errors clustered by day", "value": t_main} if t_main is not None else None),
            "threshold": main_thr,
        },
        "supporting_check": {
            "name": "forecast coefficient with 90-day depth control (positive, t >= 2)",
            "value": t_s,
            "passed": sup_passed if t_s is not None else (False if n_cases >= MIN_CASES else None),
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
