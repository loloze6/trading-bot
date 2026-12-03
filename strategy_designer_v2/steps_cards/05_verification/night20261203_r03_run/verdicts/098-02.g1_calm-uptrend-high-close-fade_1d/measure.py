import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 2
    RAW = "debug_info.components.close_loc.last_history_value"

    # ---------- 1. Situation check ----------
    # Situation (regime excluded, checked by code): the close's location in the day's
    # range, graded continuously (0 at the low, 1 at the high); expected side: short,
    # i.e. a short on bars whose close sits above the low (location > 0).
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            hi = pd.to_numeric(df["high"], errors="coerce")
            lo = pd.to_numeric(df["low"], errors="coerce")
            cl = pd.to_numeric(df["close"], errors="coerce")
            rng = hi - lo
            loc_px = pd.Series(np.where(rng > 0, (cl - lo) / rng.replace(0, np.nan), np.nan))
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
                loc = raw.where(raw.notna(), loc_px)
            else:
                loc = loc_px
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (fc < 0) & (loc > 0)
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)

    main_name = "OLS slope of 2-bar excess return on short size (-forecast), rising calm grid bars"
    threshold = "confirm: slope < 0 with t <= -2 and top-third mean excess < 0; reject: slope > 0 with t >= +2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the active bars are short bars with the close above the day's low, "
                           "so the forecast does not express the plan's short graded by close location"
                           if n_active > 0 else "The record holds no active bar, so the forecast never takes the plan's short."),
            "reading": "none",
        }

    # ---------- 2. Criterion ----------
    xs, ys = [], []
    for coin, wins in bars.items():
        # coin's normal 2-bar drift: mean of non-overlapping 2-bar returns over all windows
        all_rets = []
        cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            cl = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            tr = df["regime_trend"].astype(str).values
            ag = df["regime_agitation"].astype(str).values
            n = len(df)
            for t in range(0, n - H, H):
                if not (np.isfinite(cl[t]) and np.isfinite(cl[t + H]) and cl[t] > 0):
                    continue
                r = cl[t + H] / cl[t] - 1.0
                all_rets.append(r)
                if tr[t] == "rising" and ag[t] == "calm" and np.isfinite(fc[t]):
                    cases.append((-fc[t], r))
        if not all_rets:
            continue
        drift = float(np.mean(all_rets))
        for s, r in cases:
            xs.append(float(s))
            ys.append(float(r - drift))

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n_cases = int(len(x))

    k_top = int(np.ceil(n_cases / 3.0)) if n_cases > 0 else 0
    if k_top > 0:
        order = np.argsort(-x, kind="mergesort")
        top_y = y[order[:k_top]]
        top_mean = float(np.mean(top_y))
    else:
        top_mean = None

    slope = None
    t_stat = None
    if n_cases >= 3 and np.ptp(x) > 0:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        t_stat = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    supp_passed = (top_mean is not None and top_mean < 0)
    counts = {"independent grid cases in the regime": n_cases, "cases in the top third": k_top}
    reading = ("The grid uses every 2nd row from each window's first row; cases are rising-calm grid bars with a "
               "non-missing forecast (forecast 0 included as short size 0); the normal drift is the coin's mean "
               "non-overlapping 2-bar return over all its windows; the top third is the ceil(n/3) cases with the "
               "largest short size; the slope's t is the ordinary OLS t pooled over all coins; too few cases gives "
               "'not observable'.")

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "OLS slope t", "value": t_stat} if t_stat is not None else None),
            "threshold": threshold}
    supp = {"name": "mean excess 2-bar return of the top third of short size", "value": top_mean,
            "passed": bool(supp_passed) if top_mean is not None else None}

    if n_cases < 100 or k_top < 30:
        status = "not observable"
        decided = ("The plan's minimum of 100 independent grid cases in the regime with at least 30 in the top "
                   "third is not reached (%d cases, %d in the top third)." % (n_cases, k_top))
    elif t_stat is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in short size), so no confirm or reject rule is met."
    elif slope < 0 and t_stat <= -2:
        if supp_passed:
            status = "confirmed"
            decided = "The slope is negative with t <= -2 and the top-third mean excess return is below 0 (confirm rule)."
        else:
            status = "inconclusive"
            decided = "The slope has t <= -2 but the top-third mean excess return is not below 0 (inconclusive rule)."
    elif slope > 0 and t_stat >= 2:
        status = "rejected"
        decided = "The slope is positive with t >= +2: larger shorts are followed by larger rises (reject rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and +2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
