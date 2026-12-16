import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    LOOK = 10
    FC = "forecast"
    ER_COL = "debug_info.components.straightness.last_history_value"

    # ---------- 1. Situation check: climb (10-day return > 0), long side ----------
    n_active = 0
    n_agree = 0
    n_active_undetermined = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(d[FC], errors="coerce").to_numpy(dtype=float)
            er = (pd.to_numeric(d[ER_COL], errors="coerce").to_numpy(dtype=float)
                  if ER_COL in d.columns else np.full(len(d), np.nan))
            n = len(d)
            climb = np.full(n, np.nan)
            if n > LOOK:
                climb[LOOK:] = close[LOOK:] / close[:-LOOK] - 1.0
            for i in range(n):
                if not np.isfinite(fc[i]) or fc[i] == 0:
                    continue
                if not np.isfinite(climb[i]):
                    # 10-day return not computable inside the window: left out of the check
                    n_active_undetermined += 1
                    continue
                n_active += 1
                in_situation = (climb[i] > 0) and (np.isnan(er[i]) or er[i] >= 0)
                if in_situation and fc[i] > 0:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    main_name = "slope of next-5-bar excess return (vs holding) on forecast, grid bars with forecast > 0"
    threshold = "confirm: t >= 2 with top-minus-bottom fifth > 0 and >= 100 grid cases; reject: t <= -2 with >= 100 grid cases"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"grid cases": None},
            "decided_by": (f"Only {agreement:.1%} of active bars are long bars of the plan's situation "
                           f"(coin's 10-day return above 0), below the 90 % required."),
            "reading": ("The situation was checked from the 10-day close-to-close return inside each window; "
                        "active bars in a window's first 10 rows, where it cannot be computed, were left out."),
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(d[FC], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                r = close[i + H] / close[i] - 1.0
                if not np.isfinite(r):
                    continue
                coin_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] > 0 and not pd.isna(ts.iloc[i]):
                    coin_rows.append((ts.iloc[i].floor("D"), fc[i], r))
        if len(coin_rets) == 0:
            continue
        mean_coin = float(np.mean(coin_rets))
        for day, f, r in coin_rows:
            rows.append({"day": day, "f": f, "ex": r - mean_coin})

    n_cases = len(rows)
    counts = {"grid cases": int(n_cases)}
    reading = ("Situation checked from the in-window 10-day close return (first 10 rows of a window left out); "
               "holding = coin's mean non-overlapping 5-bar return over all its windows; slope t uses OLS with "
               "standard errors clustered by UTC day (CR1) to pool same-day cases; top and bottom fifths are the "
               "round(n/5) highest and lowest forecasts after a stable sort.")

    if n_cases < 3:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": passed},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "top-minus-bottom fifth mean excess 5-bar return", "value": None, "passed": None},
            "counts": counts,
            "decided_by": f"Only {n_cases} grid cases, fewer than the plan's minimum of 100.",
            "reading": reading,
        }

    dfc = pd.DataFrame(rows)
    x = dfc["f"].to_numpy(dtype=float)
    y = dfc["ex"].to_numpy(dtype=float)
    X = np.column_stack([np.ones(n_cases), x])
    XtX = X.T @ X
    try:
        XtX_inv = np.linalg.inv(XtX)
    except np.linalg.LinAlgError:
        XtX_inv = np.linalg.pinv(XtX)
    beta = XtX_inv @ (X.T @ y)
    u = y - X @ beta
    groups = dfc["day"].to_numpy()
    meat = np.zeros((2, 2))
    G = 0
    for g in pd.unique(groups):
        m = groups == g
        s = X[m].T @ u[m]
        meat += np.outer(s, s)
        G += 1
    k = 2
    corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - k)) if G > 1 and n_cases > k else 1.0
    V = corr * XtX_inv @ meat @ XtX_inv
    se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
    slope = float(beta[1])
    t = float(slope / se) if np.isfinite(se) and se > 0 else float("nan")

    order = np.argsort(x, kind="mergesort")
    kf = int(round(n_cases / 5.0))
    kf = max(kf, 1)
    bottom = y[order[:kf]]
    top = y[order[-kf:]]
    diff = float(np.mean(top) - np.mean(bottom))
    sup_pass = bool(diff > 0)

    if n_cases < 100:
        status = "not observable"
        decided = f"Only {n_cases} grid cases, fewer than the plan's minimum of 100."
    elif np.isfinite(t) and t >= 2 and sup_pass:
        status = "confirmed"
        decided = f"Slope t = {t:.2f} >= 2 and top-minus-bottom fifth = {diff:.4f} > 0, with {n_cases} grid cases."
    elif np.isfinite(t) and t <= -2:
        status = "rejected"
        decided = f"Slope t = {t:.2f} <= -2, with {n_cases} grid cases."
    elif np.isfinite(t) and t >= 2:
        status = "inconclusive"
        decided = f"Slope t = {t:.2f} >= 2 but the top-minus-bottom fifth check failed ({diff:.4f} <= 0)."
    else:
        status = "inconclusive"
        decided = f"Slope t = {t:.2f} lies between -2 and 2, with {n_cases} grid cases."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": passed},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": {"name": "slope t (day-clustered OLS)", "value": t if np.isfinite(t) else None},
            "threshold": threshold,
        },
        "supporting_check": {"name": "top-minus-bottom fifth mean excess 5-bar return", "value": diff, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
