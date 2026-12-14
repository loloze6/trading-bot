import json
import numpy as np
import pandas as pd
from scipy import stats

COMP_ID = "swing_excess"
H = 20
MIN_CASES = 30


def _raw_component(df):
    flat = "debug_info.components.%s.last_history_value" % COMP_ID
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
    out = np.full(len(df), np.nan)
    if "debug_info.components" not in df.columns:
        return out
    for i, v in enumerate(df["debug_info.components"].to_numpy()):
        d = v
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                d = None
        if isinstance(d, dict):
            c = d.get(COMP_ID)
            if isinstance(c, str):
                try:
                    c = json.loads(c)
                except Exception:
                    c = None
            if isinstance(c, dict):
                val = c.get("last_history_value")
                try:
                    out[i] = float(val)
                except (TypeError, ValueError):
                    pass
    return out


def _cluster_slope_t(x, y, groups):
    n = len(y)
    if n < 3:
        return None, None
    X = np.column_stack([np.ones(n), x])
    XtX = X.T @ X
    if np.linalg.matrix_rank(XtX) < 2:
        return None, None
    XtX_inv = np.linalg.inv(XtX)
    beta = XtX_inv @ (X.T @ y)
    e = y - X @ beta
    meat = np.zeros((2, 2))
    ug = pd.unique(groups)
    G = len(ug)
    if G < 2:
        return float(beta[1]), None
    gser = pd.Series(np.arange(n)).groupby(pd.Series(groups)).indices
    for g, idx in gser.items():
        s = X[idx].T @ e[idx]
        meat += np.outer(s, s)
    corr = (G / (G - 1.0)) * ((n - 1.0) / (n - 2.0))
    V = corr * XtX_inv @ meat @ XtX_inv
    se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
    if not np.isfinite(se) or se == 0:
        return float(beta[1]), None
    return float(beta[1]), float(beta[1] / se)


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_component(df)
            act = np.isfinite(f) & (f != 0)
            n_active += int(act.sum())
            ok = act & np.isfinite(raw) & (raw > 0) & (f < 0)
            n_agree += int(ok.sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.90)

    main_name = "OLS slope of the excess 20-bar forward return on the forecast, choppy agitated grid bars"
    thr_words = "slope t >= +2 (with supporting gain > 0) confirms; t <= -2 rejects; at least 30 independent cases"
    sup_name = "mean of -|forecast| x excess 20-bar return over the same cases"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr_words},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are short bars where the 30-day swing "
                          "stands above its 365-day level (raw swing_excess > 0), as the plan's situation requires.",
            "reading": "Situation taken as raw swing_excess (30d/365d return-std ratio minus 1) above 0 with a short forecast; regime not part of the check.",
        }

    # ---------- 2. criterion ----------
    xs, ys, days = [], [], []
    for coin, wins in bars.items():
        # coin's mean 20-bar return over all windows (non-overlapping grid)
        hold = []
        for w, df in wins.items():
            if df is None or len(df) <= H:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for p in range(0, len(c) - H, H):
                r = c[p + H] / c[p] - 1.0
                if np.isfinite(r):
                    hold.append(r)
        if not hold:
            continue
        mu = float(np.mean(hold))
        for w, df in wins.items():
            if df is None or len(df) <= H:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            tr = df["regime_trend"].astype(str).str.lower().to_numpy()
            ag = df["regime_agitation"].astype(str).str.lower().to_numpy()
            ts = pd.to_datetime(df["timestamp"], utc=True).dt.floor("D")
            for p in range(0, len(c) - H, H):
                if tr[p] != "choppy" or ag[p] != "agitated":
                    continue
                r = c[p + H] / c[p] - 1.0
                if not (np.isfinite(r) and np.isfinite(f[p])):
                    continue
                xs.append(f[p])
                ys.append(r - mu)
                days.append(ts.iloc[p].value)

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    g = np.asarray(days)
    n_cases = int(len(y))
    n_days = int(len(pd.unique(g))) if n_cases else 0

    slope, tval = (None, None)
    if n_cases >= 3:
        slope, tval = _cluster_slope_t(x, y, g)
    gain = float(np.mean(-np.abs(x) * y)) if n_cases else None
    gain_pass = (gain is not None and gain > 0)

    counts = {"independent in-regime cases (distinct days)": n_days, "in-regime grid bars": n_cases}

    if n_days < MIN_CASES:
        status = "not observable"
        decided = "Fewer than 30 independent in-regime cases (%d distinct days), the plan's minimum." % n_days
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in the forecast), so it meets neither the confirm nor the reject rule."
    elif tval >= 2 and gain_pass:
        status = "confirmed"
        decided = "Slope t >= +2 with supporting gain above 0 and at least 30 independent cases: the confirm rule."
    elif tval <= -2:
        status = "rejected"
        decided = "Slope t <= -2 with at least 30 independent cases: the reject rule."
    elif tval >= 2:
        status = "inconclusive"
        decided = "Slope t >= +2 but the supporting gain is not above 0: the plan's inconclusive rule."
    else:
        status = "inconclusive"
        decided = "Slope t between -2 and +2: the plan's inconclusive rule."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": (float(slope) if slope is not None else None),
            "statistic": ({"name": "slope t, day-clustered", "value": float(tval)} if tval is not None else None),
            "threshold": thr_words,
        },
        "supporting_check": {"name": sup_name, "value": gain, "passed": (bool(gain_pass) if gain is not None else None)},
        "counts": counts,
        "decided_by": decided,
        "reading": "All choppy-agitated grid bars (positions 0,20,40,... of each window with a full 20-bar forward return) enter the regression including zero-forecast ones, the coin's mean 20-bar return is taken on the same grid over all its windows, same-day cases are combined via a day-clustered standard error, and independent cases are counted as distinct days.",
    }
