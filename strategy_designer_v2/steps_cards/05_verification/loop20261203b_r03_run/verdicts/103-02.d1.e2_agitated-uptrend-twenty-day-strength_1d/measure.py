import json
import numpy as np
import pandas as pd
from scipy import stats

COMP_ID = "scaled_ret20"
H = 10
MIN_POS = 30


def _raw_values(df):
    """Raw last_history_value of the config's component, NaN where not recorded."""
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
        if not isinstance(d, dict):
            continue
        c = d.get(COMP_ID)
        if isinstance(c, str):
            try:
                c = json.loads(c)
            except Exception:
                c = None
        if isinstance(c, dict):
            x = c.get("last_history_value")
            try:
                out[i] = float(x) if x is not None else np.nan
            except Exception:
                pass
    return out


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_values(df)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            # fallback where the component is not recorded: sign of the 20-bar return in the window
            ret20 = np.full(len(df), np.nan)
            if len(df) > 20:
                ret20[20:] = close[20:] / close[:-20] - 1.0
            sit_val = np.where(np.isnan(raw), ret20, raw)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            agree = active & (fc > 0) & np.isfinite(sit_val) & (sit_val > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of excess 10-bar forward return on forecast (regime grid bars, zeros included)"
    thr_words = "confirm: slope > 0 with t >= 2 (and supporting check, >= 30 forecast>0 cases); reject: slope < 0 with t <= -2 (>= 30 forecast>0 cases)"
    reading = ("Situation = raw scaled 20-day return > 0 (long side), falling back to the in-window 20-bar return sign where the raw value is unrecorded; "
               "grid = rows 0,10,20,... of each window with a full 10-bar forward return; regime = regime_trend 'rising' and regime_agitation 'agitated'; "
               "normal drift = mean of the coin's non-overlapping 10-bar grid returns over all its windows; slope t = ordinary OLS t; "
               "fewer than 30 forecast>0 cases is reported as 'not observable' per the minimum-count rule.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr_words},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are long bars where the scaled 20-day return is positive"
                           if n_active > 0 else "No bar has a non-zero forecast, so the plan's long situation is never traded"),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    xs, ys = [], []
    for coin, wins in bars.items():
        grid_all = []  # (fwd return, forecast, in_regime)
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            tr = df["regime_trend"].astype(str).str.lower().to_numpy()
            ag = df["regime_agitation"].astype(str).str.lower().to_numpy()
            n = len(df)
            for t in range(0, n - H, H):
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                reg = (tr[t] == "rising") and (ag[t] == "agitated")
                grid_all.append((r, fc[t], reg))
        if not grid_all:
            continue
        drift = float(np.mean([g[0] for g in grid_all]))
        for r, f, reg in grid_all:
            if reg and np.isfinite(f):
                xs.append(f)
                ys.append(r - drift)

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n_cases = int(len(x))
    pos = x > 0
    n_pos = int(pos.sum())

    sup_val = float(np.mean(y[pos])) if n_pos > 0 else None
    sup_pass = (sup_val > 0) if sup_val is not None else None

    slope, tval = None, None
    if n_cases >= 3 and np.var(x) > 0:
        res = stats.linregress(x, y)
        slope = float(res.slope)
        if res.stderr is not None and res.stderr > 0:
            tval = float(res.slope / res.stderr)
        else:
            tval = float(np.sign(res.slope) * np.inf) if res.slope != 0 else 0.0

    counts = {"grid cases in regime": n_cases, "grid cases with forecast > 0": n_pos}

    if n_pos < MIN_POS:
        status = "not observable"
        decided = f"Only {n_pos} grid cases with forecast > 0 in the regime, below the plan's minimum of 30."
    elif slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope cannot be estimated (no variation in the forecast), so neither confirm nor reject is met."
    elif slope > 0 and tval >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "Positive slope with t >= 2, mean excess return of forecast>0 cases above 0, and at least 30 such cases."
        else:
            status = "inconclusive"
            decided = "Positive slope with t >= 2 but the supporting check (mean excess return of forecast>0 cases > 0) fails."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "Negative slope with t <= -2, with at least 30 grid cases with forecast > 0."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "OLS slope t", "value": tval} if tval is not None else None),
            "threshold": thr_words,
        },
        "supporting_check": {
            "name": "mean excess 10-bar return of forecast>0 grid cases > 0",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
