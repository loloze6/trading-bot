import json
import ast
import numpy as np
import pandas as pd
from scipy import stats  # noqa: F401  (available; t computed by hand below)


COMP_ID = "weekly_rise"
H = 14


def _parse_cell(v):
    if isinstance(v, dict):
        return v
    if isinstance(v, str):
        s = v.strip()
        if not s:
            return None
        try:
            return json.loads(s)
        except Exception:
            try:
                return ast.literal_eval(s)
            except Exception:
                return None
    return None


def _raw_component(df):
    """Raw value (last_history_value) of the weekly_rise component; recomputed from prices where missing."""
    n = len(df)
    raw = pd.Series(np.nan, index=df.index, dtype=float)
    flat_col = f"debug_info.components.{COMP_ID}.last_history_value"
    if flat_col in df.columns:
        raw = pd.to_numeric(df[flat_col], errors="coerce").astype(float)
    elif "debug_info.components" in df.columns:
        vals = []
        for v in df["debug_info.components"].values:
            d = _parse_cell(v)
            x = np.nan
            if isinstance(d, dict):
                c = d.get(COMP_ID)
                if isinstance(c, dict) and "last_history_value" in c:
                    try:
                        x = float(c["last_history_value"])
                    except Exception:
                        x = np.nan
                elif f"{COMP_ID}.last_history_value" in d:
                    try:
                        x = float(d[f"{COMP_ID}.last_history_value"])
                    except Exception:
                        x = np.nan
            vals.append(x)
        raw = pd.Series(vals, index=df.index, dtype=float)
    # fallback from prices, inside this window only
    if raw.isna().any() and n > 0:
        close = pd.to_numeric(df["close"], errors="coerce").astype(float)
        r = close.pct_change()
        ret7 = close / close.shift(7) - 1.0
        vol = r.rolling(30).std()
        rec = ret7 / (vol * np.sqrt(7.0))
        raw = raw.where(raw.notna(), rec)
    return raw


def _cluster_mean_t(x, groups):
    x = np.asarray(x, float)
    n = len(x)
    if n < 2:
        return np.nan, np.nan
    m = x.mean()
    dev = pd.Series(x - m).groupby(np.asarray(groups)).sum().values
    G = len(dev)
    if G < 2:
        return m, np.nan
    se = np.sqrt((dev ** 2).sum() * G / (G - 1.0)) / n
    return m, (m / se if se > 0 else np.nan)


def _cluster_ols_slope(y, f, groups):
    y = np.asarray(y, float)
    f = np.asarray(f, float)
    n = len(y)
    X = np.column_stack([np.ones(n), f])
    XtX = X.T @ X
    if n < 3 or np.linalg.matrix_rank(XtX) < 2:
        return np.nan, np.nan
    bread = np.linalg.inv(XtX)
    beta = bread @ (X.T @ y)
    e = y - X @ beta
    g = np.asarray(groups)
    meat = np.zeros((2, 2))
    uniq = pd.unique(g)
    for gv in uniq:
        idx = g == gv
        s = X[idx].T @ e[idx]
        meat += np.outer(s, s)
    G = len(uniq)
    if G < 2:
        return beta[1], np.nan
    V = bread @ meat @ bread * (G / (G - 1.0))
    se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
    return float(beta[1]), (float(beta[1] / se) if se and se > 0 else np.nan)


def _num(x):
    if x is None:
        return None
    try:
        x = float(x)
    except Exception:
        return None
    return None if not np.isfinite(x) else x


def measure(bars):
    # ---------- 1. situation check ----------
    active_n = 0
    agree_n = 0
    cells = []          # (coin, day, forecast, fwd)
    coin_all_fwd = {}   # coin -> list of all grid forward returns

    for coin in sorted(bars.keys()):
        wins = bars[coin]
        coin_all_fwd.setdefault(coin, [])
        for w in sorted(wins.keys()):
            df = wins[w]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float)
            raw = _raw_component(df)
            act = fc.notna() & (fc != 0)
            active_n += int(act.sum())
            ok = act & (fc > 0) & raw.notna() & (raw > 0)
            agree_n += int(ok.sum())

            # grid cells for the criterion
            close = pd.to_numeric(df["close"], errors="coerce").astype(float).values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            for p in range(0, n, H):
                if p + H >= n:
                    break
                c0, c1 = close[p], close[p + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                fwd = c1 / c0 - 1.0
                coin_all_fwd[coin].append(fwd)
                fv = fc.iloc[p]
                if np.isfinite(fv) and fv > 0 and pd.notna(ts.iloc[p]):
                    cells.append((coin, ts.iloc[p].normalize(), float(fv), fwd))

    if active_n > 0:
        agreement = agree_n / active_n
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    main_name = "OLS slope of the 14-bar excess forward return on the forecast (grid cells, forecast > 0, coins pooled)"
    threshold = "confirm: slope t >= 2 and mean excess > 0; reject: slope t <= -2 or mean-excess t <= -2"
    reading = ("Situation = the raw scaled 7-day return (weekly_rise last_history_value, from prices where unrecorded) > 0 "
               "on long bars, the regime left to code; the coin's mean 14-bar return is the mean over all its grid cells "
               "in all windows; t's use day-clustered (CR, G/(G-1)) standard errors with an intercept in the slope's "
               "regression; the plan's 100-cell minimum, when unmet, gives 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": _num(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"grid cells with forecast > 0": len(cells)},
            "decided_by": (f"Only {agreement:.1%} of the bars with a non-zero forecast are long bars after a positive "
                           f"volatility-scaled 7-day rise, below the 90 % the plan's situation requires."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    coin_mean = {c: (float(np.mean(v)) if len(v) else np.nan) for c, v in coin_all_fwd.items()}
    rows = [(c, d, f, fwd - coin_mean[c]) for (c, d, f, fwd) in cells if np.isfinite(coin_mean.get(c, np.nan))]
    n_cells = len(rows)
    n_days = len(set(r[1] for r in rows))
    counts = {"grid cells with forecast > 0": n_cells, "days the cells fall on": n_days}

    if n_cells < 100:
        return {
            "status": "not observable",
            "situation_check": {"agreement": _num(agreement), "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "mean excess 14-bar return over the cells > 0", "value": None, "passed": None},
            "counts": counts,
            "decided_by": f"The plan's minimum of 100 grid cells with forecast > 0 is not reached ({n_cells}).",
            "reading": reading,
        }

    f = np.array([r[2] for r in rows])
    y = np.array([r[3] for r in rows])
    days = np.array([str(r[1]) for r in rows])

    slope, slope_t = _cluster_ols_slope(y, f, days)
    mean_ex, mean_t = _cluster_mean_t(y, days)
    support_pass = bool(np.isfinite(mean_ex) and mean_ex > 0)

    if (np.isfinite(slope_t) and slope_t <= -2) or (np.isfinite(mean_t) and mean_t <= -2):
        status = "rejected"
        if np.isfinite(slope_t) and slope_t <= -2:
            decided = f"Reject rule: the slope's t is {slope_t:.2f}, -2 or less."
        else:
            decided = f"Reject rule: the mean excess return's t is {mean_t:.2f}, -2 or less (a giveback)."
    elif np.isfinite(slope_t) and slope_t >= 2 and support_pass:
        status = "confirmed"
        decided = f"Confirm rule: the slope's t is {slope_t:.2f} (>= 2) and the mean excess return is above 0."
    else:
        status = "inconclusive"
        if np.isfinite(slope_t) and slope_t >= 2 and not support_pass:
            decided = "Inconclusive rule: the slope's t is 2 or more but the mean excess return is at or below 0."
        else:
            decided = (f"Inconclusive rule: the slope's t ({_num(slope_t)}) is between -2 and 2 and the mean excess "
                       f"return's t ({_num(mean_t)}) is above -2.")

    return {
        "status": status,
        "situation_check": {"agreement": _num(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": _num(slope),
            "statistic": {"name": "slope t, day-clustered", "value": _num(slope_t)},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean excess 14-bar return over the cells > 0",
            "value": _num(mean_ex),
            "passed": support_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
