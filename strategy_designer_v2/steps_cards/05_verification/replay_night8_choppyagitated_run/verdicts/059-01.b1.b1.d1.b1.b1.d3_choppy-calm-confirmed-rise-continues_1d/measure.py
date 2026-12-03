import json
import numpy as np
import pandas as pd
from scipy import stats


def _component_raw(df, comp_id):
    """Raw value (last_history_value) of a strategy component, per bar; NaN where not recorded."""
    flat = f"debug_info.components.{comp_id}.last_history_value"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
    out = np.full(len(df), np.nan)
    if "debug_info.components" not in df.columns:
        return out
    col = df["debug_info.components"].to_numpy()
    for i, v in enumerate(col):
        d = v
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                d = None
        if isinstance(d, dict):
            c = d.get(comp_id)
            if isinstance(c, str):
                try:
                    c = json.loads(c)
                except Exception:
                    c = None
            if isinstance(c, dict):
                val = c.get("last_history_value")
                try:
                    out[i] = float(val)
                except Exception:
                    pass
    return out


def _recompute_signal(close):
    """Lagged scaled 7-day rise: 7-day return t-14..t-7 over (30-day daily std ending t-7 x sqrt 7)."""
    c = pd.Series(close, dtype=float)
    r1 = c.pct_change()
    ret7 = c / c.shift(7) - 1.0
    vol = r1.rolling(30, min_periods=30).std(ddof=1) * np.sqrt(7.0)
    sig = (ret7 / vol).shift(7)
    return sig.to_numpy(dtype=float)


def measure(bars):
    H = 7
    MIN_CASES = 100

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    n_unknown = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            raw = _component_raw(df, "signal_rise")
            rec = _recompute_signal(close)
            sig = np.where(np.isfinite(raw), raw, rec)
            active = np.isfinite(fc) & (fc != 0)
            for i in np.where(active)[0]:
                if not np.isfinite(sig[i]):
                    n_unknown += 1
                    continue
                n_active += 1
                if sig[i] > 0 and fc[i] > 0:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    reading = ("Situation = recorded signal_rise raw value > 0 (recomputed from closes inside the window when not "
               "recorded; active bars where it cannot be known are left out) with a long forecast; the coin's mean "
               "7-bar return is the mean of its non-overlapping grid returns over all its windows; cases are grid "
               "bars (positions 0,7,14,... of each window) with forecast > 0 and a 7-bar forward return inside the "
               "window; the slope t is the OLS t of excess return on forecast, pooled across coins; fewer than 100 "
               "cases gives 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active), "active bars with unknown signal": int(n_unknown)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are bars where the lagged scaled "
                           "7-day rise is above 0 with a long forecast"
                           + ("" if n_active > 0 else " (no checkable active bars)") + "."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    xs, ys = [], []
    for coin, wins in bars.items():
        coin_grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                coin_grid_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] > 0:
                    coin_cases.append((fc[i], r))
        if not coin_grid_rets:
            continue
        mu = float(np.mean(coin_grid_rets))
        for f, r in coin_cases:
            xs.append(f)
            ys.append(r - mu)

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n_cases = int(len(x))

    slope = None
    t_slope = None
    if n_cases >= 3 and np.std(x) > 0:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        t_slope = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None
    mean_excess = float(np.mean(y)) if n_cases > 0 else None
    sup_pass = (mean_excess > 0) if mean_excess is not None else None

    main = {
        "name": "slope of excess 7-bar forward return on forecast (pooled, grid cases with forecast > 0)",
        "value": slope,
        "statistic": {"name": "OLS slope t", "value": t_slope} if t_slope is not None else None,
        "threshold": "confirm if t >= 2 with mean excess return > 0; reject if t <= -2; at least 100 independent grid cases",
    }
    supporting = {"name": "mean excess 7-bar forward return over the same cases > 0",
                  "value": mean_excess, "passed": sup_pass}
    counts = {"independent grid cases": n_cases}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_cases} independent grid cases, fewer than the plan's minimum of 100."
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in the forecast), so neither rule is met."
    elif t_slope >= 2 and sup_pass:
        status = "confirmed"
        decided = "Slope t is 2 or more and the mean excess return is above 0, on at least 100 grid cases."
    elif t_slope <= -2:
        status = "rejected"
        decided = "Slope t is -2 or less, on at least 100 grid cases."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "Slope t is 2 or more but the mean excess return is at or below 0 (the plan's inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "Slope t is between -2 and 2 (the plan's inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
