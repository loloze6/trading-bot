import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RV = "debug_info.components.rise_vol_units.last_history_value"
    NH = "debug_info.components.rise_near_high.last_history_value"

    # ---------- 1. Situation check: a one-day rise (long side) ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = d["close"].astype(float)
            ret1 = close / close.shift(1) - 1.0  # inside the window only
            rise = pd.Series(np.nan, index=d.index)
            if RV in d.columns:
                rise = pd.to_numeric(d[RV], errors="coerce")
            # where the component is not recorded, use the price's 1-day return (same sign)
            rise = rise.where(rise.notna(), ret1)
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            active = fc != 0
            situ = (rise > 0) & (fc > 0)
            n_active += int(active.sum())
            n_agree += int((active & situ).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "date-clustered slope of 5-bar excess forward return on forecast (forecast > 0 grid bars, pooled)"
    threshold = "confirm: slope > 0 with t >= 2 and mean excess > 0; reject: slope < 0 with t <= -2"
    reading = ("Situation = bars with a positive 1-day return (raw rise_vol_units > 0, price return where not recorded) "
               "with a positive forecast; grid = positions 0,5,10,... of each window with a full 5-bar forward return; "
               "the coin's mean 5-bar return = mean over all its grid bars in all windows; OLS with intercept and "
               "date-clustered errors (CR1 small-sample factor); the plan's 'fewer is inconclusive' minimum is reported "
               "as 'not observable' per the workflow rule.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars on a one-day rise, "
                           "so the config does not trade the plan's situation on its side."
                           if n_active > 0 else "The record has no bar with a non-zero forecast."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    coin_means = {}
    for coin, wins in bars.items():
        allret = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = d["close"].astype(float).values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                allret.append(r)
                coin_rows.append((ts.iloc[i].normalize(), fc[i], r))
        if len(allret) == 0:
            continue
        m = float(np.mean(allret))
        coin_means[coin] = m
        for dt, f, r in coin_rows:
            if np.isfinite(f) and f > 0:
                rows.append((coin, dt, float(f), r - m))

    n_cases = len(rows)
    dates = sorted(set(r[1] for r in rows))
    n_dates = len(dates)
    counts = {"grid bars with forecast > 0": n_cases, "distinct dates": n_dates}

    if n_cases == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": passed},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "mean 5-bar excess return on those grid bars", "value": None, "passed": None},
            "counts": counts,
            "decided_by": "No grid bar with forecast > 0: the minimum of 40 grid bars over 20 dates is not reached.",
            "reading": reading,
        }

    f = np.array([r[2] for r in rows])
    y = np.array([r[3] for r in rows])
    g = np.array([str(r[1]) for r in rows])
    mean_excess = float(np.mean(y))

    slope = None
    tstat = None
    X = np.column_stack([np.ones_like(f), f])
    N, K = X.shape
    try:
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        u = y - X @ beta
        meat = np.zeros((K, K))
        uniq = np.unique(g)
        for gg in uniq:
            idx = g == gg
            s = X[idx].T @ u[idx]
            meat += np.outer(s, s)
        G = len(uniq)
        if G > 1 and N > K:
            corr = (G / (G - 1.0)) * ((N - 1.0) / (N - K))
            V = corr * XtX_inv @ meat @ XtX_inv
            se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
            slope = float(beta[1])
            tstat = float(beta[1] / se) if np.isfinite(se) and se > 0 else None
        else:
            slope = float(beta[1])
    except np.linalg.LinAlgError:
        pass

    sup_pass = bool(mean_excess > 0)
    supporting = {"name": "mean 5-bar excess return on those grid bars", "value": mean_excess, "passed": sup_pass}
    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "slope t, errors clustered by date", "value": tstat} if tstat is not None else None),
            "threshold": threshold}

    if n_cases < 40 or n_dates < 20:
        status = "not observable"
        decided = (f"Minimum counts not reached: {n_cases} grid bars with forecast > 0 (need 40) "
                   f"over {n_dates} distinct dates (need 20).")
    elif tstat is None:
        status = "inconclusive"
        decided = "The slope's clustered t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tstat >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 and the mean excess return is above 0."
    elif slope < 0 and tstat <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2."
    elif slope > 0 and tstat >= 2 and not sup_pass:
        status = "inconclusive"
        decided = "The slope confirms (t >= 2) but the mean excess return is at or below 0."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
