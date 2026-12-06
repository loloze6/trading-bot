import numpy as np
import pandas as pd

COMP = "debug_info.components.pullback_volume_fade.last_history_value"
H = 5
PERIOD = 10


def _cluster_slope_t(x, y, groups):
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    n = len(x)
    X = np.column_stack([np.ones(n), x])
    XtX = X.T @ X
    try:
        XtX_inv = np.linalg.inv(XtX)
    except np.linalg.LinAlgError:
        return None, None, 0
    beta = XtX_inv @ (X.T @ y)
    resid = y - X @ beta
    g = pd.Series(range(n)).groupby(np.asarray(groups)).apply(list)
    G = len(g)
    meat = np.zeros((2, 2))
    for idx in g:
        idx = np.asarray(idx)
        s = X[idx].T @ resid[idx]
        meat += np.outer(s, s)
    k = 2
    if G < 2 or n <= k:
        return float(beta[1]), None, G
    corr = (G / (G - 1.0)) * ((n - 1.0) / (n - k))
    V = corr * XtX_inv @ meat @ XtX_inv
    se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
    t = float(beta[1] / se) if se and np.isfinite(se) and se > 0 else None
    return float(beta[1]), t, G


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = pd.to_numeric(df[COMP], errors="coerce") if COMP in df.columns else pd.Series(np.nan, index=df.index)
            high = pd.to_numeric(df["high"], errors="coerce")
            prev_max = high.shift(1).rolling(PERIOD - 1, min_periods=PERIOD - 1).max()
            # a pullback bar: raw component recorded and nonzero (not a new-high bar)
            pull_raw = raw.notna() & (raw != 0)
            # price check where computable inside the window: bar does not make the 10-day high
            price_ok = prev_max.isna() | (high < prev_max)
            situation = pull_raw & price_ok
            active = fc.notna() & (fc != 0)
            agree = active & situation & (fc > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "slope of excess 5-bar return on forecast (rising calm grid cases, forecast > 0)"
    thr = "slope t >= 2 (with forecast-weighted mean excess > 0) confirms; t <= -2 rejects"
    reading = ("Situation = bars whose raw component is recorded and nonzero and whose high is below the prior 9 bars' max "
               "(price check only where 9 prior in-window bars exist), side long = forecast > 0; grid = rows 0,5,10,... of each "
               "window with close 5 rows later in the same window; coin mean = mean of all its grid 5-bar returns over all windows; "
               "slope by OLS with intercept, t with standard errors clustered by UTC calendar day (CR1 correction); "
               "minimum read as not observable when cases < 40 or distinct days < 30.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"grid cases with a positive forecast": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of the active bars are pullback bars (nonzero raw component, below the 10-day high) "
                           "with a long forecast: the config's forecast does not follow the plan's situation and side."
                           if agreement is not None else "No active bar: the forecast is never nonzero."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    cases = []
    for coin, wins in bars.items():
        all_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                if rt[i] == "rising" and ra[i] == "calm" and np.isfinite(fc[i]) and fc[i] > 0:
                    coin_cases.append((r, float(fc[i]), ts.iloc[i].floor("D")))
        if not all_rets:
            continue
        mu = float(np.mean(all_rets))
        for r, f, d in coin_cases:
            cases.append((r - mu, f, d))

    n_cases = len(cases)
    days = sorted(set(c[2] for c in cases))
    n_days = len(days)
    counts = {"grid cases with a positive forecast": n_cases, "distinct days": n_days}

    if n_cases > 0:
        ex = np.array([c[0] for c in cases])
        f = np.array([c[1] for c in cases])
        wmean = float(np.sum(ex * f) / np.sum(f)) if np.sum(f) > 0 else None
    else:
        ex = f = None
        wmean = None

    if n_cases < 40 or n_days < 30:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": {"name": "forecast-weighted mean excess 5-bar return > 0", "value": wmean,
                                 "passed": (wmean > 0) if wmean is not None else None},
            "counts": counts,
            "decided_by": f"The plan's minimum of 40 grid cases with a positive forecast on 30 distinct days is not reached ({n_cases} cases, {n_days} days).",
            "reading": reading,
        }

    day_keys = [str(c[2]) for c in cases]
    slope, t, _ = _cluster_slope_t(f, ex, day_keys)
    sup_pass = wmean is not None and wmean > 0

    if t is not None and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's day-clustered t is 2 or more and the forecast-weighted mean excess return is above 0."
    elif t is not None and t <= -2:
        status = "rejected"
        decided = "The slope's day-clustered t is -2 or less."
    elif t is not None and t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the forecast-weighted mean excess return is 0 or less."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2." if t is not None else "The slope's t could not be computed."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": {"name": "OLS slope t, clustered by day", "value": t} if t is not None else None,
                         "threshold": thr},
        "supporting_check": {"name": "forecast-weighted mean excess 5-bar return > 0", "value": wmean, "passed": bool(sup_pass)},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
