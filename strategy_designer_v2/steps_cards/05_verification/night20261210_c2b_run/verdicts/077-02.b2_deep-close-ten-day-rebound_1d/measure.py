import json
import math

import numpy as np
import pandas as pd


COMP_ID = "depth_below_high"
H = 10


def _raw_component(df):
    """Raw value of the config's component (last_history_value), read from the record; NaN where not recorded."""
    flat = f"debug_info.components.{COMP_ID}.last_history_value"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
    out = np.full(len(df), np.nan)
    if "debug_info.components" in df.columns:
        for i, v in enumerate(df["debug_info.components"].tolist()):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(COMP_ID)
                if isinstance(c, dict) and "last_history_value" in c:
                    try:
                        out[i] = float(c["last_history_value"])
                    except Exception:
                        pass
    return out


def _recompute_component(df):
    """(close - highest high of the last 20 bars incl. today) / that high / 20-bar std of daily returns, within the window."""
    close = pd.to_numeric(df["close"], errors="coerce")
    high = pd.to_numeric(df["high"], errors="coerce")
    hh = high.rolling(20, min_periods=20).max()
    vol = close.pct_change().rolling(20, min_periods=20).std()
    return ((close - hh) / hh / vol).to_numpy(dtype=float)


def _clustered_ols(x, y, groups):
    n = len(y)
    X = np.column_stack([np.ones(n), x])
    XtX_inv = np.linalg.pinv(X.T @ X)
    beta = XtX_inv @ X.T @ y
    u = y - X @ beta
    meat = np.zeros((2, 2))
    uniq = pd.unique(groups)
    for g in uniq:
        m = groups == g
        s = X[m].T @ u[m]
        meat += np.outer(s, s)
    G = len(uniq)
    k = 2
    adj = (G / (G - 1)) * ((n - 1) / (n - k)) if G > 1 and n > k else np.nan
    V = XtX_inv @ meat @ XtX_inv * adj
    se = math.sqrt(V[1, 1]) if np.isfinite(V[1, 1]) and V[1, 1] > 0 else np.nan
    slope = float(beta[1])
    t = slope / se if se and np.isfinite(se) else np.nan
    return slope, t


def measure(bars):
    reading = ("Situation = raw depth (last_history_value, recomputed from prices only where not recorded) strictly "
               "below 0 with a positive (long) forecast; grid = rows 0,10,20,... of each window with a 10-bar forward "
               "close inside the window; the coin's mean 10-bar return is the mean over all its grid returns in all "
               "windows; slope from pooled OLS with intercept, t with CR1 errors clustered by UTC day; the top third "
               "is the ceil(n/3) cases with the largest forecast (stable sort).")

    # ---- 1. situation check -------------------------------------------------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_component(df)
            miss = ~np.isfinite(raw)
            if miss.any():
                rec = _recompute_component(df)
                raw = np.where(miss, rec, raw)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            agree = active & np.isfinite(raw) & (raw < 0) & (fc > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "pooled slope of 10-bar excess return (over coin's mean) on forecast"
    threshold = "confirm: slope > 0 with t >= 2 and top-third check passes; reject: slope < 0 with t <= -2"
    sup_name = "mean excess 10-bar return of top third of cases by forecast"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"grid cases in regime": None, "distinct days": None},
            "decided_by": (f"Only {agreement:.1%} of the bars with a non-zero forecast are bars where the close sits "
                           "below its 20-day high on the long side, against the 90 % needed by the plan's situation."),
            "reading": reading,
        }

    # ---- 2. criterion -------------------------------------------------------
    rows = []
    for coin, wins in bars.items():
        grid_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            rt = df["regime_trend"].astype(str).to_numpy()
            ra = df["regime_agitation"].astype(str).to_numpy()
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] != 0 and rt[i] == "falling" and ra[i] == "agitated":
                    coin_rows.append((r, float(fc[i]), ts.iloc[i].strftime("%Y-%m-%d")))
        if grid_rets:
            mu = float(np.mean(grid_rets))
            for r, f, d in coin_rows:
                rows.append((r - mu, f, d))

    n_cases = len(rows)
    n_days = len(set(r[2] for r in rows))
    counts = {"grid cases in regime": n_cases, "distinct days": n_days}

    if n_cases < 50 or n_days < 30:
        which = []
        if n_cases < 50:
            which.append(f"{n_cases} grid cases in the regime (< 50)")
        if n_days < 30:
            which.append(f"{n_days} distinct days (< 30)")
        return {
            "status": "not observable",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": passed},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": sup_name, "value": None, "passed": None},
            "counts": counts,
            "decided_by": "Minimum count not reached: " + " and ".join(which) + ".",
            "reading": reading,
        }

    y = np.array([r[0] for r in rows], dtype=float)
    x = np.array([r[1] for r in rows], dtype=float)
    g = np.array([r[2] for r in rows])
    slope, t = _clustered_ols(x, y, g)

    order = np.argsort(-x, kind="stable")
    k = int(math.ceil(n_cases / 3.0))
    top_mean = float(np.mean(y[order[:k]]))
    sup_pass = bool(top_mean > 0)

    t_ok = np.isfinite(t)
    if t_ok and slope > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "Confirm rule met: the slope is positive with t >= 2 and the top third's mean excess return is above zero."
    elif t_ok and slope > 0 and t >= 2:
        status = "inconclusive"
        decided = "Inconclusive rule: positive slope with t >= 2, but the top third's mean excess return is not above zero."
    elif t_ok and slope < 0 and t <= -2:
        status = "rejected"
        decided = "Reject rule met: the slope is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: the slope's |t| is below 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": passed},
        "main_measure": {
            "name": main_name,
            "value": float(slope),
            "statistic": {"name": "t, errors clustered by day",
                          "value": float(t) if np.isfinite(t) else None},
            "threshold": threshold,
        },
        "supporting_check": {"name": sup_name, "value": top_mean, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
