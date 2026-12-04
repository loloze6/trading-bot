import json
import numpy as np
import pandas as pd
from scipy import stats


def _component_raw(cell, comp_id="scaled_fall"):
    """Read the raw (last_history_value) of a component from a debug_info.components cell."""
    if cell is None:
        return np.nan
    if isinstance(cell, float) and np.isnan(cell):
        return np.nan
    d = cell
    if isinstance(d, str):
        try:
            d = json.loads(d)
        except Exception:
            return np.nan
    if not isinstance(d, dict):
        return np.nan
    c = d.get(comp_id)
    if not isinstance(c, dict):
        return np.nan
    v = c.get("last_history_value")
    try:
        return float(v)
    except Exception:
        return np.nan


def measure(bars):
    H = 2
    MIN_CASES = 50

    # ---------- 1. situation check ----------
    n_active_det = 0
    n_agree = 0
    n_active_total = 0
    flat_col = "debug_info.components.scaled_fall.last_history_value"

    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)

            # raw value of the strategy component, where recorded
            if flat_col in d.columns:
                raw = pd.to_numeric(d[flat_col], errors="coerce")
            elif "debug_info.components" in d.columns:
                raw = d["debug_info.components"].apply(_component_raw)
            else:
                raw = pd.Series(np.nan, index=d.index)

            # down day: from prices inside the window; from the component's raw value where prices can't tell
            prev = close.shift(1)
            down = pd.Series(np.nan, index=d.index, dtype=float)
            ok_p = prev.notna() & close.notna()
            down[ok_p] = (close[ok_p] < prev[ok_p]).astype(float)
            ok_r = down.isna() & raw.notna()
            down[ok_r] = (raw[ok_r] > 0).astype(float)

            # 10-day return ending yesterday, from prices inside the window
            r10 = close.shift(1) / close.shift(11) - 1.0
            prior_fall = pd.Series(np.nan, index=d.index, dtype=float)
            ok10 = r10.notna()
            prior_fall[ok10] = (r10[ok10] < 0).astype(float)

            active = fc != 0
            n_active_total += int(active.sum())
            det = active & down.notna() & prior_fall.notna()
            n_active_det += int(det.sum())
            sit = (down == 1.0) & (prior_fall == 1.0) & (fc > 0)
            n_agree += int((det & sit).sum())

    agreement = (n_agree / n_active_det) if n_active_det > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    reading = ("Bars where the situation cannot be determined inside a window (no close 11 bars back) are left out "
               "of the agreement share; the coin's mean 2-bar return is taken on the same non-overlapping grid "
               "(positions 0, 2, 4, ... of each window) over all its windows; the t is the ordinary OLS slope t; "
               "the plan's 'fewer than 50 cases' is reported as 'not observable' per the workflow rule.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active_total, "active bars with a determinable situation": n_active_det},
            "decided_by": ("Fewer than 90% of active bars are down days following a negative 10-day return "
                           "(ending yesterday) with a positive (long) forecast."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    xs, ys = [], []
    for coin, wins in bars.items():
        grid_rets = []
        cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            n = len(d)
            for i in range(0, n - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] > 0:
                    cases.append((fc[i], r))
        if len(grid_rets) == 0:
            continue
        mu = float(np.mean(grid_rets))
        for f, r in cases:
            xs.append(float(f))
            ys.append(r - mu)

    x = np.array(xs, dtype=float)
    y = np.array(ys, dtype=float)
    n_cases = int(len(x))

    slope = None
    t = None
    if n_cases >= 3 and np.var(x) > 0:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        t = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None
    wmean = float(np.sum(x * y) / np.sum(x)) if n_cases > 0 and np.sum(x) > 0 else None
    sup_pass = None if wmean is None else bool(wmean > 0)

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_cases} grid cases with a forecast above 0, fewer than the plan's minimum of 50."
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t cannot be computed (no variation in the forecast), so neither confirm nor reject is met."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the forecast-weighted mean excess 2-bar return is above 0."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: a larger fall is followed by a smaller or more negative excess rise."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the forecast-weighted mean excess return is 0 or below."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": passed},
        "main_measure": {
            "name": "OLS slope of excess 2-bar forward return on the forecast",
            "value": slope,
            "statistic": None if t is None else {"name": "OLS slope t", "value": t},
            "threshold": "confirm if t >= 2 (with weighted mean excess > 0); reject if t <= -2",
        },
        "supporting_check": {
            "name": "forecast-weighted mean excess 2-bar return > 0",
            "value": wmean,
            "passed": sup_pass,
        },
        "counts": {"grid cases with a forecast above 0": n_cases},
        "decided_by": decided,
        "reading": reading,
    }
