import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    MIN_CASES = 50
    COMP = "depth"

    def _parse_components(val):
        if isinstance(val, dict):
            return val
        if isinstance(val, str):
            try:
                d = json.loads(val)
                return d if isinstance(d, dict) else None
            except Exception:
                try:
                    import ast
                    d = ast.literal_eval(val)
                    return d if isinstance(d, dict) else None
                except Exception:
                    return None
        return None

    def _raw_depth(df):
        col = "debug_info.components.%s.last_history_value" % COMP
        if col in df.columns:
            raw = pd.to_numeric(df[col], errors="coerce")
        elif "debug_info.components" in df.columns:
            vals = []
            for v in df["debug_info.components"].values:
                d = _parse_components(v)
                x = np.nan
                if d is not None and COMP in d:
                    c = d[COMP]
                    if isinstance(c, dict):
                        x = c.get("last_history_value", np.nan)
                try:
                    x = float(x)
                except Exception:
                    x = np.nan
                vals.append(x)
            raw = pd.Series(vals, index=df.index, dtype=float)
        else:
            raw = pd.Series(np.nan, index=df.index, dtype=float)
        # fallback: recompute from prices inside the window where not recorded
        close = pd.to_numeric(df["close"], errors="coerce")
        high = pd.to_numeric(df["high"], errors="coerce")
        hh = high.rolling(20, min_periods=20).max()
        sd = close.pct_change().rolling(20, min_periods=20).std()
        rec = (close - hh) / hh / sd
        rec = rec.replace([np.inf, -np.inf], np.nan)
        return raw.where(raw.notna(), rec)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce")
            depth = _raw_depth(df)
            active = f.notna() & (f != 0) & depth.notna()
            n_active += int(active.sum())
            n_agree += int((active & (depth < 0) & (f > 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of excess 3-day return on forecast (in-regime grid bars, forecast > 0)"
    threshold = "confirm: slope > 0 with t >= 2 and forecast-weighted mean excess > 0; reject: slope < 0 with t <= -2"
    reading = ("Situation = raw depth (last_history_value, recomputed from the window's prices where not recorded; "
               "bars where neither exists are left out) below 0 with a positive forecast; in-regime = regime_trend "
               "'falling' and regime_agitation 'agitated'; the coin's mean 3-day return is over its non-overlapping "
               "grid bars of all windows; the regression is OLS with intercept and slope t from its standard error; "
               "fewer than 50 in-regime grid cases is reported as not observable per the workflow.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of active bars are long bars with the close below its 20-day high "
                           "(the plan's situation and side); agreement %s." % (
                               "n/a" if agreement is None else "%.3f" % agreement)),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    xs, ys = [], []
    for coin, wins in bars.items():
        grid_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            f = pd.to_numeric(df["forecast"], errors="coerce").values
            tr = df["regime_trend"].astype(str).values if "regime_trend" in df.columns else np.array([""] * len(df))
            ag = df["regime_agitation"].astype(str).values if "regime_agitation" in df.columns else np.array([""] * len(df))
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                inreg = (tr[i] == "falling") and (ag[i] == "agitated")
                grid_rows.append((r, f[i], inreg))
        if not grid_rows:
            continue
        mean_r = float(np.mean([g[0] for g in grid_rows]))
        for r, fv, inreg in grid_rows:
            if inreg and np.isfinite(fv) and fv > 0:
                xs.append(float(fv))
                ys.append(r - mean_r)

    x = np.array(xs, dtype=float)
    y = np.array(ys, dtype=float)
    n_cases = int(len(x))

    slope = None
    tval = None
    if n_cases >= 3 and np.var(x) > 0:
        res = stats.linregress(x, y)
        slope = float(res.slope)
        if res.stderr is not None and np.isfinite(res.stderr) and res.stderr > 0:
            tval = float(res.slope / res.stderr)
    wmean = float(np.sum(y * x) / np.sum(x)) if n_cases > 0 and np.sum(x) > 0 else None
    sup_passed = None if wmean is None else bool(wmean > 0)

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = "Fewer than 50 grid cases in the regime (%d), the plan's minimum count." % n_cases
    elif slope is not None and tval is not None and slope > 0 and tval >= 2 and sup_passed:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 and the forecast-weighted mean excess return is above 0."
    elif slope is not None and tval is not None and slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2."
    elif slope is not None and tval is not None and slope > 0 and tval >= 2:
        status = "inconclusive"
        decided = "A positive slope with t >= 2 whose weighted mean excess return is <= 0 is inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2 (or cannot be computed), which is inconclusive."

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
            "name": "forecast-weighted mean excess 3-day return > 0",
            "value": wmean,
            "passed": sup_passed,
        },
        "counts": {"grid cases in the regime": n_cases, "active bars": n_active},
        "decided_by": decided,
        "reading": reading,
    }
