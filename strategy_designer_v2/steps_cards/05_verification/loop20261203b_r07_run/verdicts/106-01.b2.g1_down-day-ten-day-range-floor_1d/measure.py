import json
import numpy as np
import pandas as pd
from scipy import stats


def _component_values(df, comp_id, field):
    """Read debug_info.components.<comp_id>.<field> from flattened or nested columns."""
    flat = f"debug_info.components.{comp_id}.{field}"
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
            c = d.get(comp_id)
            if isinstance(c, dict):
                x = c.get(field)
                try:
                    out[i] = float(x) if x is not None else np.nan
                except Exception:
                    out[i] = np.nan
    return out


def _donchian_position(df, period=10):
    """Fallback recomputation: close's position in the 10-bar high-low range, bar t included, -20 low .. +20 high."""
    hi = df["high"].astype(float).rolling(period, min_periods=period).max()
    lo = df["low"].astype(float).rolling(period, min_periods=period).min()
    rng = hi - lo
    pos = (df["close"].astype(float) - lo) / rng.replace(0, np.nan) * 40.0 - 20.0
    return pos.to_numpy(dtype=float)


def measure(bars):
    H = 3
    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    coin_data = {}
    for coin, wins in bars.items():
        coin_data[coin] = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = df["close"].astype(float).to_numpy()
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _component_values(df, "range_floor", "last_history_value")
            recomputed = _donchian_position(df, 10)
            raw = np.where(np.isnan(raw), recomputed, raw)
            day_ret = np.full(len(df), np.nan)
            day_ret[1:] = close[1:] / close[:-1] - 1.0
            active = np.where((~np.isnan(fc)) & (fc != 0))[0]
            for i in active:
                if np.isnan(day_ret[i]) or np.isnan(raw[i]):
                    continue  # situation not computable on this bar inside the record
                n_active += 1
                if day_ret[i] < 0 and raw[i] < 0 and fc[i] > 0:
                    n_agree += 1
            coin_data[coin].append((close, fc))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "least-squares slope of cases' excess 3-bar return on forecast"
    threshold = "confirm: slope > 0 with t >= 2 and mean excess > 0; reject: slope < 0 with t <= -2; fewer than 30 cases: not observable"
    reading = ("Situation = down day (close below previous close in the record, first bar of each window left out of the check) "
               "with the raw 10-day range position below 0 (lower half), long side; the coin's mean 3-bar return is the mean over "
               "the non-overlapping grid (positions 0,3,6,... with t+3 inside the window) of all its windows, and the slope's t is the "
               "ordinary least-squares t on the cases.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active)},
            "decided_by": ("Fewer than 90 % of the active bars are down days with the close in the lower half of its 10-day range "
                           "and a positive (long) forecast, as the plan's Fidelity requires." if n_active > 0 else
                           "No active bar in the record on which the plan's situation could be checked."),
            "reading": reading,
        }

    # ---------- main measure ----------
    xs, ys = [], []
    for coin, items in coin_data.items():
        all_r = []
        case_r, case_f = [], []
        for close, fc in items:
            n = len(close)
            for t in range(0, n - H, H):
                r = close[t + H] / close[t] - 1.0
                if not np.isfinite(r):
                    continue
                all_r.append(r)
                if np.isfinite(fc[t]) and fc[t] > 0:
                    case_r.append(r)
                    case_f.append(fc[t])
        if len(all_r) == 0:
            continue
        mu = float(np.mean(all_r))
        for r, f in zip(case_r, case_f):
            xs.append(f)
            ys.append(r - mu)

    n_cases = len(xs)
    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    mean_excess = float(np.mean(y)) if n_cases > 0 else None

    slope, tval = None, None
    if n_cases >= 3 and np.std(x) > 0:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        tval = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    sup_pass = (mean_excess > 0) if mean_excess is not None else None

    if n_cases < 30:
        status = "not observable"
        decided = f"Only {n_cases} cases, fewer than the plan's minimum of 30."
    elif slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed (no spread in the forecast), so neither confirm nor reject rule is met."
    elif slope > 0 and tval >= 2 and mean_excess > 0:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 and the cases' mean excess return is above 0."
    elif tval >= 2:
        status = "inconclusive"
        decided = "The slope has t >= 2 but the cases' mean excess return is not above 0."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": {"name": "OLS slope t", "value": tval} if tval is not None else None,
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean excess 3-bar return of the cases > 0",
            "value": mean_excess,
            "passed": None if sup_pass is None else bool(sup_pass),
        },
        "counts": {"cases": int(n_cases)},
        "decided_by": decided,
        "reading": reading,
    }
