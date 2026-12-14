import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 2
    COMP = "close_loc"
    MIN_CASES = 100

    def _parse_components(val):
        if isinstance(val, dict):
            return val
        if isinstance(val, str):
            try:
                v = json.loads(val)
                return v if isinstance(v, dict) else {}
            except Exception:
                return {}
        return {}

    def _raw_component(df):
        n = len(df)
        raw = pd.Series(np.nan, index=df.index, dtype=float)
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            raw = pd.to_numeric(df[flat], errors="coerce")
        elif "debug_info.components" in df.columns:
            vals = []
            for v in df["debug_info.components"].values:
                d = _parse_components(v)
                c = d.get(COMP, {}) if isinstance(d, dict) else {}
                x = c.get("last_history_value", np.nan) if isinstance(c, dict) else np.nan
                try:
                    vals.append(float(x))
                except Exception:
                    vals.append(np.nan)
            raw = pd.Series(vals, index=df.index, dtype=float)
        # recompute from prices where not recorded
        hi = pd.to_numeric(df["high"], errors="coerce")
        lo = pd.to_numeric(df["low"], errors="coerce")
        cl = pd.to_numeric(df["close"], errors="coerce")
        rng = (hi - lo).where((hi - lo) > 0)
        loc = (cl - lo) / rng
        raw = raw.where(raw.notna(), loc)
        return raw

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            raw = _raw_component(df)
            active = fc != 0
            situ = (raw > 0) & (fc < 0)  # close above the day's low, short side
            n_active += int(active.sum())
            n_agree += int((active & situ).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    reading = ("The situation is a close above the day's low (raw close location > 0, recomputed from prices where "
               "not recorded) with a short forecast; 'cases of one day summed' is read as an OLS slope of excess "
               "return on |forecast| with standard errors clustered by UTC day (deviations summed per day); the coin's "
               "mean 2-bar return is the mean over its non-overlapping grid returns in all windows; the top third is the "
               "ceil(n/3) cases with the largest |forecast| (stable sort); the plan's 100-case minimum is read as the "
               "number of grid cases and, per the workflow, its failure gives 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars with the close above "
                           "the day's low, so the config does not trade the plan's graded short on close location."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            cl = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            n = len(df)
            for t in range(0, n - H, H):
                if not (np.isfinite(cl[t]) and np.isfinite(cl[t + H]) and cl[t] > 0):
                    continue
                r = cl[t + H] / cl[t] - 1.0
                coin_rets.append(r)
                if rt[t] == "choppy" and ra[t] == "agitated" and fc[t] != 0:
                    coin_cases.append((ts.iloc[t].floor("D"), abs(float(fc[t])), r))
        if coin_rets and coin_cases:
            mu = float(np.mean(coin_rets))
            for d, a, r in coin_cases:
                rows.append({"day": d, "size": a, "excess": r - mu, "coin": coin})

    cases = pd.DataFrame(rows, columns=["day", "size", "excess", "coin"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"independent cases": n_cases, "days": n_days}

    main = {"name": "t of the slope of 2-bar excess return on |forecast|",
            "value": None,
            "statistic": None,
            "threshold": "confirm if t <= -2 (with top third mean excess < 0); reject if t >= +2"}
    sup = {"name": "mean excess 2-bar return of the top third of |forecast|", "value": None, "passed": None}

    if n_cases < MIN_CASES:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": passed},
            "main_measure": main,
            "supporting_check": sup,
            "counts": counts,
            "decided_by": "Fewer than 100 independent cases across all coins and windows (%d)." % n_cases,
            "reading": reading,
        }

    x = cases["size"].values.astype(float)
    y = cases["excess"].values.astype(float)
    X = np.column_stack([np.ones(n_cases), x])
    t_slope = None
    slope = None
    try:
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        slope = float(beta[1])
        resid = y - X @ beta
        scores = X * resid[:, None]
        sdf = pd.DataFrame(scores, columns=["a", "b"])
        sdf["day"] = cases["day"].values
        g = sdf.groupby("day")[["a", "b"]].sum().values
        G = g.shape[0]
        meat = g.T @ g
        K = 2
        corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - K)) if G > 1 else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        t_slope = float(slope / se) if np.isfinite(se) and se > 0 else None
    except np.linalg.LinAlgError:
        t_slope = None

    order = np.argsort(-x, kind="stable")
    k = int(np.ceil(n_cases / 3.0))
    top_mean = float(np.mean(y[order[:k]])) if k > 0 else None
    sup_pass = (top_mean is not None) and (top_mean < 0)
    sup = {"name": "mean excess 2-bar return of the top third of |forecast|",
           "value": top_mean, "passed": bool(sup_pass)}
    counts["top third cases"] = k

    main["value"] = t_slope
    main["statistic"] = {"name": "day-clustered OLS slope t", "value": t_slope} if t_slope is not None else None
    main["slope"] = slope

    if t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in |forecast|), so no rule is met."
    elif t_slope <= -2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is -2 or less and the top third's mean excess return is negative."
    elif t_slope >= 2:
        status = "rejected"
        decided = "The slope's t is +2 or more: closes nearer the high are followed by relatively higher prices."
    elif t_slope <= -2:
        status = "inconclusive"
        decided = "The slope's t is -2 or less but the top third's mean excess return is at or above 0."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and +2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
