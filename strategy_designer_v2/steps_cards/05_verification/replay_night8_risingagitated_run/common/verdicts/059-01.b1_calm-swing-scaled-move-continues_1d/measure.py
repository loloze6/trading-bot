import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.swing_move.last_history_value"
    MIN_CASES, MIN_DAYS = 200, 100
    MAIN_NAME = "slope of the 5-bar forward return minus drift on the forecast"
    THRESH = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive"
    reading = ("The situation is a non-zero raw scaled move with the forecast on its sign; calm is not checked "
               "(the code's regime); the drift is the mean 5-bar return on all grid bars of all windows of the coin; "
               "the regression has an intercept and its t uses standard errors clustered by UTC day (CR1 correction).")

    # ---------- 1. situation check ----------
    n_active, n_agree = 0, 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)
            # fallback where the raw value is not recorded: the sign of the 20-day return (within the window)
            ret20 = close / close.shift(20) - 1.0
            raw_sign = np.sign(raw).where(raw.notna(), np.sign(ret20))
            active = fc != 0
            n_active += int(active.sum())
            ok = active & raw_sign.notna() & (raw_sign != 0) & (np.sign(fc) == raw_sign)
            n_agree += int(ok.sum())

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": True},
            "main_measure": {"name": MAIN_NAME, "value": None, "statistic": None, "threshold": THRESH},
            "supporting_check": None,
            "counts": {"grid cases": 0, "distinct days": 0},
            "decided_by": "No bar has a non-zero forecast, so the minimum of 200 grid cases on 100 distinct days is not reached.",
            "reading": reading,
        }

    agreement = n_agree / n_active
    if agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": MAIN_NAME, "value": None, "statistic": None, "threshold": THRESH},
            "supporting_check": None,
            "counts": {"grid cases": None, "distinct days": None},
            "decided_by": (f"Only {agreement:.1%} of the active bars have a forecast on the sign of the raw "
                           "20-day volatility-scaled move, below the 90% needed."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_grid = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                coin_grid.append((c1 / c0 - 1.0, fc[i], ts.iloc[i].floor("D")))
        if not coin_grid:
            continue
        drift = float(np.mean([g[0] for g in coin_grid]))
        for r, f, day in coin_grid:
            if np.isfinite(f) and f != 0:
                rows.append((r - drift, float(f), day))

    n_cases = len(rows)
    days = pd.Series([r[2] for r in rows]) if rows else pd.Series([], dtype=object)
    n_days = int(days.nunique()) if n_cases else 0
    counts = {"grid cases": n_cases, "distinct days": n_days}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        return {
            "status": "not observable",
            "situation_check": {"agreement": float(agreement), "passed": True},
            "main_measure": {"name": MAIN_NAME, "value": None, "statistic": None, "threshold": THRESH},
            "supporting_check": None,
            "counts": counts,
            "decided_by": (f"The minimum of 200 grid cases on at least 100 distinct days is not reached "
                           f"({n_cases} cases on {n_days} days)."),
            "reading": reading,
        }

    y = np.array([r[0] for r in rows], dtype=float)
    f = np.array([r[1] for r in rows], dtype=float)
    X = np.column_stack([np.ones(n_cases), f])
    XtX = X.T @ X
    try:
        bread = np.linalg.inv(XtX)
    except np.linalg.LinAlgError:
        bread = np.linalg.pinv(XtX)
    beta = bread @ (X.T @ y)
    e = y - X @ beta
    codes = pd.factorize(days)[0]
    G = int(codes.max()) + 1
    scores = np.zeros((G, 2))
    np.add.at(scores, codes, X * e[:, None])
    meat = scores.T @ scores
    K = 2
    corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - K)) if G > 1 and n_cases > K else np.nan
    V = corr * bread @ meat @ bread
    slope = float(beta[1])
    se = float(np.sqrt(V[1, 1])) if np.isfinite(V[1, 1]) and V[1, 1] > 0 else np.nan
    t = slope / se if np.isfinite(se) and se > 0 else np.nan

    if np.isfinite(t) and slope > 0 and t >= 2:
        status = "confirmed"
        decided = f"Confirm rule met: slope {slope:.3g} > 0 with t {t:.2f} >= 2."
    elif np.isfinite(t) and slope < 0 and t <= -2:
        status = "rejected"
        decided = f"Reject rule met: slope {slope:.3g} < 0 with t {t:.2f} <= -2."
    else:
        status = "inconclusive"
        decided = (f"Inconclusive rule met: t {t:.2f} is between -2 and 2."
                   if np.isfinite(t) else "Inconclusive: the slope's t cannot be computed.")

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": MAIN_NAME,
            "value": slope,
            "statistic": {"name": "slope t, day-clustered", "value": float(t) if np.isfinite(t) else None},
            "threshold": THRESH,
        },
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
