import numpy as np
import pandas as pd
from scipy import stats


def _component_series(df, comp_id, field):
    """Read debug_info.components.<id>.<field> as a float Series (NaN where missing)."""
    flat = f"debug_info.components.{comp_id}.{field}"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce")
    if "debug_info.components" in df.columns:
        def get(v):
            if isinstance(v, str):
                try:
                    import json
                    v = json.loads(v)
                except Exception:
                    return np.nan
            if isinstance(v, dict):
                c = v.get(comp_id)
                if isinstance(c, dict):
                    x = c.get(field)
                    try:
                        return float(x)
                    except (TypeError, ValueError):
                        return np.nan
            return np.nan
        return df["debug_info.components"].apply(get).astype(float)
    return pd.Series(np.nan, index=df.index, dtype=float)


def _width_from_prices(df, vol_period=20):
    """RangeInReturnStdComponent recomputed: (high-low)/close over std of last 20 daily returns."""
    close = df["close"].astype(float)
    rng = (df["high"].astype(float) - df["low"].astype(float)) / close
    sd = close.pct_change().rolling(vol_period, min_periods=vol_period).std()
    return rng / sd.replace(0, np.nan)


def _ols_slope_t(x, y):
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    n = len(x)
    if n < 3 or np.allclose(x, x[0]):
        return None, None, n
    xm = x - x.mean()
    sxx = np.sum(xm ** 2)
    b = np.sum(xm * (y - y.mean())) / sxx
    a = y.mean() - b * x.mean()
    resid = y - a - b * x
    s2 = np.sum(resid ** 2) / (n - 2)
    se = np.sqrt(s2 / sxx) if s2 > 0 else 0.0
    t = b / se if se > 0 else (np.inf if b > 0 else (-np.inf if b < 0 else 0.0))
    return float(b), float(t), n


def measure(bars):
    H = 3
    MIN_CASES = 100

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _component_series(df, "width", "last_history_value")
            recomputed = _width_from_prices(df)
            width = raw.where(raw.notna(), recomputed)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (width > 0) & (fc > 0)
            n_agree += int(agree.sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of active bars are long positions on bars with a positive "
                           "day-width ratio (range/close over 20-day return std), the plan's long-only situation"
                           if n_active > 0 else "The config never took a position, so no active bar shows the plan's situation"),
            "reading": "The situation is a positive width ratio (from the recorded raw value, else recomputed from prices) with a long forecast; the regime is not part of this check.",
        }

    # ---------- 2. Criterion ----------
    xs, ys, down = [], [], []
    for coin, wins in bars.items():
        # coin's mean 3-bar return over all windows (non-overlapping grid, all bars)
        all_rets = []
        grids = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            n = len(df)
            idx = np.arange(0, n, H)
            idx = idx[idx + H < n]
            fwd = close[idx + H] / close[idx] - 1.0
            all_rets.extend([r for r in fwd if np.isfinite(r)])
            grids.append((df, idx, fwd, close))
        if not all_rets:
            continue
        mean_h = float(np.mean(all_rets))
        for df, idx, fwd, close in grids:
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            trend = df["regime_trend"].astype(str).values
            agit = df["regime_agitation"].astype(str).values
            for k, i in enumerate(idx):
                if trend[i] != "rising" or agit[i] != "agitated":
                    continue
                r = fwd[k]
                f = fc[i]
                if not (np.isfinite(r) and np.isfinite(f)):
                    continue
                xs.append(float(f))
                ys.append(float(r - mean_h))
                is_down = bool(i >= 1 and np.isfinite(close[i - 1]) and close[i] < close[i - 1])
                down.append(is_down)

    xs = np.array(xs)
    ys = np.array(ys)
    down = np.array(down, dtype=bool)
    n_cases = int(len(xs))
    n_down = int(down.sum())

    slope, t, _ = _ols_slope_t(xs, ys) if n_cases > 0 else (None, None, 0)
    d_slope, d_t, _ = _ols_slope_t(xs[down], ys[down]) if n_down > 0 else (None, None, 0)
    sup_pass = None if d_slope is None else bool(d_slope > 0)

    main = {
        "name": "t of the pooled slope of 3-bar forward excess return (vs coin's mean 3-bar return) on forecast, rising agitated grid bars",
        "value": t,
        "statistic": {"name": "OLS slope t", "value": t} if t is not None else None,
        "threshold": "confirm if t >= 2 (with down-day slope > 0); reject if t <= -2; at least 100 grid cases in the regime",
    }
    supporting = {
        "name": "slope on wide down-day grid bars (close below prior close)",
        "value": d_slope,
        "passed": sup_pass,
    }
    counts = {"grid cases in the regime": n_cases, "down-day grid cases": n_down}
    reading = ("All rising-agitated grid bars (positions 0,3,6,... of each window) enter the regression including those with forecast 0, "
               "the holding mean is the coin's mean of non-overlapping 3-bar returns over all its windows, a down day needs a prior close in the same window, "
               "and the plan's 'fewer than 100 grid cases' rule is reported as not observable per the workflow's minimum-count rule.")

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_cases} grid cases in the rising agitated regime, fewer than the plan's minimum of 100."
    elif t is None:
        status = "inconclusive"
        decided = "The main slope could not be estimated (no variation in the forecast), so neither the confirm nor the reject rule is met."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The main slope has t >= 2 and the down-day slope estimate is above zero."
    elif t <= -2:
        status = "rejected"
        decided = "The main slope has t <= -2."
    elif t >= 2:
        status = "inconclusive"
        decided = "The main slope has t >= 2 but the down-day slope is at or below zero (or not estimable)."
    else:
        status = "inconclusive"
        decided = "The main slope has t between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
