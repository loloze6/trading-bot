import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    MIN_CASES = 30

    # ---------- 1. Situation check ----------
    # Fidelity: in a rising agitated market, the close is higher than 3 days ago.
    # The outcome is a rise, so the side is long.
    # The regime is checked elsewhere. Here: close[t] > close[t-3] in the same window, and forecast > 0.
    n_active_eval = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            up3 = close / close.shift(3) - 1.0
            active = fc.notna() & (fc != 0)
            # Bars whose close 3 bars earlier is not in the window cannot be evaluated: left out.
            evaluable = active & up3.notna()
            n_active_eval += int(evaluable.sum())
            n_agree += int((evaluable & (up3 > 0) & (fc > 0)).sum())
    agreement = (n_agree / n_active_eval) if n_active_eval > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    reading_situation = ("the situation is close[t] > close[t-3] inside the same window "
                         "(PriceEvolutionOnPeriod(3) > 0, recomputed from prices because the detector's "
                         "components are not recorded); active bars without 3 earlier bars in their window "
                         "are left out of the agreement")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": n_active_eval},
            "decided_by": ("fewer than 90% of the active bars are bars where the close is above its value "
                           "3 bars earlier with a positive (long) forecast"
                           if agreement is not None else
                           "no active bar could be checked against the plan's situation"),
            "reading": reading_situation,
        }

    # ---------- 2. Criterion ----------
    case_rows = []  # (coin, forecast, ret5)
    coin_grid_rets = {}
    for coin, wins in bars.items():
        rets_all = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                rets_all.append(r)
                f = fc[i]
                if np.isfinite(f) and f > 0:
                    case_rows.append((coin, float(f), float(r)))
        coin_grid_rets[coin] = rets_all

    coin_mean = {c: (float(np.mean(v)) if len(v) > 0 else np.nan) for c, v in coin_grid_rets.items()}

    xs, ys = [], []
    for coin, f, r in case_rows:
        m = coin_mean.get(coin, np.nan)
        if np.isfinite(m):
            xs.append(f)
            ys.append(r - m)
    xs = np.asarray(xs, dtype=float)
    ys = np.asarray(ys, dtype=float)
    n_cases = int(len(xs))

    reading = (reading_situation + "; the cases are pooled over all coins on each window's own 5-bar grid "
               "from its first row; a grid bar whose bar 5 bars later is outside the window is dropped; "
               "the coin's mean 5-bar return is taken over all its grid bars of all windows; the slope's t is "
               "the OLS slope over its standard error; the thirds are the floor(n/3) cases with the highest and "
               "lowest forecast after a stable sort, so ties are broken by record order; fewer than 30 cases is "
               "reported as not observable, as the workflow requires")

    main = {
        "name": "t of the slope of the excess 5-bar return on the forecast",
        "value": None,
        "statistic": None,
        "threshold": "t >= 2 confirms (with a positive top-minus-bottom-third difference); t <= -2 rejects",
    }
    supp = {"name": "mean excess 5-bar return, top third minus bottom third of the forecast",
            "value": None, "passed": None}
    counts = {"cases": n_cases}

    if n_cases < MIN_CASES:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": main,
            "supporting_check": supp,
            "counts": counts,
            "decided_by": f"fewer than 30 cases ({n_cases}), the plan's minimum count, so the data could not show the idea",
            "reading": reading,
        }

    # OLS slope and its t
    if np.ptp(xs) == 0:
        slope = None
        t_slope = None
    else:
        lr = stats.linregress(xs, ys)
        slope = float(lr.slope)
        t_slope = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    main["value"] = t_slope
    main["statistic"] = {"name": "OLS slope t", "value": t_slope} if t_slope is not None else None
    main["slope"] = slope

    # Supporting check: top third minus bottom third
    order = np.argsort(xs, kind="mergesort")
    k = n_cases // 3
    if k >= 1:
        bottom = ys[order[:k]]
        top = ys[order[-k:]]
        diff = float(np.mean(top) - np.mean(bottom))
        supp["value"] = diff
        supp["passed"] = bool(diff > 0)
    counts["cases per third"] = int(k)

    if t_slope is None:
        status = "inconclusive"
        decided = "the slope's t cannot be computed (the forecast does not vary), so it meets neither the confirm nor the reject rule"
    elif t_slope >= 2 and supp["passed"] is True:
        status = "confirmed"
        decided = "the slope's t is 2 or more and the top-minus-bottom-third difference is positive"
    elif t_slope <= -2:
        status = "rejected"
        decided = "the slope's t is -2 or less"
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "the slope's t is 2 or more but the top-minus-bottom-third check fails, which the plan calls inconclusive"
    else:
        status = "inconclusive"
        decided = "the slope's t is between -2 and 2, which the plan calls inconclusive"

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
