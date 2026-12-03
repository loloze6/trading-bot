import json
import numpy as np
import pandas as pd

COMP = "scaled_rise"
H = 3


def _component_raw(df):
    """Raw value (last_history_value) of the scaled_rise component, NaN where not recorded."""
    flat = f"debug_info.components.{COMP}.last_history_value"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").astype(float)
    out = np.full(len(df), np.nan)
    if "debug_info.components" in df.columns:
        for i, v in enumerate(df["debug_info.components"].values):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(COMP)
                if isinstance(c, str):
                    try:
                        c = json.loads(c)
                    except Exception:
                        c = None
                if isinstance(c, dict):
                    x = c.get("last_history_value")
                    try:
                        out[i] = float(x) if x is not None else np.nan
                    except Exception:
                        out[i] = np.nan
    return pd.Series(out, index=df.index)


def _recompute_raw(df):
    """3-bar return over the 30-bar mean of (high-low)/close, inside the window."""
    c = df["close"].astype(float)
    r3 = c / c.shift(H) - 1.0
    rng = ((df["high"].astype(float) - df["low"].astype(float)) / c).rolling(30, min_periods=30).mean()
    return r3 / rng


def _cluster_ols(y, x, groups):
    n = len(y)
    X = np.column_stack([np.ones(n), x])
    XtX_inv = np.linalg.inv(X.T @ X)
    beta = XtX_inv @ X.T @ y
    e = y - X @ beta
    meat = np.zeros((2, 2))
    uniq = pd.unique(groups)
    for g in uniq:
        m = groups == g
        s = X[m].T @ e[m]
        meat += np.outer(s, s)
    G = len(uniq)
    k = 2
    corr = (G / (G - 1.0)) * ((n - 1.0) / (n - k)) if G > 1 and n > k else 1.0
    V = corr * XtX_inv @ meat @ XtX_inv
    se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
    return float(beta[1]), se, G


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    grid_rows = []
    coin_hold = {}

    for coin, wins in bars.items():
        hold_rets = []
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float)
            raw = _component_raw(df)
            rec = _recompute_raw(df)
            raw_used = raw.where(raw.notna(), rec)

            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw_used > 0) & (fc > 0)
            n_agree += int(agree.sum())

            # ---------- grid ----------
            c = df["close"].astype(float).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for i in range(0, len(df), H):
                if i + H >= len(df):
                    continue
                fwd = c[i + H] / c[i] - 1.0
                if not np.isfinite(fwd):
                    continue
                hold_rets.append(fwd)
                if np.isfinite(raw.iloc[i]) and np.isfinite(fc.iloc[i]):
                    grid_rows.append({
                        "coin": coin,
                        "day": ts.iloc[i].floor("D"),
                        "forecast": float(fc.iloc[i]),
                        "fwd": float(fwd),
                    })
        coin_hold[coin] = float(np.mean(hold_rets)) if hold_rets else np.nan

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    reading = ("Situation = recorded raw scaled_rise > 0 (recomputed from prices where unrecorded) with forecast > 0; "
               "holding mean = mean of each coin's non-overlapping 3-bar grid returns over all its windows; "
               "slope from OLS with intercept, t with day-clustered CR1 standard errors; "
               "grid bars with forecast > 0 counted among in-profile grid bars with a full 3-bar forward return.")

    main_name = "slope of excess 3-bar forward return on forecast (in-profile grid bars)"
    thr = "confirm: slope > 0 with t >= 2 and supporting check passes; reject: slope < 0 with t <= -2; min 100 grid bars with forecast > 0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"grid bars with forecast > 0": None},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are long bars after a positive scaled 3-day rise "
                           f"(agreement {agreement}, over {n_active} active bars)."),
            "reading": reading,
        }

    g = pd.DataFrame(grid_rows)
    if len(g):
        g["excess"] = g["fwd"] - g["coin"].map(coin_hold)
        g = g.dropna(subset=["excess", "forecast"])
    n_pos = int((g["forecast"] > 0).sum()) if len(g) else 0
    counts = {"grid bars with forecast > 0": n_pos, "in-profile grid bars": int(len(g))}

    slope, se, n_days = (np.nan, np.nan, 0)
    if len(g) >= 3 and g["forecast"].nunique() > 1:
        slope, se, n_days = _cluster_ols(g["excess"].values, g["forecast"].values, g["day"].values)
    t = slope / se if np.isfinite(slope) and np.isfinite(se) and se > 0 else np.nan
    counts["days (clusters)"] = int(n_days)

    pos = g[g["forecast"] > 0] if len(g) else g
    supp_val = float(pos["excess"].mean()) if len(pos) else None
    supp_pass = bool(supp_val is not None and supp_val > 0) if supp_val is not None else None

    if n_pos < 100:
        status = "not observable"
        decided = f"Only {n_pos} grid bars with forecast > 0, fewer than the plan's minimum of 100."
    elif not np.isfinite(t):
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and t >= 2:
        if supp_pass:
            status = "confirmed"
            decided = "Positive slope with t >= 2, supporting check passed, with at least 100 grid bars with forecast > 0."
        else:
            status = "inconclusive"
            decided = "Positive slope with t >= 2 but the supporting check (mean excess return on forecast > 0 bars above 0) fails."
    elif slope < 0 and t <= -2:
        status = "rejected"
        decided = "Negative slope with t <= -2, with at least 100 grid bars with forecast > 0."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": float(slope) if np.isfinite(slope) else None,
            "statistic": {"name": "t, day-clustered SE", "value": float(t)} if np.isfinite(t) else None,
            "threshold": thr,
        },
        "supporting_check": {
            "name": "mean excess 3-bar return on grid bars with forecast > 0 above 0",
            "value": supp_val,
            "passed": supp_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
