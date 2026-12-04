import json
import numpy as np
import pandas as pd
from scipy import stats


def _raw_component(df, comp_id="day_fall"):
    """Raw value (last_history_value) of the component, from flattened or nested columns; NaN where missing."""
    flat = f"debug_info.components.{comp_id}.last_history_value"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
    out = np.full(len(df), np.nan)
    if "debug_info.components" in df.columns:
        for i, v in enumerate(df["debug_info.components"].to_numpy()):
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
                    except (TypeError, ValueError):
                        pass
    return out


def measure(bars):
    H = 3
    MIN_CASES = 100

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_component(df)
            # fallback: the one-day return from prices, inside the window
            ret1 = np.full(len(df), np.nan)
            if len(df) > 1:
                ret1[1:] = close[1:] / close[:-1] - 1.0
            day_ret = np.where(np.isnan(raw), ret1, raw)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            situation = np.isfinite(day_ret) & (day_ret < 0)
            n_agree += int((active & situation & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"cases": None, "active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are down days "
                           "(raw one-day return < 0) with a positive (long) forecast, as the Fidelity's situation requires"
                           if n_active > 0 else "The forecast is never non-zero, so the situation cannot be matched."),
            "reading": "A bar of the situation is a bar whose raw one-day return (day_fall last_history_value, "
                       "or the close-to-close return when not recorded) is below 0, on the long side.",
        }

    # ---------- 2. Criterion ----------
    xs, ys = [], []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            n = len(df)
            for t in range(0, n, H):
                if t + H >= n:
                    break
                r = close[t + H] / close[t] - 1.0
                if not np.isfinite(r):
                    continue
                grid_rets.append(r)
                if np.isfinite(fc[t]) and fc[t] > 0:
                    coin_cases.append((fc[t], r))
        if not grid_rets:
            continue
        mean_hold = float(np.mean(grid_rets))
        for f, r in coin_cases:
            xs.append(f)
            ys.append(r - mean_hold)

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n_cases = int(len(x))
    counts = {"cases": n_cases}

    threshold = "confirm: slope > 0 with t >= 2 and weighted mean excess > 0; reject: slope < 0 with t <= -2; at least 100 cases"
    reading = ("Cases are pooled over all coins and windows on each window's 3-bar grid from its first row, "
               "dropping grid bars without a full 3-bar forward return in the window; the coin's mean 3-bar return "
               "is taken over all its grid bars of all windows; the slope's t is the ordinary OLS t; "
               "'fewer than 100 cases' is treated as the plan's minimum count, hence 'not observable'.")

    slope = None
    t_slope = None
    wmean = None
    if n_cases >= 3 and np.ptp(x) > 0:
        res = stats.linregress(x, y)
        slope = float(res.slope)
        t_slope = float(res.slope / res.stderr) if res.stderr and res.stderr > 0 else None
    if n_cases > 0 and x.sum() > 0:
        wmean = float(np.sum(x * y) / np.sum(x))
    sup_pass = None if wmean is None else bool(wmean > 0)

    main = {
        "name": "OLS slope of excess 3-bar return on forecast",
        "value": slope,
        "statistic": {"name": "OLS t of slope", "value": t_slope} if t_slope is not None else None,
        "threshold": threshold,
    }
    supporting = {"name": "forecast-weighted mean excess 3-bar return", "value": wmean, "passed": sup_pass}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_cases} cases, under the plan's minimum of 100 cases."
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in the forecast), so no confirm or reject rule is met."
    elif slope > 0 and t_slope >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope is positive with t >= 2 and the forecast-weighted mean excess return is above 0."
        else:
            status = "inconclusive"
            decided = "The slope is positive with t >= 2 but the supporting check (weighted mean excess > 0) fails."
    elif slope < 0 and t_slope <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2: larger falls are followed by smaller excess returns."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
