import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    MIN_CASES = 30

    # ---------- 1. Situation check: close below its value 3 bars ago, long side ----------
    n_active = 0
    n_agree = 0
    n_active_unknown = 0  # active bars on the first 3 rows of a window (fall3 not computable in-window)

    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            n = len(d)
            fall3 = np.full(n, np.nan)
            if n > 3:
                fall3[3:] = close[3:] / close[:-3] - 1.0
            active = fc != 0
            known = ~np.isnan(fall3)
            n_active_unknown += int(np.sum(active & ~known))
            act_k = active & known
            n_active += int(np.sum(act_k))
            n_agree += int(np.sum(act_k & (fall3 < 0) & (fc > 0)))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    reading_check = (
        "The situation is rebuilt from prices (close[t] / close[t-3] - 1 < 0 inside the window, the regime detector's "
        "fall3 is not recorded) with the long side expected; active bars in a window's first 3 rows, where it cannot be "
        "computed inside the window, are left out of the check"
    )
    reading_crit = (
        "cases are the grid bars (positions 0, 5, 10, ... of each window) with forecast > 0 and a 5-bar forward close "
        "inside the window, the coin's mean 5-bar return is taken on the same grid over all its windows, the slope is "
        "OLS with an intercept, and its t uses standard errors clustered by UTC calendar day with the usual "
        "small-sample correction"
    )

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": n_active, "active bars agreeing": n_agree,
                       "active bars not checkable": n_active_unknown},
            "decided_by": ("Fewer than 90 % of the active bars (forecast != 0) are bars where the close is below "
                           "the close 3 bars earlier with a positive (long) forecast, so the config does not build "
                           "the plan's situation on its side."),
            "reading": reading_check + ".",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_grid_rets.append(r)
                f = fc[i]
                if np.isfinite(f) and f > 0 and not pd.isna(ts.iloc[i]):
                    coin_cases.append((r, float(f), ts.iloc[i].normalize()))
        if len(coin_grid_rets) == 0:
            continue
        mu = float(np.mean(coin_grid_rets))
        for r, f, day in coin_cases:
            rows.append({"coin": coin, "excess": r - mu, "f": f, "day": day})

    n_cases = len(rows)
    n_days = len(set(r["day"] for r in rows)) if rows else 0
    counts = {"cases": n_cases, "days": n_days}
    reading = reading_check + "; " + reading_crit + "."

    if n_cases < MIN_CASES:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": passed},
            "main_measure": {"name": "slope of drift-adjusted 5-bar forward return on forecast",
                             "value": None, "statistic": None,
                             "threshold": "slope t >= 2 confirms (with supporting check), t <= -2 rejects"},
            "supporting_check": None,
            "counts": counts,
            "decided_by": f"The plan's minimum of 30 cases on the grid is not reached ({n_cases} cases).",
            "reading": reading,
        }

    y = np.array([r["excess"] for r in rows], dtype=float)
    f = np.array([r["f"] for r in rows], dtype=float)
    days = np.array([r["day"] for r in rows])

    X = np.column_stack([np.ones(n_cases), f])
    XtX = X.T @ X
    slope = None
    t_stat = None
    try:
        XtX_inv = np.linalg.inv(XtX)
        beta = XtX_inv @ (X.T @ y)
        e = y - X @ beta
        slope = float(beta[1])
        meat = np.zeros((2, 2))
        uniq = pd.unique(days)
        G = len(uniq)
        for g in uniq:
            m = days == g
            s = X[m].T @ e[m]
            meat += np.outer(s, s)
        k = 2
        corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - k)) if G > 1 else np.nan
        V = corr * (XtX_inv @ meat @ XtX_inv)
        se = float(np.sqrt(V[1, 1])) if np.isfinite(V[1, 1]) and V[1, 1] > 0 else np.nan
        t_stat = float(slope / se) if np.isfinite(se) and se > 0 else None
    except np.linalg.LinAlgError:
        slope = None
        t_stat = None

    wmean = float(np.sum(y * f) / np.sum(f)) if np.sum(f) > 0 else None
    sup_pass = bool(wmean is not None and wmean > 0)

    if t_stat is None:
        status = "inconclusive"
        decided = "The slope's t cannot be computed (forecast without variation or a single day), so neither rule is met."
    elif t_stat >= 2 and sup_pass:
        status = "confirmed"
        decided = "Slope t >= 2 and the forecast-weighted mean excess return > 0, with at least 30 cases."
    elif t_stat <= -2:
        status = "rejected"
        decided = "Slope t <= -2, with at least 30 cases."
    elif t_stat >= 2:
        status = "inconclusive"
        decided = "Slope t >= 2 but the forecast-weighted mean excess return is <= 0."
    else:
        status = "inconclusive"
        decided = "The slope t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": {
            "name": "slope of drift-adjusted 5-bar forward return on forecast",
            "value": slope,
            "statistic": ({"name": "slope t, cases clustered by day", "value": t_stat}
                          if t_stat is not None else None),
            "threshold": "slope t >= 2 (with supporting check) confirms; t <= -2 rejects; at least 30 cases",
        },
        "supporting_check": {
            "name": "forecast-weighted mean drift-adjusted 5-bar return > 0",
            "value": wmean,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
