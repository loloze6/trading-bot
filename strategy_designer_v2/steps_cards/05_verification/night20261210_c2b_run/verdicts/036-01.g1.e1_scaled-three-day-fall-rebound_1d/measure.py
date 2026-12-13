import json
import ast
import numpy as np
import pandas as pd
from scipy import stats

COMP_ID = "scaled_fall_3d"
H = 5
MIN_CASES = 30


def _parse_components(v):
    if v is None:
        return None
    if isinstance(v, float) and np.isnan(v):
        return None
    if isinstance(v, dict):
        return v
    if isinstance(v, str):
        s = v.strip()
        if not s:
            return None
        try:
            return json.loads(s)
        except Exception:
            try:
                return ast.literal_eval(s)
            except Exception:
                return None
    return None


def _raw_values(df):
    """Raw value (last_history_value) of the component, per bar; NaN where not recorded."""
    flat = "debug_info.components.%s.last_history_value" % COMP_ID
    if flat in df.columns:
        raw = pd.to_numeric(df[flat], errors="coerce")
    elif "debug_info.components" in df.columns:
        vals = []
        for v in df["debug_info.components"].values:
            d = _parse_components(v)
            x = np.nan
            if isinstance(d, dict):
                c = d.get(COMP_ID)
                if isinstance(c, dict):
                    try:
                        x = float(c.get("last_history_value"))
                    except Exception:
                        x = np.nan
            vals.append(x)
        raw = pd.Series(vals, index=df.index, dtype=float)
    else:
        raw = pd.Series(np.nan, index=df.index, dtype=float)
    # Where not recorded, recompute the sign-carrying 3-day return from prices
    # (dividing by the 30-bar std does not change the sign), inside the window.
    close = pd.to_numeric(df["close"], errors="coerce")
    ret3 = close / close.shift(3) - 1.0
    raw = raw.where(raw.notna(), ret3)
    return raw


def measure(bars):
    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _raw_values(df)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw < 0) & (fc > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "OLS slope of excess 5-bar return on forecast (grid, regime, forecast > 0)"
    threshold = "slope t >= 2 (with forecast-weighted mean excess > 0) confirms; t <= -2 rejects"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are long bars after a 3-day fall "
                           "(negative raw scaled 3-day return), as the Fidelity's situation and side require"
                           if n_active > 0 else
                           "The forecast is never non-zero, so the config never takes the plan's situation"),
            "reading": "The situation is a negative raw scaled 3-day return (component last_history_value) "
                       "with an expected long side; the regime is not part of this check.",
        }

    # ---------- 2. Criterion ----------
    xs, ys = [], []
    for coin, wins in bars.items():
        # coin's mean 5-bar return over all its windows, on the non-overlapping grid
        all_r = []
        per_win = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            n = len(df)
            idx = np.arange(0, n, H)
            idx = idx[idx + H < n]
            if len(idx) == 0:
                continue
            r = close[idx + H] / close[idx] - 1.0
            all_r.extend([x for x in r if np.isfinite(x)])
            per_win.append((df, idx, r))
        if not all_r:
            continue
        mean_r = float(np.mean(all_r))
        for df, idx, r in per_win:
            fc = pd.to_numeric(df["forecast"], errors="coerce").values[idx]
            tr = df["regime_trend"].astype(str).str.strip().str.lower().values[idx]
            ag = df["regime_agitation"].astype(str).str.strip().str.lower().values[idx]
            for f, rr, t_, a_ in zip(fc, r, tr, ag):
                if t_ == "falling" and a_ == "agitated" and np.isfinite(f) and f > 0 and np.isfinite(rr):
                    xs.append(float(f))
                    ys.append(float(rr - mean_r))

    n_cases = len(xs)
    counts = {"grid cases with a positive forecast": n_cases}
    x = np.array(xs)
    y = np.array(ys)

    slope = None
    t = None
    if n_cases >= 3 and np.std(x) > 0:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        t = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None
    wmean = float(np.sum(x * y) / np.sum(x)) if n_cases > 0 and np.sum(x) > 0 else None
    sup_pass = (wmean > 0) if wmean is not None else None

    reading = ("Cases pool all coins and windows on each window's 5-bar grid from its first row, keeping "
               "grid bars with regime_trend 'falling', regime_agitation 'agitated', forecast > 0 and a "
               "close 5 bars later in the window; each coin's mean 5-bar return is over its grid bars in all "
               "windows; the slope's t is the OLS slope over its standard error; the plan's "
               "'fewer than 30 cases' rule is applied as the minimum count (not observable).")

    if n_cases < MIN_CASES:
        status = "not observable"
        decided_by = "Fewer than 30 grid cases with a positive forecast in the falling agitated regime (%d)." % n_cases
    elif t is None:
        status = "inconclusive"
        decided_by = "The slope's t cannot be computed (forecast without variation), so neither rule is met."
    elif t >= 2 and wmean is not None and wmean > 0:
        status = "confirmed"
        decided_by = "The slope's t is 2 or more and the forecast-weighted mean excess return is above 0."
    elif t <= -2:
        status = "rejected"
        decided_by = "The slope's t is -2 or less."
    elif t >= 2:
        status = "inconclusive"
        decided_by = "The slope's t is 2 or more but the forecast-weighted mean excess return is at or below 0."
    else:
        status = "inconclusive"
        decided_by = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "OLS slope t", "value": t} if t is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "forecast-weighted mean excess 5-bar return > 0",
            "value": wmean,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
