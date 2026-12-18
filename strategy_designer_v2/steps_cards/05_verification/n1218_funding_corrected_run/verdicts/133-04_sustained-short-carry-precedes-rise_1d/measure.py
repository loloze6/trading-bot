import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    F_HIGH = 5.0
    MIN_CASES = 300
    MIN_HIGH = 50
    T_CONF = 2.0
    T_REJ = -2.0

    C7R = "debug_info.components.funding_7d.last_history_value"
    C90R = "debug_info.components.funding_90d.last_history_value"
    C7P = "debug_info.components.funding_7d.post_pipeline_value"
    C90P = "debug_info.components.funding_90d.post_pipeline_value"

    def standardise(raw, window=90, min_periods=22):
        # value(t) x 10 / mean |last `window` raw values, bar t left out|, capped -20..20
        vals = np.asarray(raw, dtype=float)
        out = np.full(len(vals), np.nan)
        for i in range(len(vals)):
            if not np.isfinite(vals[i]):
                continue
            past = vals[max(0, i - window):i]
            past = past[np.isfinite(past)]
            if len(past) < min_periods:
                out[i] = 0.0
                continue
            m = np.mean(np.abs(past))
            if m == 0:
                out[i] = 0.0
            else:
                out[i] = float(np.clip(vals[i] * 10.0 / m, -20.0, 20.0))
        return out

    def std_values(df, raw_col, post_col):
        n = len(df)
        if raw_col in df.columns:
            raw = pd.to_numeric(df[raw_col], errors="coerce").values
        else:
            raw = np.full(n, np.nan)
        rebuilt = standardise(raw)
        if post_col in df.columns:
            post = pd.to_numeric(df[post_col], errors="coerce").values.astype(float)
            out = np.where(np.isfinite(post), post, rebuilt)
        else:
            out = rebuilt
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    eps = 1e-9
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df.get("forecast"), errors="coerce").values.astype(float)
            fast = std_values(df, C7R, C7P)   # standardised (minus 7-day mean funding)
            slow = std_values(df, C90R, C90P)  # standardised (minus 90-day mean funding)
            # shortfall > 0  <=>  standardised 7-day funding below standardised 90-day funding
            shortfall = fast - slow
            active = np.isfinite(fc) & (fc != 0)
            for i in np.where(active)[0]:
                n_active += 1
                s = shortfall[i]
                if not np.isfinite(s):
                    continue
                if s > eps and fc[i] > 0:
                    n_agree += 1          # funding below usual -> long (rise)
                elif s < -eps and fc[i] < 0:
                    n_agree += 1          # funding above usual -> short (graded relation)
                elif abs(s) <= eps and abs(fc[i]) <= 1e-6:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    reading_sit = ("Situation read as the graded shortfall (standardised 7-day minus standardised 90-day funding, "
                   "from post_pipeline values, rebuilt from raw values where missing): long expected where funding "
                   "is below usual and, by the plan's 'grows with the shortfall', short where above")

    main_name = "slope of demeaned 5-day forward return on forecast (pooled grid cases)"
    thr = "confirm t >= +2 with supporting check passing; reject t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast have the forecast's sign equal to the "
                           "sign of the funding shortfall (7-day standardised funding vs its 90-day level) the plan's "
                           "Fidelity describes."),
            "reading": reading_sit + ".",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(df.get("forecast"), errors="coerce").values.astype(float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                coin_rows.append({
                    "coin": coin,
                    "day": ts.iloc[i].strftime("%Y-%m-%d"),
                    "ret": c1 / c0 - 1.0,
                    "f": fc[i],
                })
        if coin_rows:
            cdf = pd.DataFrame(coin_rows)
            coin_mean = cdf["ret"].mean()  # coin's mean 5-day return over all its windows (grid)
            cdf["xret"] = cdf["ret"] - coin_mean
            rows.append(cdf)

    if rows:
        allc = pd.concat(rows, ignore_index=True)
    else:
        allc = pd.DataFrame(columns=["coin", "day", "ret", "f", "xret"])
    cases = allc[np.isfinite(allc["f"].astype(float)) & np.isfinite(allc["xret"].astype(float))].copy()
    n_cases = int(len(cases))
    high = cases[cases["f"] >= F_HIGH]
    n_high = int(len(high))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    # slope with day-clustered t
    slope = None
    tstat = None
    if n_cases >= 3 and cases["f"].astype(float).std() > 0:
        x = cases["f"].values.astype(float)
        y = cases["xret"].values.astype(float)
        X = np.column_stack([np.ones(len(x)), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ (X.T @ y)
        u = y - X @ beta
        meat = np.zeros((2, 2))
        groups = cases["day"].values
        G = 0
        for g in pd.unique(groups):
            m = groups == g
            s = X[m].T @ u[m]
            meat += np.outer(s, s)
            G += 1
        N, K = len(y), 2
        corr = (G / (G - 1.0)) * ((N - 1.0) / (N - K)) if G > 1 else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        tstat = float(beta[1] / se) if np.isfinite(se) and se > 0 else None

    sup_val = float(high["xret"].mean()) if n_high > 0 else None
    sup_pass = (sup_val > 0) if sup_val is not None else None

    counts = {
        "grid cases with a recorded forecast": n_cases,
        "grid cases with forecast >= +5": n_high,
        "days of the grid cases": n_days,
    }

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_cases} grid cases with a recorded forecast, below the plan's minimum of 300."
    elif n_high < MIN_HIGH:
        status = "not observable"
        decided = f"Only {n_high} grid cases with forecast >= +5, below the plan's minimum of 50."
    elif tstat is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in the forecast), so neither rule is met."
    elif tstat >= T_CONF and sup_pass:
        status = "confirmed"
        decided = "The slope's t is >= +2 and the mean demeaned return on forecast >= +5 cases is above 0 (confirm rule)."
    elif tstat <= T_REJ:
        status = "rejected"
        decided = "The slope's t is <= -2 (reject rule)."
    elif tstat >= T_CONF:
        status = "inconclusive"
        decided = "The slope's t is >= +2 but the supporting check fails (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and +2 (inconclusive rule)."

    reading = (reading_sit + "; grid cases are rows 0,5,10,... of each window with close[t+5] in the same window, "
               "the coin's mean 5-day return is the mean over its grid cases in all windows, the slope is OLS with "
               "intercept on the forecast and its t uses standard errors clustered by UTC day, and an unmet minimum "
               "count gives 'not observable'.")

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if tstat is None else {"name": "day-clustered t of the slope", "value": tstat},
            "threshold": thr,
        },
        "supporting_check": {
            "name": "mean demeaned 5-day return on cases with forecast >= +5 above 0",
            "value": sup_val,
            "passed": None if sup_pass is None else bool(sup_pass),
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
