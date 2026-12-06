import numpy as np
import pandas as pd
from scipy import stats

COMP = "debug_info.components.swing_scaled_decline.last_history_value"
H = 5
MIN_CASES = 50


def _raw_sign_fallback(close, i, period=14):
    # sign of the 14-day return (the component's sign); NaN if not computable in-window
    if i - period < 0:
        return np.nan
    c0, c1 = close[i - period], close[i]
    if not np.isfinite(c0) or not np.isfinite(c1) or c0 == 0:
        return np.nan
    return c1 / c0 - 1.0


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin in sorted(bars):
        for w in sorted(bars[coin]):
            df = bars[coin][w].reset_index(drop=True)
            if df is None or len(df) == 0 or "forecast" not in df.columns:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            raw = (pd.to_numeric(df[COMP], errors="coerce").to_numpy(dtype=float)
                   if COMP in df.columns else np.full(len(df), np.nan))
            for i in range(len(df)):
                f = fc[i]
                if not np.isfinite(f) or f == 0:
                    continue
                n_active += 1
                r = raw[i]
                if not np.isfinite(r):
                    r = _raw_sign_fallback(close, i)
                # situation: swing-scaled 14-day return below zero; expected side: short
                if np.isfinite(r) and r < 0 and f < 0:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of 5-day excess forward return on forecast (forecast < 0, non-overlapping 5-bar grid)"
    threshold = "confirm: slope t >= 2 and mean short-direction unusual move > 0; reject: slope t <= -2; else inconclusive; at least 50 cases"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"non-overlapping grid cases with forecast < 0": None, "active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars with a 14-day "
                           "swing-scaled return below zero, so the config does not do what the Fidelity says"
                           if n_active > 0 else "The record has no bar with a non-zero forecast to check against the plan's situation."),
            "reading": "Situation = raw swing_scaled_decline value < 0 (recomputed as the in-window 14-day return sign when not recorded), side short; regime left out of this check.",
        }

    # ---------- 2. criterion ----------
    xs, ys = [], []
    for coin in sorted(bars):
        grid_rets = []
        cases = []
        for w in sorted(bars[coin]):
            df = bars[coin][w].reset_index(drop=True)
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            for i in range(0, len(df), H):
                if i + H >= len(df):
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] < 0:
                    cases.append((fc[i], r))
        if not grid_rets:
            continue
        drift = float(np.mean(grid_rets))
        for f, r in cases:
            xs.append(f)
            ys.append(r - drift)

    n = len(xs)
    counts = {"non-overlapping grid cases with forecast < 0": int(n), "active bars": int(n_active)}
    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)

    slope = None
    t = None
    if n >= 3 and np.var(x) > 0:
        res = stats.linregress(x, y)
        slope = float(res.slope)
        t = float(res.slope / res.stderr) if res.stderr and res.stderr > 0 else None
    sup_val = float(np.mean(-y)) if n > 0 else None
    sup_pass = (sup_val > 0) if sup_val is not None else None

    reading = ("Cases pooled over all coins and windows in the record (not the header's coin list), grid at rows 0,5,10,... "
               "of each window with forecast < 0 and a 5-bar forward close in the same window; normal drift = each coin's "
               "mean 5-bar return on its full non-overlapping grid over all its windows; slope t = OLS slope / its standard error.")

    if n < MIN_CASES:
        status = "not observable"
        decided = f"Only {n} non-overlapping grid cases with forecast < 0, fewer than the plan's minimum of 50."
    elif t is None:
        status = "inconclusive"
        decided = "The slope t could not be computed (no spread in the forecast), so it meets neither the confirm nor the reject rule."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "Slope t >= 2 and the mean unusual move in the short direction is > 0 (confirm rule)."
    elif t <= -2:
        status = "rejected"
        decided = "Slope t <= -2: deeper swing-scaled declines are followed by smaller falls or rebounds (reject rule)."
    elif t >= 2:
        status = "inconclusive"
        decided = "Slope t >= 2 but the mean unusual move in the short direction is not > 0: a confirming slope with a failed check is inconclusive."
    else:
        status = "inconclusive"
        decided = "Slope t lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "OLS slope t", "value": t} if t is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean unusual move in the short direction (minus excess 5-day return)",
            "value": sup_val,
            "passed": (bool(sup_pass) if sup_pass is not None else None),
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
