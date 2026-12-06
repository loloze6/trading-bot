import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    FC = "forecast"
    RAW = "debug_info.components.range_multiple.last_history_value"

    # ---------- 1. Situation check: down day (close < prior close), long side ----------
    n_active = 0
    n_agree = 0
    n_undetermined = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(d[FC], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(d["close"], errors="coerce").values
            high = pd.to_numeric(d["high"], errors="coerce").values
            low = pd.to_numeric(d["low"], errors="coerce").values
            raw = (pd.to_numeric(d[RAW], errors="coerce").values
                   if RAW in d.columns else np.full(len(d), np.nan))
            prev_close = np.concatenate([[np.nan], close[:-1]])
            for i in range(len(d)):
                if fc[i] == 0:
                    continue
                if i == 0 or not np.isfinite(prev_close[i]) or not np.isfinite(close[i]):
                    # prior close lies outside the recorded window: cannot be determined
                    n_undetermined += 1
                    continue
                n_active += 1
                down_day = close[i] < prev_close[i]
                # the graded measure (range multiple) must be recorded and be a width (>= 0)
                rng_ok = np.isfinite(raw[i]) and raw[i] >= 0 and np.isfinite(high[i]) and np.isfinite(low[i])
                if down_day and rng_ok and fc[i] > 0:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    base_reading = ("Situation = bar closing below the prior close with the range multiple recorded, side long "
                    "(forecast > 0); active bars on a window's first row are left out of the check since their "
                    "prior close is not in the window; cases are all grid bars with forecast > 0 (no extra regime "
                    "filter, as the criterion states); the coin's mean 3-bar return is taken over the "
                    "non-overlapping grid of all its windows; the slope's t uses cluster-robust (by UTC day) "
                    "standard errors with the G/(G-1) correction.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active)},
            "decided_by": ("Fewer than 90% of the active bars are down days (close below prior close) with a long "
                           "forecast: the config's forecast does not follow the plan's situation and side."),
            "reading": base_reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_grid_returns = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d[FC], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for i in range(0, n - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_grid_returns.append(r)
                if np.isfinite(fc[i]) and fc[i] > 0:
                    coin_cases.append((ts.iloc[i].floor("D"), float(fc[i]), r))
        if len(coin_grid_returns) == 0:
            continue
        mu = float(np.mean(coin_grid_returns))
        for day, f, r in coin_cases:
            rows.append({"day": day, "f": f, "ex": r - mu, "coin": coin})

    cases = pd.DataFrame(rows, columns=["day", "f", "ex", "coin"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    slope = None
    t_slope = None
    if n_cases >= 3 and cases["f"].nunique() >= 2:
        X = np.column_stack([np.ones(n_cases), cases["f"].values])
        y = cases["ex"].values
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        e = y - X @ beta
        meat = np.zeros((2, 2))
        G = 0
        for _, idx in cases.groupby("day").indices.items():
            s = X[idx].T @ e[idx]
            meat += np.outer(s, s)
            G += 1
        if G > 1:
            V = XtX_inv @ meat @ XtX_inv * (G / (G - 1.0))
            se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
            slope = float(beta[1])
            t_slope = float(slope / se) if np.isfinite(se) and se > 0 else None
        else:
            slope = float(beta[1])

    wmean = None
    if n_cases > 0 and cases["f"].sum() > 0:
        wmean = float((cases["ex"] * cases["f"]).sum() / cases["f"].sum())
    support_pass = None if wmean is None else bool(wmean > 0)

    counts = {"distinct days with a case": n_days, "cases": n_cases}

    if n_days < 30:
        status = "not observable"
        decided = f"Only {n_days} distinct days with a case, under the plan's minimum of 30."
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (forecast without variation or no day clusters)."
    elif t_slope >= 2 and support_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the forecast-weighted mean excess 3-day return is above 0."
    elif t_slope <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "A confirming slope t but a weighted mean excess return at or below 0."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": "OLS slope of excess 3-day return on forecast (forecast > 0, non-overlapping 3-bar grid)",
            "value": slope,
            "statistic": (None if t_slope is None else
                          {"name": "slope t, cases of the same day clustered", "value": t_slope}),
            "threshold": "confirm if t >= 2 (with weighted mean excess > 0); reject if t <= -2; at least 30 distinct days",
        },
        "supporting_check": {
            "name": "forecast-weighted mean excess 3-day return > 0",
            "value": wmean,
            "passed": support_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": base_reading,
    }
