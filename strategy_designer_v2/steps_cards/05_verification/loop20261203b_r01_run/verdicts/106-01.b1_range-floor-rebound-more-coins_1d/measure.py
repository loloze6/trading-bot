import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    COMP = "range_floor"
    DON_N = 20

    def _comp_val(row_val, key):
        if row_val is None:
            return np.nan
        d = row_val
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(COMP)
        if not isinstance(c, dict):
            return np.nan
        v = c.get(key)
        try:
            return float(v)
        except Exception:
            return np.nan

    def _get_comp(df, key):
        flat = "debug_info.components.%s.%s" % (COMP, key)
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        if "debug_info.components" in df.columns:
            return np.array([_comp_val(v, key) for v in df["debug_info.components"].tolist()], dtype=float)
        return np.full(len(df), np.nan)

    # ---- gather per window ----
    prepared = []
    raw_all = []
    for coin in sorted(bars.keys()):
        for win in sorted(bars[coin].keys(), key=lambda w: int(str(w).lstrip("w")) if str(w).lstrip("w").isdigit() else str(w)):
            df = bars[coin][win]
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            raw = _get_comp(df, "last_history_value")
            post = _get_comp(df, "post_pipeline_value")
            raw_all.append(raw[np.isfinite(raw)])
            prepared.append((coin, win, df, raw, post))

    raw_cat = np.concatenate(raw_all) if raw_all else np.array([])
    raw_centered = bool(len(raw_cat) > 0 and np.nanmin(raw_cat) < 0)
    raw_mid = 0.0 if raw_centered else 0.5

    # ---- situation check ----
    n_active = 0
    n_agree = 0
    for coin, win, df, raw, post in prepared:
        close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
        high = pd.to_numeric(df["high"], errors="coerce")
        low = pd.to_numeric(df["low"], errors="coerce")
        fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
        hh = high.rolling(DON_N, min_periods=DON_N).max().to_numpy(dtype=float)
        ll = low.rolling(DON_N, min_periods=DON_N).min().to_numpy(dtype=float)
        mid = (hh + ll) / 2.0
        prev = np.r_[np.nan, close[:-1]]
        regime_col = df["regime"].astype(str).to_numpy() if "regime" in df.columns else np.array([""] * len(df))
        for i in range(len(df)):
            if fc[i] == 0:
                continue
            n_active += 1
            # down day
            if np.isfinite(prev[i]):
                down = close[i] < prev[i]
            else:
                down = regime_col[i] == "mean_reversion"
            # lower half of the 20-day high-low range, today included
            if np.isfinite(mid[i]):
                low_half = close[i] < mid[i]
            elif np.isfinite(raw[i]):
                low_half = raw[i] < raw_mid
            else:
                low_half = False
            if down and low_half and fc[i] > 0:
                n_agree += 1
    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)

    main_name = "slope of 3-bar excess return on forecast (day-clustered)"
    thr = "confirm: slope > 0 with t >= 2 and top-third mean excess > 0; reject: slope < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "cases": None, "distinct days": None},
            "decided_by": ("Only %.1f%% of the %d active bars are down days closing in the lower half of the 20-day "
                           "high-low range with a long forecast, below the 90%% the plan's situation requires."
                           % (100 * agreement, n_active)),
            "reading": "Situation = close below prior close and close below the midpoint of the 20-bar high-low range "
                       "(today included, computed from prices within the window, falling back to the raw Donchian "
                       "position at the window start), on the long side; the regime is not part of this check.",
        }

    # ---- coin mean 3-bar return over all windows (non-overlapping grid) ----
    coin_rets = {}
    cases = []
    for coin, win, df, raw, post in prepared:
        close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
        fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
        ts = pd.to_datetime(df["timestamp"], utc=True)
        n = len(df)
        for i in range(0, n, H):
            if i + H >= n:
                continue
            if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0):
                continue
            r = close[i + H] / close[i] - 1.0
            coin_rets.setdefault(coin, []).append(r)
            f = post[i] if np.isfinite(post[i]) else fc[i]
            if np.isfinite(f) and f > 0:
                cases.append((coin, ts.iloc[i].normalize(), float(f), r))
    coin_mean = {c: float(np.mean(v)) for c, v in coin_rets.items() if len(v) > 0}

    n_cases = len(cases)
    days = sorted(set(c[1] for c in cases))
    n_days = len(days)
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    reading = ("Cases are grid bars (positions 0,3,6,... of each window) with post_pipeline_value > 0 (forecast if "
               "missing) and a 3-bar return inside the window; the slope's t is an OLS slope with a day-clustered "
               "(CR1) standard error; the top third is the n//3 cases with the largest forecast; fewer than 100 cases "
               "or 60 days is reported as not observable.")

    if n_cases < 100 or n_days < 60:
        which = []
        if n_cases < 100:
            which.append("%d cases < 100" % n_cases)
        if n_days < 60:
            which.append("%d distinct days < 60" % n_days)
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": {"name": "top-third mean excess 3-bar return", "value": None, "passed": None},
            "counts": counts,
            "decided_by": "The plan's minimum count is not reached: " + ", ".join(which) + ".",
            "reading": reading,
        }

    f = np.array([c[2] for c in cases], dtype=float)
    y = np.array([c[3] - coin_mean[c[0]] for c in cases], dtype=float)
    day_idx = {d: k for k, d in enumerate(days)}
    g = np.array([day_idx[c[1]] for c in cases])

    X = np.column_stack([np.ones(n_cases), f])
    XtX = X.T @ X
    XtX_inv = np.linalg.pinv(XtX)
    beta = XtX_inv @ (X.T @ y)
    e = y - X @ beta
    k = X.shape[1]
    G = n_days
    meat = np.zeros((k, k))
    sc = np.zeros((G, k))
    np.add.at(sc, g, X * e[:, None])
    meat = sc.T @ sc
    corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - k)) if G > 1 and n_cases > k else 1.0
    V = corr * (XtX_inv @ meat @ XtX_inv)
    slope = float(beta[1])
    se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
    t = float(slope / se) if np.isfinite(se) and se > 0 else 0.0

    order = np.argsort(-f, kind="mergesort")
    n_top = n_cases // 3
    top_excess = float(np.mean(y[order[:n_top]])) if n_top > 0 else None
    top_pass = bool(top_excess is not None and top_excess > 0)

    if slope > 0 and t >= 2 and top_pass:
        status = "confirmed"
        decided = "Confirm: the slope is above 0 with t >= 2 and the top-third mean excess return is above 0."
    elif slope < 0 and t <= -2:
        status = "rejected"
        decided = "Reject: the slope is below 0 with t <= -2, deeper closes are followed by smaller 3-day returns."
    elif t >= 2 and not top_pass:
        status = "inconclusive"
        decided = "Inconclusive: t >= 2 but the top-third mean excess return is 0 or below."
    else:
        status = "inconclusive"
        decided = "Inconclusive: the slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": {"name": "slope t (day-clustered)", "value": t},
                         "threshold": thr},
        "supporting_check": {"name": "top-third mean excess 3-bar return", "value": top_excess, "passed": top_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
