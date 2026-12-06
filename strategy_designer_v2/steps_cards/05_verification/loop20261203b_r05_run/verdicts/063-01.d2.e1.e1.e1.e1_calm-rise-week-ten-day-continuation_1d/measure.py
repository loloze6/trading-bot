import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    MIN_CASES = 30
    RAW = "debug_info.components.scaled_5d_move.last_history_value"

    # ---------- 1. Situation check: the forecast's sign must follow the sign of the swing-scaled 5-day move ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").astype(float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").astype(float)
            # Fallback for a missing raw value: the 5-day return has the same sign as the swing-scaled move.
            ret5 = close / close.shift(5) - 1.0
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce").astype(float)
                sit = raw.where(raw.notna(), ret5)
            else:
                sit = ret5
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            ok = active & sit.notna() & (np.sign(sit) == np.sign(fc)) & (sit != 0)
            n_agree += int(ok.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of 10-bar forward return minus coin's mean 10-bar return on the forecast, in-regime grid bars"
    threshold = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; at least 30 cases"
    reading = ("Situation = sign of the raw scaled_5d_move (5-day return sign from closes where it is missing) "
               "matching the forecast's sign on every nonzero-forecast bar; regime = regime_trend 'rising' and "
               "regime_agitation 'calm'; normal drift = mean 10-bar return on each coin's non-overlapping grid over "
               "all its windows; regression with an intercept, clustered-by-UTC-day standard errors with the "
               "CR1 small-sample factor; the count of 30 is the number of in-regime grid cases with a forward return.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("The forecast's sign does not follow the sign of the swing-scaled 5-day move (rise -> long, "
                           "fall -> short) on at least 90 % of active bars, as the Fidelity's situation and outcome require."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        all_fwd = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").astype(float).values
            fc = pd.to_numeric(d["forecast"], errors="coerce").astype(float).values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            tr = d["regime_trend"].astype(str).values
            ag = d["regime_agitation"].astype(str).values
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_fwd.append(r)
                if tr[i] == "rising" and ag[i] == "calm" and np.isfinite(fc[i]) and fc[i] != 0:
                    coin_rows.append((fc[i], r, ts.iloc[i].normalize()))
        if len(all_fwd) == 0:
            continue
        drift = float(np.mean(all_fwd))
        for f, r, day in coin_rows:
            rows.append((f, r - drift, day))

    n_cases = len(rows)
    n_days = len(set(r[2] for r in rows)) if rows else 0
    counts = {"in-regime grid cases": n_cases, "days": n_days}

    if n_cases < MIN_CASES:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": f"Fewer than 30 in-regime grid cases ({n_cases}), the plan's minimum count.",
            "reading": reading,
        }

    x = np.array([r[0] for r in rows], dtype=float)
    y = np.array([r[1] for r in rows], dtype=float)
    days = np.array([r[2] for r in rows])
    X = np.column_stack([np.ones(n_cases), x])
    XtX = X.T @ X
    try:
        XtX_inv = np.linalg.inv(XtX)
    except np.linalg.LinAlgError:
        XtX_inv = None

    slope = None
    t = None
    if XtX_inv is not None:
        beta = XtX_inv @ (X.T @ y)
        resid = y - X @ beta
        slope = float(beta[1])
        G = n_days
        K = 2
        meat = np.zeros((K, K))
        for g in pd.unique(days):
            m = days == g
            s = X[m].T @ resid[m]
            meat += np.outer(s, s)
        if G > 1 and n_cases > K:
            corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - K))
            V = corr * XtX_inv @ meat @ XtX_inv
            se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else 0.0
            if se > 0:
                t = slope / se

    if t is not None and slope > 0 and t >= 2:
        status = "confirmed"
        decided = f"Slope positive with clustered t = {t:.2f} >= 2 on {n_cases} cases (confirm rule)."
    elif t is not None and slope < 0 and t <= -2:
        status = "rejected"
        decided = f"Slope negative with clustered t = {t:.2f} <= -2 on {n_cases} cases (reject rule)."
    else:
        status = "inconclusive"
        decided = ("Slope with |t| < 2 (or t not computable) on "
                   f"{n_cases} cases (inconclusive rule).")

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "slope t, clustered by day", "value": float(t)} if t is not None else None),
            "threshold": threshold,
        },
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
