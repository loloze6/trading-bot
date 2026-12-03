import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    RAW = "debug_info.components.scaled_rise.last_history_value"

    # ---------- 1. Situation check ----------
    # Situation: the day's rise scaled by the 30-day std of daily returns (raw value > 0); side: long.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            ret1 = close / close.shift(1) - 1.0
            vol = ret1.rolling(30, min_periods=30).std()
            recomputed = ret1 / vol
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
                raw = raw.where(raw.notna(), recomputed)
            else:
                raw = recomputed
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw > 0) & (fc > 0)
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "slope of 10-day forward return minus normal drift on forecast, rising-calm grid bars"
    threshold = "confirm if slope t >= 2 and supporting check passes; reject if slope t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("No active bars: the config never takes the long position on up days the plan's situation describes."
                           if n_active == 0 else
                           "Fewer than 90% of active bars are up days (positive scaled one-day return) with a long forecast, as the plan's situation and side require."),
            "reading": "none",
        }

    # ---------- 2. Criterion ----------
    xs, ys = [], []
    for coin, wins in bars.items():
        grid_rets = []
        rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy()
            tr = df["regime_trend"].astype(str).to_numpy()
            ag = df["regime_agitation"].astype(str).to_numpy()
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                if tr[i] == "rising" and ag[i] == "calm" and np.isfinite(fc[i]):
                    rows.append((fc[i], r))
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))
        for f, r in rows:
            xs.append(float(f))
            ys.append(r - drift)

    x = np.array(xs, dtype=float)
    y = np.array(ys, dtype=float)
    n_regime = int(len(x))
    pos = x > 0
    n_pos = int(pos.sum())

    slope = None
    t = None
    if n_regime >= 3 and np.ptp(x) > 0:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        t = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    sup_val = float(np.mean(y[pos])) if n_pos > 0 else None
    sup_pass = (sup_val > 0) if sup_val is not None else None

    counts = {"grid bars in the regime": n_regime, "grid bars in the regime with a forecast above 0": n_pos}
    reading = ("The normal drift is each coin's mean 10-bar return on the non-overlapping grid of all its windows (all regimes); "
               "the slope is a pooled OLS with intercept over all coins' rising-calm grid bars with a full 10-bar forward return; "
               "the supporting check uses those same regime grid bars with forecast above 0; "
               "the plan's 'too few cases' rule is reported as 'not observable' per the workflow.")

    result = {
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": ({"name": "OLS slope t", "value": t} if t is not None else None),
                         "threshold": threshold},
        "supporting_check": {"name": "mean 10-day return minus drift on grid bars with forecast > 0",
                             "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "reading": reading,
    }

    if n_regime < 100 or n_pos < 30:
        result["status"] = "not observable"
        result["decided_by"] = ("Minimum counts not reached: the plan needs at least 100 grid bars in the regime "
                                "with at least 30 carrying a forecast above 0.")
        return result

    if t is None:
        result["status"] = "inconclusive"
        result["decided_by"] = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t >= 2 and sup_pass:
        result["status"] = "confirmed"
        result["decided_by"] = "The slope's t is 2 or more and the supporting check passes."
    elif t <= -2:
        result["status"] = "rejected"
        result["decided_by"] = "The slope's t is -2 or less."
    elif t >= 2:
        result["status"] = "inconclusive"
        result["decided_by"] = "A positive slope with t of 2 or more but a failed supporting check is inconclusive."
    else:
        result["status"] = "inconclusive"
        result["decided_by"] = "The slope's t lies between -2 and 2, which the plan calls inconclusive."
    return result
