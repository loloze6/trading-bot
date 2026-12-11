import json
import math

import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    COMP = "low30_depth"
    H = 3
    MIN_SIGNAL = 30

    def _comp_value(row_val, key="last_history_value"):
        """Read a component value from a debug_info.components cell (dict or JSON string)."""
        v = row_val
        if v is None or (isinstance(v, float) and math.isnan(v)):
            return np.nan
        if isinstance(v, str):
            try:
                v = json.loads(v)
            except Exception:
                return np.nan
        if not isinstance(v, dict):
            return np.nan
        c = v.get(COMP)
        if not isinstance(c, dict):
            return np.nan
        x = c.get(key)
        try:
            x = float(x)
        except (TypeError, ValueError):
            return np.nan
        return x

    def _raw_component(df):
        """Raw low30 distance (percent) per bar: recorded value where present, else recomputed from closes in-window."""
        close = df["close"].astype(float)
        prior_low = close.shift(1).rolling(30, min_periods=30).min()
        recomputed = (close / prior_low - 1.0) * 100.0
        rec = pd.Series(np.nan, index=df.index, dtype=float)
        flat_col = "debug_info.components.%s.last_history_value" % COMP
        if flat_col in df.columns:
            rec = pd.to_numeric(df[flat_col], errors="coerce").astype(float)
        elif "debug_info.components" in df.columns:
            rec = df["debug_info.components"].apply(_comp_value).astype(float)
        return rec.where(rec.notna(), recomputed)

    active_total = 0
    active_agree = 0
    sig_ret, sig_fc, oth_ret = [], [], []

    for coin in bars:
        for window in bars[coin]:
            df = bars[coin][window]
            if df is None or len(df) == 0:
                continue
            df = df.copy()
            if "timestamp" in df.columns:
                df = df.sort_values("timestamp")
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float)
            close = df["close"].astype(float)

            # --- situation check: close under prior 30-day closing low, long side ---
            raw = _raw_component(df)
            active = fc.notna() & (fc != 0)
            situation = raw.notna() & (raw < 0)
            agree = active & situation & (fc > 0)
            active_total += int(active.sum())
            active_agree += int(agree.sum())

            # --- criterion: non-overlapping 3-bar grid per window ---
            fwd = close.shift(-H) / close - 1.0
            grid = pd.Series(False, index=df.index)
            grid.iloc[0::H] = True
            in_regime = (df["regime_trend"] == "falling") & (df["regime_agitation"] == "agitated")
            use = grid & in_regime & fwd.notna() & fc.notna()
            sig = use & (fc > 0)
            oth = use & ~(fc > 0)
            sig_ret.extend(fwd[sig].tolist())
            sig_fc.extend(fc[sig].tolist())
            oth_ret.extend(fwd[oth].tolist())

    agreement = (active_agree / active_total) if active_total > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "3-day forward return, falling-agitated signal bars (forecast>0) minus other falling-agitated bars, before costs"
    threshold = "difference > 0 with Welch t >= 2 (and slope > 0) confirms; difference < 0 with Welch t <= -2 rejects"
    reading = ("Situation check uses the recorded low30_depth raw value (recomputed in-window from closes where not recorded) "
               "and counts an active bar as agreeing when that value is below 0 and the forecast is positive; "
               "signal cases are grid bars in the falling-agitated regime with forecast > 0, others are the remaining "
               "falling-agitated grid bars, and the plan's 'fewer than 30 signal cases' minimum is applied as not observable.")

    counts = {
        "non-overlapping signal cases": len(sig_ret),
        "non-overlapping other falling-agitated cases": len(oth_ret),
        "active bars": active_total,
    }

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": ("Fewer than 90% of active bars are long bars with the close below the prior 30-day closing low "
                           "(agreement %s), so the config does not do what the plan's Fidelity says."
                           % (None if agreement is None else round(agreement, 4))),
            "reading": reading,
        }

    s = np.asarray(sig_ret, dtype=float)
    o = np.asarray(oth_ret, dtype=float)
    f = np.asarray(sig_fc, dtype=float)

    diff = float(s.mean() - o.mean()) if (len(s) > 0 and len(o) > 0) else None
    t_val = None
    if len(s) >= 2 and len(o) >= 2:
        t = stats.ttest_ind(s, o, equal_var=False).statistic
        t_val = float(t) if np.isfinite(t) else None

    slope = None
    if len(s) >= 2 and np.var(f) > 0:
        slope = float(np.polyfit(f, s, 1)[0])
    slope_pass = None if slope is None else bool(slope > 0)

    main = {
        "name": main_name,
        "value": diff,
        "statistic": None if t_val is None else {"name": "Welch t", "value": t_val},
        "threshold": threshold,
    }
    supp = {"name": "OLS slope of 3-day forward return on forecast among signal cases",
            "value": slope, "passed": slope_pass}

    if len(s) < MIN_SIGNAL:
        status = "not observable"
        decided = "Only %d non-overlapping signal cases, below the plan's minimum of 30." % len(s)
    elif diff is None or t_val is None:
        status = "inconclusive"
        decided = "Welch t could not be computed (too few other falling-agitated cases), so neither confirm nor reject is met."
    elif diff > 0 and t_val >= 2:
        if slope_pass:
            status = "confirmed"
            decided = "The signal-minus-other difference is above 0 with Welch t >= 2 and the supporting slope is above 0."
        else:
            status = "inconclusive"
            decided = "A confirming Welch t >= 2 with a supporting slope <= 0 (or not computable) is inconclusive."
    elif diff < 0 and t_val <= -2:
        status = "rejected"
        decided = "The signal-minus-other difference is below 0 with Welch t <= -2: new monthly lows keep falling more."
    else:
        status = "inconclusive"
        decided = "Welch t lies between -2 and 2 (or its sign disagrees with the difference), meeting neither confirm nor reject."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
