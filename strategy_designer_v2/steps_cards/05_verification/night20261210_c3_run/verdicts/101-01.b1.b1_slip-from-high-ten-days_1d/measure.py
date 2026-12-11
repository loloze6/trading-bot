import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    COMP = "slip"
    FLAT_COL = "debug_info.components.%s.last_history_value" % COMP

    def _raw_from_obj(obj):
        if obj is None:
            return np.nan
        if isinstance(obj, float) and np.isnan(obj):
            return np.nan
        if isinstance(obj, str):
            try:
                obj = json.loads(obj)
            except Exception:
                return np.nan
        if not isinstance(obj, dict):
            return np.nan
        c = obj.get(COMP)
        if isinstance(c, dict):
            v = c.get("last_history_value", np.nan)
        else:
            v = obj.get(COMP + ".last_history_value", np.nan)
        try:
            return float(v)
        except Exception:
            return np.nan

    def _raw_series(df):
        if FLAT_COL in df.columns:
            raw = pd.to_numeric(df[FLAT_COL], errors="coerce")
        elif "debug_info.components" in df.columns:
            raw = df["debug_info.components"].apply(_raw_from_obj).astype(float)
        else:
            raw = pd.Series(np.nan, index=df.index)
        # Fallback from prices where the component is not recorded, inside the window only.
        close = pd.to_numeric(df["close"], errors="coerce")
        hi = close.rolling(20, min_periods=20).max()
        sd = close.pct_change().rolling(30, min_periods=30).std()
        recomputed = (close - hi) / hi / sd
        return raw.where(raw.notna(), recomputed)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            raw = _raw_series(df)
            active = fc != 0
            situation = raw < 0  # close below its 20-day high close, in usual moves
            agree = active & situation & (fc < 0)  # expected side: short
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.9)

    main_name = "OLS slope of y (10-bar return minus coin's mean 10-bar return) on x = -forecast"
    threshold = "confirm: slope t <= -2 with supporting check; reject: slope t >= +2; otherwise inconclusive; at least 30 grid cases"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on short side": int(n_agree)},
            "decided_by": "Fewer than 90% of the bars with a nonzero forecast are short bars where the close sits below its 20-day high close (raw slip < 0), so the config does not do what the plan's Fidelity states.",
            "reading": "Situation taken as raw slip component below 0 (close below 20-day high close), side short; regime not part of this check.",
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
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            n = len(df)
            for t in range(0, n, H):
                if t + H >= n:
                    continue
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                f = fc[t]
                if rt[t] == "rising" and ra[t] == "calm" and np.isfinite(f) and f < 0:
                    coin_cases.append((-float(f), r))
        if not grid_rets:
            continue
        mu = float(np.mean(grid_rets))
        for x, r in coin_cases:
            xs.append(x)
            ys.append(r - mu)

    xs = np.asarray(xs, dtype=float)
    ys = np.asarray(ys, dtype=float)
    n_cases = int(len(xs))
    counts = {"independent grid cases": n_cases}
    reading = ("Cases are grid bars (positions 0,10,20,... of each window) with a 10-bar forward close inside the window; "
               "the coin's mean 10-bar return uses the same grid over all its windows pooled; the plan's 'fewer than 30 "
               "independent grid cases' is applied as the minimum count (not observable); median split uses x strictly above the median.")

    slope, tval = None, None
    if n_cases >= 3 and np.ptp(xs) > 0:
        lr = stats.linregress(xs, ys)
        slope = float(lr.slope)
        tval = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    sup_val, sup_pass = None, None
    if n_cases > 0:
        med = np.median(xs)
        hi_mask = xs > med
        if hi_mask.sum() > 0:
            sup_val = float(np.mean(ys[hi_mask]))
            sup_pass = bool(sup_val < 0)
        else:
            sup_pass = False
    counts["cases with x above median"] = int((xs > np.median(xs)).sum()) if n_cases > 0 else 0

    main = {
        "name": main_name,
        "value": slope,
        "statistic": {"name": "OLS slope t", "value": tval} if tval is not None else None,
        "threshold": threshold,
    }
    supporting = {"name": "mean y among cases with x above median x below 0", "value": sup_val, "passed": sup_pass}
    sc = {"agreement": (float(agreement) if agreement is not None else None), "passed": True}

    if n_cases < 30:
        status = "not observable"
        decided = "Fewer than 30 independent grid cases (%d), the plan's minimum count, so the data could not show the idea." % n_cases
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in x), so the result meets neither the confirm nor the reject rule."
    elif tval <= -2:
        if sup_pass:
            status = "confirmed"
            decided = "Slope t <= -2 and the mean y of the cases above the median x is below 0: deeper slips are followed by larger falls than the coin's drift."
        else:
            status = "inconclusive"
            decided = "Slope t <= -2 but the supporting check fails (mean y above the median x is not below 0), which the plan calls inconclusive."
    elif tval >= 2:
        status = "rejected"
        decided = "Slope t >= +2: deeper slips are followed by better 10-day returns than shallow ones."
    else:
        status = "inconclusive"
        decided = "Slope t lies between -2 and +2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
