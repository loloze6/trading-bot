import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    COMP = "range_pos"
    FLAT_COL = "debug_info.components.%s.last_history_value" % COMP

    def _raw_from_components(cell):
        # debug_info.components may be a dict or a JSON string holding {id: {last_history_value: ...}}
        if cell is None:
            return np.nan
        if isinstance(cell, float) and np.isnan(cell):
            return np.nan
        d = cell
        if isinstance(cell, str):
            try:
                d = json.loads(cell)
            except Exception:
                return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(COMP)
        if not isinstance(c, dict):
            return np.nan
        v = c.get("last_history_value")
        try:
            return float(v)
        except Exception:
            return np.nan

    def _raw_series(df):
        close = pd.to_numeric(df["close"], errors="coerce")
        raw = pd.Series(np.nan, index=df.index, dtype=float)
        if FLAT_COL in df.columns:
            raw = pd.to_numeric(df[FLAT_COL], errors="coerce").astype(float)
        elif "debug_info.components" in df.columns:
            raw = df["debug_info.components"].apply(_raw_from_components).astype(float)
        # Recompute from prices where the component is not recorded:
        # position of the close in the highest-to-lowest close of the last 20 bars (current included), -1..+1.
        hi = close.rolling(20, min_periods=20).max()
        lo = close.rolling(20, min_periods=20).min()
        rng = hi - lo
        rec = pd.Series(np.where(rng > 0, 2.0 * (close - lo) / rng.replace(0, np.nan) - 1.0, 0.0),
                        index=df.index)
        rec[hi.isna()] = np.nan
        raw = raw.where(raw.notna(), rec)
        return raw

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _raw_series(df)
            active = f.notna() & (f != 0) & raw.notna()
            n_active += int(active.sum())
            n_agree += int((active & (np.sign(f) == np.sign(raw)) & (raw != 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "t of the OLS slope of 5-bar forward return minus normal drift on the forecast"
    threshold = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive; at least 100 cases"
    reading_check = ("The situation is graded over the whole range with no cut, so its side on a bar is the sign of "
                     "the raw range position (above the middle long, below short); bars whose raw value cannot be "
                     "read or rebuilt are left out of the agreement share.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"non-overlapping in-profile cases": None},
            "decided_by": ("Fewer than 90% of the active bars have a forecast whose sign matches the side of the "
                           "close in its 20-day close range (long above the middle, short below)."
                           if agreement is not None else "No active bar to compare with the plan's situation."),
            "reading": reading_check,
        }

    # ---------- 2. criterion ----------
    xs, ys = [], []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            f = pd.to_numeric(df["forecast"], errors="coerce").values
            n = len(df)
            for i in range(0, n - H, H):
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0):
                    continue
                r = close[i + H] / close[i] - 1.0
                grid_rets.append(r)
                if np.isfinite(f[i]) and f[i] != 0:
                    coin_cases.append((f[i], r))
        if not grid_rets:
            continue
        drift = float(np.mean(grid_rets))
        for fv, r in coin_cases:
            xs.append(float(fv))
            ys.append(r - drift)

    n_cases = len(xs)
    slope = None
    tval = None
    if n_cases >= 3 and np.std(xs) > 0:
        res = stats.linregress(np.array(xs), np.array(ys))
        slope = float(res.slope)
        tval = float(res.slope / res.stderr) if res.stderr and res.stderr > 0 else None

    counts = {"non-overlapping in-profile cases": n_cases}

    if n_cases < 100:
        status = "not observable"
        decided = "Fewer than 100 non-overlapping in-profile cases ({}), the plan's minimum count.".format(n_cases)
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed."
    elif slope > 0 and tval >= 2:
        status = "confirmed"
        decided = "The slope is positive with t of 2 or more (confirm rule)."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The slope is negative with t of -2 or less (reject rule)."
    else:
        status = "inconclusive"
        decided = "The t is between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": {"name": "OLS slope t", "value": tval} if tval is not None else None,
            "threshold": threshold,
        },
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": (reading_check + " Cases are the grid bars (positions 0, 5, 10, ... of each window with a "
                    "close 5 bars later in the same window) whose forecast is not zero; the normal drift is the "
                    "coin's mean 5-bar return over all grid bars of all its windows; the slope is an OLS with "
                    "intercept, and its t is slope over its standard error."),
    }
