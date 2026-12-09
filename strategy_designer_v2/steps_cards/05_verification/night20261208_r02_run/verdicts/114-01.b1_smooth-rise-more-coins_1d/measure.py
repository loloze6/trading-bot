import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.smooth_rise.last_history_value"
    H = 14
    LOOKBACK = 28

    # ---------- 1. Situation check ----------
    # Situation (Fidelity): a coin that has risen over the past 28 days (raw value
    # = 28-day return x efficiency > 0, short side clipped to zero); expected side: long.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            ret28 = close / close.shift(LOOKBACK) - 1.0  # inside the window only
            active = fc.notna() & (fc != 0)
            for i in np.where(active.values)[0]:
                r = raw.iloc[i]
                p = ret28.iloc[i]
                if pd.isna(r) and pd.isna(p):
                    continue  # situation cannot be determined on this bar
                n_active += 1
                situ = True
                if not pd.isna(r):
                    situ = situ and (r > 0)
                if not pd.isna(p):
                    situ = situ and (p > 0)
                if situ and fc.iloc[i] > 0:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "cluster-by-date OLS slope t of 14-bar excess return on forecast"
    threshold = "confirm if t >= 2 and top-minus-bottom third > 0; reject if t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None,
                             "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of bars with a nonzero forecast are long bars after a "
                           "28-day rise with positive raw efficiency-weighted return, as the Fidelity requires."),
            "reading": "Situation taken as raw component value > 0 and, where 28 prior bars exist in the window, 28-day close return > 0; side long.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for i in range(0, len(df) - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                coin_rows.append({"coin": coin, "fwd": c1 / c0 - 1.0,
                                  "forecast": fc[i], "date": ts.iloc[i].floor("D")})
        if not coin_rows:
            continue
        cdf = pd.DataFrame(coin_rows)
        mean_coin = cdf["fwd"].mean()  # holding the coin: mean over all its windows
        cdf["excess"] = cdf["fwd"] - mean_coin
        rows.append(cdf)

    if rows:
        cases = pd.concat(rows, ignore_index=True)
        cases = cases[np.isfinite(cases["forecast"]) & np.isfinite(cases["excess"])]
    else:
        cases = pd.DataFrame(columns=["coin", "fwd", "forecast", "date", "excess"])

    pos = cases[cases["forecast"] > 0]
    n_pos = int(len(pos))
    n_pos_dates = int(pos["date"].nunique()) if n_pos else 0
    counts = {
        "cases": int(len(cases)),
        "cases with a forecast above 0": n_pos,
        "distinct dates of cases with a forecast above 0": n_pos_dates,
    }

    # Main measure: OLS slope with date-clustered SE
    slope, tstat = None, None
    if len(cases) >= 3 and cases["forecast"].nunique() > 1:
        x = cases["forecast"].values.astype(float)
        y = cases["excess"].values.astype(float)
        X = np.column_stack([np.ones_like(x), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ (X.T @ y)
        u = y - X @ beta
        groups = cases["date"].values
        meat = np.zeros((2, 2))
        G = 0
        for g in pd.unique(groups):
            m = groups == g
            s = X[m].T @ u[m]
            meat += np.outer(s, s)
            G += 1
        N, K = len(y), 2
        corr = (G / (G - 1)) * ((N - 1) / (N - K)) if G > 1 and N > K else 1.0
        V = XtX_inv @ meat @ XtX_inv * corr
        se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        tstat = float(beta[1] / se) if np.isfinite(se) and se > 0 else None

    # Supporting check: top third minus bottom third among forecast > 0
    sup_val, sup_pass = None, None
    k = n_pos // 3
    if k >= 1:
        srt = pos.sort_values("forecast", kind="mergesort")
        bottom = srt["excess"].iloc[:k].mean()
        top = srt["excess"].iloc[-k:].mean()
        sup_val = float(top - bottom)
        sup_pass = bool(sup_val > 0)

    if n_pos < 300 or n_pos_dates < 100:
        status = "not observable"
        decided = (f"The plan's minimum of 300 cases with a forecast above 0 on at least 100 distinct "
                   f"dates is not reached ({n_pos} cases, {n_pos_dates} dates).")
    elif tstat is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tstat >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the top third's mean excess return exceeds the bottom third's."
    elif tstat <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif tstat >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check (top minus bottom third > 0) fails."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement),
                            "passed": bool(passed)},
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": None if tstat is None else
                         {"name": "slope t, SE clustered by date", "value": tstat},
                         "threshold": threshold},
        "supporting_check": {"name": "top-third minus bottom-third mean excess 14-bar return (forecast > 0)",
                             "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": ("Cases are grid bars 0,14,28,... of each window with a full 14-bar forward return in the window, "
                    "the coin's mean is the mean of those grid returns over all its windows, same-date grouping is a "
                    "date-clustered (CR1) OLS standard error, thirds are the floor(n/3) lowest and highest forecasts, "
                    "and the plan's 'inconclusive' for too few cases is reported as 'not observable'."),
    }
