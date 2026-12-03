import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    RAW = "debug_info.components.week_rise_in_swings.last_history_value"

    # ---------- 1. Situation check: active bars must be bars of a positive swing-scaled 5-day rise, long ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            ret5 = close / close.shift(5) - 1.0
            sd30 = close.pct_change().rolling(30, min_periods=30).std(ddof=1)
            recomputed = ret5 / (sd30 * np.sqrt(5.0))
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
                raw = raw.where(raw.notna(), recomputed)
            else:
                raw = recomputed
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            active = fc.notna() & (fc != 0)
            agree = active & (fc > 0) & (raw > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.90)

    main_name = "clustered-by-day t of the slope of drift-adjusted next-10-day return on the forecast"
    threshold = "confirm if t >= 2 (with mean > 0 and >= 30 cases); reject if t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"positive-forecast grid cases": None},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are bars with a positive swing-scaled "
                          "5-day rise held long, as the plan's situation and side require.",
            "reading": "Situation taken as a raw swing-scaled 5-day return above 0 (recorded value, else recomputed "
                       "from closes), on the long side; the regime is not part of this check.",
        }

    # ---------- 2. Criterion ----------
    # Coin drift: mean 10-bar return on the non-overlapping grid of all its windows.
    grid_rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            n = len(d)
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                grid_rows.append({
                    "coin": coin,
                    "fwd": c1 / c0 - 1.0,
                    "fc": fc[i],
                    "trend": d["regime_trend"].iloc[i],
                    "agit": d["regime_agitation"].iloc[i],
                    "day": ts.iloc[i].floor("D"),
                })

    g = pd.DataFrame(grid_rows)
    if len(g) == 0:
        cases = g
    else:
        drift = g.groupby("coin")["fwd"].mean()
        g["y"] = g["fwd"] - g["coin"].map(drift)
        cases = g[(g["trend"] == "rising") & (g["agit"] == "calm") & g["fc"].notna() & (g["fc"] > 0)
                  & g["y"].notna()].copy()

    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    slope = None
    t = None
    mean_y = None
    if n_cases >= 3:
        x = cases["fc"].values.astype(float)
        y = cases["y"].values.astype(float)
        mean_y = float(np.mean(y))
        X = np.column_stack([np.ones(n_cases), x])
        XtX = X.T @ X
        if np.linalg.matrix_rank(XtX) == 2:
            bread = np.linalg.inv(XtX)
            beta = bread @ X.T @ y
            e = y - X @ beta
            meat = np.zeros((2, 2))
            G = 0
            for _, idx in cases.reset_index(drop=True).groupby("day").indices.items():
                s = X[idx].T @ e[idx]
                meat += np.outer(s, s)
                G += 1
            if G > 1:
                corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - 2.0))
                V = corr * bread @ meat @ bread
                se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
                slope = float(beta[1])
                t = float(beta[1] / se) if np.isfinite(se) and se > 0 else None
            else:
                slope = float(beta[1])
    elif n_cases > 0:
        mean_y = float(cases["y"].mean())

    sup_pass = None if mean_y is None else bool(mean_y > 0)

    if n_cases < 30:
        status = "not observable"
        decided = f"Minimum not reached: {n_cases} positive-forecast grid cases, fewer than the plan's 30."
    elif t is None or not np.isfinite(t):
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more, the mean drift-adjusted return is above 0, with at least 30 cases."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: larger swing-scaled rises are followed by smaller excess rises."
    elif t >= 2:
        status = "inconclusive"
        decided = "A confirming slope t with a mean drift-adjusted return not above 0."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": {
            "name": main_name,
            "value": t,
            "statistic": None if t is None else {"name": "OLS slope t, standard errors clustered by day", "value": t},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean drift-adjusted 10-day return of positive-forecast cases above 0",
            "value": mean_y,
            "passed": sup_pass,
        },
        "counts": {"positive-forecast grid cases": n_cases, "days": n_days},
        "decided_by": decided,
        "reading": "Grid bars at positions 0,10,20,... of each window with a full 10-bar forward return; the coin's mean "
                   "10-day return is the mean over that grid in all its windows; 'cases of the same day taken together' "
                   "is read as an OLS slope (with intercept) whose standard error is clustered by UTC day "
                   "(CR1 correction); the plan's 'fewer than 30 cases' is applied as the minimum count, giving "
                   "'not observable'.",
    }
