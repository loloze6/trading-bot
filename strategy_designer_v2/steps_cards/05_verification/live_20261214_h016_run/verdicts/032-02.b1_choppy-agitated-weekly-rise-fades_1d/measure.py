import json
import numpy as np
import pandas as pd
from scipy import stats


H = 7
COMP_ID = "rise7"
MIN_CELLS = 30


def _parse_components(val):
    if isinstance(val, dict):
        return val
    if isinstance(val, str):
        try:
            d = json.loads(val)
            return d if isinstance(d, dict) else None
        except Exception:
            return None
    return None


def _raw_component(df):
    """Raw last_history_value of rise7 per bar; NaN where not recorded."""
    flat = f"debug_info.components.{COMP_ID}.last_history_value"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
    out = np.full(len(df), np.nan)
    if "debug_info.components" in df.columns:
        for i, v in enumerate(df["debug_info.components"].to_numpy()):
            d = _parse_components(v)
            if not d:
                continue
            c = d.get(COMP_ID)
            if isinstance(c, dict) and c.get("last_history_value") is not None:
                try:
                    out[i] = float(c["last_history_value"])
                except Exception:
                    pass
    return out


def _price_rise(close):
    """7-bar percent return recomputed from the window's own closes."""
    c = np.asarray(close, dtype=float)
    r = np.full(len(c), np.nan)
    if len(c) > H:
        r[H:] = c[H:] / c[:-H] - 1.0
    return r


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_component(df)
            rec = _price_rise(df["close"].to_numpy())
            raw = np.where(np.isnan(raw), rec, raw)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            # situation: a 7-day rise (raw > 0); expected side: short (forecast < 0)
            agree = active & np.isfinite(raw) & (raw > 0) & (fc < 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "t of the OLS slope of excess 7-bar return on forecast (in-regime grid cells, forecast < 0)"
    threshold = "confirm if t >= 2 and supporting check passes; reject if t <= -2; else inconclusive; fewer than 30 cells: not observable"

    if n_active > 0 and not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cells": None, "active_bars": n_active},
            "decided_by": "Fewer than 90 % of the bars with a non-zero forecast are short bars after a 7-day rise (raw rise7 > 0), as the plan's situation and side require.",
            "reading": "The situation is read as raw rise7 > 0 with forecast < 0, the raw value recomputed from closes where not recorded; the regime is not part of this check.",
        }

    # ---------- 2. criterion ----------
    xs, ys = [], []
    for coin, wins in bars.items():
        # coin's holding drift: mean non-overlapping 7-bar return over all its windows
        all_rets = []
        cells = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            trend = df["regime_trend"].astype(str).to_numpy()
            agit = df["regime_agitation"].astype(str).to_numpy()
            n = len(df)
            for t in range(0, n, H):
                if t + H >= n:
                    break
                r = close[t + H] / close[t] - 1.0
                if not np.isfinite(r):
                    continue
                all_rets.append(r)
                if trend[t] == "choppy" and agit[t] == "agitated" and np.isfinite(fc[t]) and fc[t] < 0:
                    cells.append((fc[t], r))
        if not all_rets or not cells:
            continue
        drift = float(np.mean(all_rets))
        for f, r in cells:
            xs.append(float(f))
            ys.append(float(r - drift))

    n_cells = len(xs)
    counts = {"cells": n_cells}

    slope = None
    t_slope = None
    mean_short = None
    if n_cells >= 3 and np.ptp(np.asarray(xs)) > 0:
        lr = stats.linregress(np.asarray(xs), np.asarray(ys))
        slope = float(lr.slope)
        t_slope = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None
    if n_cells > 0:
        mean_short = float(-np.mean(ys))
    sup_pass = (mean_short > 0) if mean_short is not None else None

    reading = ("Cells are rows at positions 0, 7, 14, ... of each window with regime_trend 'choppy' and regime_agitation 'agitated' "
               "and forecast < 0 and a 7-bar forward return inside the window; the drift is the coin's mean non-overlapping 7-bar return "
               "over all its windows; the slope's t is the OLS slope over its standard error; the plan's minimum of 30 cells is applied as 'not observable'.")

    main = {"name": main_name, "value": t_slope,
            "statistic": ({"name": "OLS slope t", "value": t_slope} if t_slope is not None else None),
            "threshold": threshold}
    supporting = {"name": "mean excess 7-bar return in the short's direction > 0",
                  "value": mean_short, "passed": sup_pass}
    sit = {"agreement": (float(agreement) if agreement is not None else None), "passed": passed}

    if n_cells < MIN_CELLS or t_slope is None:
        return {"status": "not observable", "situation_check": sit, "main_measure": main,
                "supporting_check": supporting, "counts": counts,
                "decided_by": f"Only {n_cells} in-regime grid cells with forecast < 0, below the plan's minimum of 30 (or the slope could not be estimated).",
                "reading": reading}

    if t_slope >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is >= 2 and the mean excess return in the short's direction is above 0."
    elif t_slope <= -2:
        status = "rejected"
        decided = "The slope's t is <= -2: a larger rise is followed by a higher excess return."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "The slope's t is >= 2 but the supporting check fails."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {"status": status, "situation_check": sit, "main_measure": main,
            "supporting_check": supporting, "counts": counts,
            "decided_by": decided, "reading": reading}
