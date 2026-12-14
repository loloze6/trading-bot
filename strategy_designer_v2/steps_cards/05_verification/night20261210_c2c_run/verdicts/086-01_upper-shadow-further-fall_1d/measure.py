import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    RAW = "debug_info.components.upper_wick.last_history_value"
    POST = "debug_info.components.upper_wick.post_pipeline_value"

    # ---------- 1. Situation check: a day with an upper shadow, short side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            o = pd.to_numeric(df["open"], errors="coerce")
            h = pd.to_numeric(df["high"], errors="coerce")
            l = pd.to_numeric(df["low"], errors="coerce")
            c = pd.to_numeric(df["close"], errors="coerce")
            # Rebuild the raw shadow from prices, used only where the raw value is not recorded.
            wick = h - np.maximum(o, c)
            rng_mean = (h - l).shift(1).rolling(30, min_periods=30).mean()
            wick_rel = wick / rng_mean.replace(0, np.nan)
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
                raw = raw.where(raw.notna(), wick_rel)
            else:
                raw = wick_rel
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            situ = (raw > 0) & (fc < 0)
            n_agree += int((active & situ).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "OLS slope of excess 3-day return on abs forecast"
    thr = "slope t <= -2 confirms (with supporting mean > 0); t >= +2 rejects; at least 50 non-overlapping cases"
    reading = ("All coins and windows present in the record are used; the size is abs(post_pipeline_value), "
               "falling back to abs(forecast) where it is missing; the coin's mean 3-day return is taken on every "
               "window's non-overlapping 3-bar grid over all its bars; a regime bar is regime_trend 'falling' and "
               "regime_agitation 'agitated'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"non-overlapping cases": 0},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars on a day with an upper "
                           "shadow, as the plan's situation requires." if n_active > 0
                           else "The record has no bar with a non-zero forecast."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    xs, ys = [], []
    for coin, wins in bars.items():
        grid_rets = []
        cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            post = (pd.to_numeric(df[POST], errors="coerce").values
                    if POST in df.columns else np.full(len(df), np.nan))
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H])) or c[i] == 0:
                    continue
                r = c[i + H] / c[i] - 1.0
                grid_rets.append(r)
                if rt[i] == "falling" and ra[i] == "agitated" and np.isfinite(fc[i]) and fc[i] < 0:
                    size = abs(post[i]) if np.isfinite(post[i]) else abs(fc[i])
                    cases.append((size, r))
        if not grid_rets:
            continue
        mean_r = float(np.mean(grid_rets))
        for size, r in cases:
            xs.append(size)
            ys.append(r - mean_r)

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n_cases = int(len(x))
    counts = {"non-overlapping cases": n_cases}
    sc_ok = {"agreement": float(agreement), "passed": True}

    if n_cases < 50:
        sup_val = float(np.mean(-(x / 10.0) * y)) if n_cases > 0 else None
        return {
            "status": "not observable",
            "situation_check": sc_ok,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": {"name": "mean excess gain of the short", "value": sup_val, "passed": None},
            "counts": counts,
            "decided_by": f"Only {n_cases} non-overlapping cases, fewer than the plan's minimum of 50.",
            "reading": reading,
        }

    gains = -(x / 10.0) * y
    sup_val = float(np.mean(gains))
    sup_pass = bool(sup_val > 0)

    slope = None
    t = None
    if np.std(x) > 0:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        if lr.stderr is not None and np.isfinite(lr.stderr) and lr.stderr > 0:
            t = float(lr.slope / lr.stderr)

    if t is None:
        status = "inconclusive"
        decided = "The slope's t cannot be computed (no spread in the forecast size), so neither rule is met."
    elif t <= -2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope's t is -2 or less and the short's mean excess gain is above 0."
        else:
            status = "inconclusive"
            decided = "The slope's t is -2 or less but the supporting check (mean excess gain above 0) fails."
    elif t >= 2:
        status = "rejected"
        decided = "The slope's t is +2 or more: longer shadows are followed by larger excess rises."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and +2."

    return {
        "status": status,
        "situation_check": sc_ok,
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": None if t is None else {"name": "OLS slope t", "value": t},
                         "threshold": thr},
        "supporting_check": {"name": "mean excess gain of the short", "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
