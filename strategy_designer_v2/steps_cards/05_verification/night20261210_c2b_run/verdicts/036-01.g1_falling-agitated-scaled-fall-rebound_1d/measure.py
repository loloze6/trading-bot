import json
import numpy as np
import pandas as pd
from scipy import stats

COMP_ID = "scaled_fall"
H = 3
MIN_CASES = 30


def _raw_values(df):
    """Raw value (last_history_value) of the scaled_fall component per bar, NaN where not recorded."""
    flat = f"debug_info.components.{COMP_ID}.last_history_value"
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
                x = c.get("last_history_value")
                try:
                    out[i] = float(x)
                except (TypeError, ValueError):
                    pass
    return out


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin in sorted(bars):
        for w in sorted(bars[coin]):
            df = bars[coin][w].sort_values("timestamp").reset_index(drop=True)
            if len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_values(df)
            # fallback where the component is not recorded: the sign of the 1-day return
            # (the raw value is that return over a positive volatility, so the same sign)
            ret1 = np.full(len(df), np.nan)
            ret1[1:] = close[1:] / close[:-1] - 1.0
            sig = np.where(np.isfinite(raw), raw, ret1)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            situation = np.isfinite(sig) & (sig < 0)
            n_agree += int((active & situation & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "OLS slope of the coin-demeaned 3-bar return on the forecast, on grid bars with forecast > 0"
    threshold = "confirm: slope t >= 2 and mean excess 3-bar return > 0; reject: slope t <= -2"
    count_name = "independent grid cases with a forecast above 0"
    reading = ("Cases are the bars at positions 0, 3, 6, ... of each window with forecast > 0 and a close 3 bars later "
               "in the same window, the coin's mean 3-bar return is taken on that same grid over all its windows, the "
               "slope's t is the ordinary OLS t of scipy linregress, and the plan's 'fewer than 30 cases' rule is "
               "applied as a minimum count (not observable).")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are one-day falls (negative raw "
                           "scaled return) with a long forecast, as the plan's situation and side require."
                           if n_active > 0 else "The record has no bar with a non-zero forecast."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    xs, ys = [], []
    for coin in sorted(bars):
        grid_r, grid_f = [], []
        for w in sorted(bars[coin]):
            df = bars[coin][w].sort_values("timestamp").reset_index(drop=True)
            n = len(df)
            if n <= H:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            for t in range(0, n - H, H):
                r = close[t + H] / close[t] - 1.0
                if not np.isfinite(r):
                    continue
                grid_r.append(r)
                grid_f.append(fc[t])
        if not grid_r:
            continue
        grid_r = np.asarray(grid_r)
        grid_f = np.asarray(grid_f)
        mu = float(np.mean(grid_r))
        m = np.isfinite(grid_f) & (grid_f > 0)
        xs.extend(grid_f[m].tolist())
        ys.extend((grid_r[m] - mu).tolist())

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n_cases = int(len(x))
    counts = {count_name: n_cases}

    slope = None
    t_slope = None
    if n_cases >= 3 and np.ptp(x) > 0:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        t_slope = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None
    mean_ex = float(np.mean(y)) if n_cases > 0 else None
    sup_pass = (mean_ex > 0) if mean_ex is not None else None

    main = {"name": main_name, "value": slope,
            "statistic": None if t_slope is None else {"name": "OLS slope t", "value": t_slope},
            "threshold": threshold}
    supp = {"name": "mean excess 3-bar return on case bars > 0", "value": mean_ex, "passed": sup_pass}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_cases} independent grid cases with a forecast above 0, fewer than the plan's minimum of 30."
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in the forecast), so neither confirm nor reject is met."
    elif t_slope >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the mean excess 3-bar return on case bars is above 0 (confirm rule)."
    elif t_slope <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less (reject rule)."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the mean excess 3-bar return is 0 or below (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
