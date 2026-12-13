import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 7
    RAW = "debug_info.components.vwap_near.last_history_value"
    MIN_CASES = 30

    def _num(s):
        return pd.to_numeric(s, errors="coerce")

    # ---------- 1. Situation check: close below its 60-day VWAP, short side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = _num(df["forecast"]) if "forecast" in df.columns else pd.Series(np.nan, index=df.index)
            close = _num(df["close"])
            vol = _num(df["volume"])
            # recomputed VWAP (fallback where the component is not recorded), inside the window only
            pv = (close * vol).rolling(60, min_periods=60).sum()
            vv = vol.rolling(60, min_periods=60).sum()
            vwap = pv / vv.replace(0, np.nan)
            below_recomputed = close < vwap
            if RAW in df.columns:
                raw = _num(df[RAW])
            else:
                raw = pd.Series(np.nan, index=df.index)
            active = fc.notna() & (fc != 0)
            for i in np.where(active.values)[0]:
                r = raw.iloc[i]
                if pd.notna(r):
                    in_sit = r > 0
                elif pd.notna(vwap.iloc[i]):
                    in_sit = bool(below_recomputed.iloc[i])
                else:
                    continue  # no value to judge this bar: left out
                n_active += 1
                if in_sit and fc.iloc[i] < 0:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {
                "name": "OLS slope of 7-bar forward return minus coin mean on forecast",
                "value": None,
                "statistic": None,
                "threshold": "slope t >= 2 confirms, <= -2 rejects",
            },
            "supporting_check": None,
            "counts": {"independent cases": None},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are short bars with the close below its 60-day VWAP, as the Fidelity's situation and side require.",
            "reading": "Situation taken as a positive raw vwap_near value (close below the 60-bar VWAP), recomputed from closes and volumes where not recorded; side short (forecast < 0).",
        }

    # ---------- 2. Criterion ----------
    xs, ys = [], []
    for coin, wins in bars.items():
        # coin's mean 7-bar return over all windows (non-overlapping grid)
        all_rets = []
        per_window = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = _num(df["close"]).values
            n = len(df)
            grid = np.arange(0, n, H)
            for i in grid:
                if i + H < n and np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0:
                    all_rets.append(close[i + H] / close[i] - 1.0)
            per_window.append(df)
        if len(all_rets) == 0:
            continue
        drift = float(np.mean(all_rets))
        for df in per_window:
            close = _num(df["close"]).values
            fc = _num(df["forecast"]).values if "forecast" in df.columns else np.full(len(df), np.nan)
            trend = df["regime_trend"].astype(str).values
            agit = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in np.arange(0, n, H):
                if i + H >= n:
                    continue
                if not (trend[i] == "falling" and agit[i] == "agitated"):
                    continue
                if not np.isfinite(fc[i]) or fc[i] == 0:
                    continue
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0):
                    continue
                ret = close[i + H] / close[i] - 1.0
                xs.append(float(fc[i]))
                ys.append(ret - drift)

    n_cases = len(xs)
    x = np.array(xs, dtype=float)
    y = np.array(ys, dtype=float)

    slope = None
    t_slope = None
    if n_cases >= 3 and np.std(x) > 0:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        if lr.stderr is not None and np.isfinite(lr.stderr) and lr.stderr > 0:
            t_slope = float(lr.slope / lr.stderr)

    unusual_short = float(np.mean(-y)) if n_cases > 0 else None
    check_passed = None if unusual_short is None else bool(unusual_short > 0)

    if n_cases < MIN_CASES:
        status = "not observable"
        decided_by = f"Only {n_cases} independent cases, fewer than the plan's minimum of 30."
    elif t_slope is None:
        status = "inconclusive"
        decided_by = "The slope's t cannot be computed (no spread in the forecast), so neither the confirm nor the reject rule is met."
    elif t_slope >= 2 and check_passed:
        status = "confirmed"
        decided_by = "The slope's t is 2 or more, the mean unusual short move is above 0, with at least 30 independent cases."
    elif t_slope <= -2:
        status = "rejected"
        decided_by = "The slope's t is -2 or less with at least 30 cases: nearness to the VWAP is followed by relative rises."
    elif t_slope >= 2:
        status = "inconclusive"
        decided_by = "The slope's t is 2 or more but the supporting check fails (mean unusual short move not above 0)."
    else:
        status = "inconclusive"
        decided_by = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": {
            "name": "OLS slope of 7-bar forward return minus coin mean 7-bar return, on the forecast",
            "value": slope,
            "statistic": None if t_slope is None else {"name": "OLS slope t", "value": t_slope},
            "threshold": "slope t >= 2 (with check and >= 30 cases) confirms; slope t <= -2 (>= 30 cases) rejects",
        },
        "supporting_check": {
            "name": "mean unusual 7-bar move of the cases, short direction, above 0",
            "value": unusual_short,
            "passed": check_passed,
        },
        "counts": {"independent cases": int(n_cases)},
        "decided_by": decided_by,
        "reading": "Cases are the bars at positions 0, 7, 14, ... of each window with regime_trend falling, regime_agitation agitated, a non-zero forecast and a close 7 bars later in the same window; the coin's mean 7-bar return (also its normal drift for the check) is taken on the same grid over all its windows, and the situation check reads a positive raw vwap_near value as close below the VWAP (recomputed from prices where not recorded).",
    }
