import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    COMP = "depth"

    def _comp_value(row_val, key):
        if row_val is None:
            return np.nan
        if isinstance(row_val, float) and np.isnan(row_val):
            return np.nan
        d = row_val
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(COMP)
        if not isinstance(c, dict):
            return np.nan
        v = c.get(key)
        try:
            return float(v)
        except Exception:
            return np.nan

    def _raw_depth(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            raw = pd.to_numeric(df[flat], errors="coerce")
        elif "debug_info.components" in df.columns:
            raw = df["debug_info.components"].apply(lambda v: _comp_value(v, "last_history_value"))
            raw = pd.to_numeric(raw, errors="coerce")
        else:
            raw = pd.Series(np.nan, index=df.index)
        # Fallback from prices where the component is not recorded (sign only matters for the check).
        close = pd.to_numeric(df["close"], errors="coerce")
        hi = close.rolling(30, min_periods=30).max()
        vol = close.pct_change().rolling(30, min_periods=30).std()
        rec = (close / hi - 1.0) / vol.replace(0, np.nan)
        return raw.where(raw.notna(), rec)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            depth = _raw_depth(df)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            situ = depth < 0  # close below its 30-day closing high
            n_agree += int((active & situ & (fc < 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    threshold_txt = ("confirm: slope t >= 2 with deepest-minus-shallowest fifth < 0; "
                     "reject: slope t <= -2; inconclusive otherwise; at least 100 independent grid cases")
    reading = ("Grid cells are positions 0,10,20,... of each window with a full 10-bar return inside it; the coin's mean "
               "10-bar return is over all its grid cells in all windows; cases are grid cells with regime_trend == "
               "'choppy' and forecast != 0; slope t is the OLS t of excess return on forecast pooled over coins; "
               "fifths are floor(n/5) cases each, by forecast sorted stably; fewer than 100 cases is reported as "
               "not observable.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": "slope t of 10-bar excess return on forecast", "value": None,
                             "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"independent grid cases": 0, "active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a nonzero forecast are short bars with the close below "
                           "its 30-day closing high (agreement %s)." %
                           ("n/a, no active bars" if agreement is None else "%.3f" % agreement)),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    xs, ys_raw, coins_of = [], [], []
    coin_means = {}
    for coin, wins in bars.items():
        all_rets = []
        cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            rt = df["regime_trend"].astype(str).values if "regime_trend" in df.columns else np.array([""] * len(df))
            n = len(df)
            for t in range(0, n, H):
                if t + H >= n:
                    break
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                if rt[t] == "choppy" and np.isfinite(fc[t]) and fc[t] != 0:
                    cases.append((fc[t], r))
        if all_rets:
            m = float(np.mean(all_rets))
            coin_means[coin] = m
            for f, r in cases:
                xs.append(float(f))
                ys_raw.append(r - m)
                coins_of.append(coin)

    x = np.array(xs, dtype=float)
    y = np.array(ys_raw, dtype=float)
    n_cases = int(len(x))
    counts = {"independent grid cases": n_cases}

    slope = None
    tval = None
    if n_cases >= 3 and np.ptp(x) > 0:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        tval = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    diff = None
    sup_pass = None
    k = n_cases // 5
    if k >= 1:
        order = np.argsort(x, kind="mergesort")
        deep = y[order[:k]]
        shallow = y[order[-k:]]
        diff = float(np.mean(deep) - np.mean(shallow))
        sup_pass = bool(diff < 0)

    main = {"name": "OLS slope of 10-bar excess return on forecast (choppy grid cells)",
            "value": slope,
            "statistic": ({"name": "OLS slope t", "value": tval} if tval is not None else None),
            "threshold": threshold_txt}
    sup = {"name": "mean excess return, deepest fifth minus shallowest fifth", "value": diff, "passed": sup_pass}

    if n_cases < 100:
        status = "not observable"
        decided = "Only %d independent grid cases, under the plan's minimum of 100." % n_cases
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in the forecast), so no rule is met."
    elif tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is %.2f (>= 2) and the deepest-minus-shallowest difference is below 0." % tval
    elif tval <= -2:
        status = "rejected"
        decided = "The slope's t is %.2f (<= -2): deeper closes are followed by higher excess returns." % tval
    elif tval >= 2:
        status = "inconclusive"
        decided = "The slope's t is %.2f (>= 2) but the supporting check fails (difference not below 0)." % tval
    else:
        status = "inconclusive"
        decided = "The slope's t is %.2f, between -2 and 2." % tval

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
