import numpy as np
import pandas as pd
from scipy import stats


def _to_day(ts):
    s = pd.Series(ts)
    if np.issubdtype(s.dtype, np.number):
        mx = s.abs().max()
        unit = "ms" if mx > 1e11 else "s"
        if mx > 1e14:
            unit = "us"
        if mx > 1e17:
            unit = "ns"
        dt = pd.to_datetime(s, unit=unit, utc=True)
    else:
        dt = pd.to_datetime(s, utc=True)
    return dt.dt.floor("D").astype("int64").values


def _component_raw(df, cid):
    """Raw value (last_history_value) of a strategy component; NaN where not recorded."""
    flat = "debug_info.components.%s.last_history_value" % cid
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").values.astype(float)
    out = np.full(len(df), np.nan)
    if "debug_info.components" in df.columns:
        col = df["debug_info.components"].values
        for i, v in enumerate(col):
            d = v
            if isinstance(d, str):
                try:
                    import json
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(cid)
                if isinstance(c, dict):
                    val = c.get("last_history_value")
                    try:
                        out[i] = float(val)
                    except Exception:
                        pass
    return out


def _down_share_from_prices(close, vol, period=10):
    c = pd.Series(close)
    v = pd.Series(vol)
    down = (c < c.shift(1)).astype(float)
    down[c.shift(1).isna()] = np.nan
    dv = (v * down).rolling(period, min_periods=period).sum()
    tv = v.rolling(period, min_periods=period).sum()
    sh = dv / tv
    sh[tv == 0] = np.nan
    return sh.values


def _cluster_slope_t(x, y, groups):
    n = len(x)
    X = np.column_stack([np.ones(n), x])
    XtX = X.T @ X
    try:
        XtX_inv = np.linalg.inv(XtX)
    except np.linalg.LinAlgError:
        return None, None
    beta = XtX_inv @ (X.T @ y)
    e = y - X @ beta
    meat = np.zeros((2, 2))
    ug = pd.Series(np.arange(n)).groupby(groups)
    G = 0
    for _, idx in ug:
        ii = idx.values
        s = X[ii].T @ e[ii]
        meat += np.outer(s, s)
        G += 1
    if G < 2 or n <= 2:
        return float(beta[1]), None
    corr = (G / (G - 1.0)) * ((n - 1.0) / (n - 2.0))
    V = corr * XtX_inv @ meat @ XtX_inv
    se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
    if not np.isfinite(se) or se == 0:
        return float(beta[1]), None
    return float(beta[1]), float(beta[1] / se)


def measure(bars):
    H = 3
    # ---------------- 1. Situation check ----------------
    n_active = 0
    n_agree = 0
    for coin in sorted(bars):
        for w in sorted(bars[coin]):
            df = bars[coin][w].reset_index(drop=True)
            if len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            vol = pd.to_numeric(df["volume"], errors="coerce").values.astype(float)
            # 10-day return > 0, recomputed from the window's closes (detector component not recorded)
            ret10 = close / pd.Series(close).shift(10).values - 1.0
            up10 = np.where(np.isnan(ret10),
                            (df["regime"].astype(str).values == "trending"),
                            ret10 > 0)
            # down-day volume share > 0 (grades size; zero share -> flat)
            share = _component_raw(df, "down_vol_share")
            share_p = _down_share_from_prices(close, vol, 10)
            share = np.where(np.isnan(share), share_p, share)
            share_pos = np.where(np.isnan(share), False, share > 0)
            situation = up10.astype(bool) & share_pos
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "cluster-by-day t of slope of excess 3-bar return on abs(forecast)"
    threshold = "confirm t <= -2 (with top-third mean excess < 0); reject t >= +2; else inconclusive"
    reading = ("10-day return recomputed from each window's closes (falling back to the detector's 'trending' "
               "on a window's first 10 bars), down-day share from last_history_value (recomputed from prices where "
               "missing); top third = the ceil(n/3) cases with the largest abs(forecast); slope t uses day-clustered "
               "standard errors; the plan's minimum of 100 cases across 6 coins is applied as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"independent active cases": None, "coins": None},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are short bars with a positive 10-day "
                           "return and a positive 10-day down-day volume share."
                           if n_active > 0 else "No bar has a non-zero forecast."),
            "reading": reading,
        }

    # ---------------- 2. Criterion ----------------
    xs, ys, days, coins_c = [], [], [], []
    for coin in sorted(bars):
        grid_rets = []
        per_win = []
        for w in sorted(bars[coin]):
            df = bars[coin][w].reset_index(drop=True)
            if len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values.astype(float)
            dayk = _to_day(df["timestamp"])
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                r = close[i + H] / close[i] - 1.0
                if not np.isfinite(r):
                    continue
                grid_rets.append(r)
                per_win.append((r, fc[i], dayk[i]))
        if not grid_rets:
            continue
        drift = float(np.mean(grid_rets))
        for r, f, d in per_win:
            if np.isfinite(f) and f < 0:
                xs.append(abs(f))
                ys.append(r - drift)
                days.append(d)
                coins_c.append(coin)

    n_cases = len(xs)
    n_coins = len(set(coins_c))
    counts = {"independent active cases": n_cases, "coins": n_coins}

    if n_cases < 100 or n_coins < 6:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "The plan's minimum of 100 independent active cases across at least 6 coins is not reached.",
            "reading": reading,
        }

    x = np.array(xs, float)
    y = np.array(ys, float)
    g = np.array(days)
    slope, t = _cluster_slope_t(x, y, g)

    order = np.argsort(-x, kind="mergesort")
    k = int(np.ceil(n_cases / 3.0))
    top_mean = float(np.mean(y[order[:k]]))
    sup_pass = bool(top_mean < 0)

    if t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t <= -2 and sup_pass:
        status = "confirmed"
        decided = "The slope has t <= -2 and the top third's mean excess 3-bar return is below 0."
    elif t <= -2:
        status = "inconclusive"
        decided = "The slope has t <= -2 but the top third's mean excess 3-bar return is not below 0."
    elif t >= 2:
        status = "rejected"
        decided = "The slope has t >= +2: a larger down-day share comes before larger rises beyond drift."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and +2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name,
                         "value": slope,
                         "statistic": ({"name": "slope t, day-clustered", "value": t} if t is not None else None),
                         "threshold": threshold},
        "supporting_check": {"name": "top-third by abs(forecast) mean excess 3-bar return < 0",
                             "value": top_mean, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
