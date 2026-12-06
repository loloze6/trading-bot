import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    MIN_PER_HALF = 40

    def _win_key(w):
        try:
            return int(str(w).lstrip("w"))
        except Exception:
            return str(w)

    # ---------- 1. Situation check: close above the close 3 bars earlier, long side ----------
    n_active = 0
    n_agree = 0
    for coin in sorted(bars.keys()):
        for w in sorted(bars[coin].keys(), key=_win_key):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ret3 = np.full(len(df), np.nan)
            if len(df) > 3:
                ret3[3:] = close[3:] / close[:-3] - 1.0
            # Active bars where ret3 can be computed inside the window.
            mask = np.isfinite(fc) & (fc != 0) & np.isfinite(ret3)
            n_active += int(mask.sum())
            n_agree += int((mask & (ret3 > 0) & (fc > 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "Welch t of excess 5-bar forward return, top half minus bottom half of positive forecast"
    threshold_txt = "confirm if t >= 2 and top-half mean excess > 0; reject if t <= -2; else inconclusive; at least 40 cases per half"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active)},
            "decided_by": ("Fewer than 90% of active bars are long bars where the close is above the close 3 bars earlier"
                           if n_active > 0 else "No active bars with a computable 3-bar return: the situation cannot be matched"),
            "reading": "The situation is the 3-bar close-to-close return above 0 recomputed from closes inside each window, on the long side; active bars in a window's first 3 rows (no prior close in the window) are left out of the check.",
        }

    # ---------- 2. Criterion ----------
    cases = []  # (forecast, excess_return, coin, window_key, position)
    for coin in sorted(bars.keys()):
        grid_rets = []
        coin_cases = []
        for w in sorted(bars[coin].keys(), key=_win_key):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            n = len(df)
            for p in range(0, n, H):
                if p + H >= n:
                    break
                c0, c1 = close[p], close[p + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                if np.isfinite(fc[p]) and fc[p] > 0:
                    coin_cases.append((float(fc[p]), r, coin, _win_key(w), p))
        if len(grid_rets) == 0:
            continue
        mean_coin = float(np.mean(grid_rets))
        for f, r, c, wk, p in coin_cases:
            cases.append((f, r - mean_coin, c, str(wk), p))

    # Deterministic rank split: sort by forecast, ties broken by coin, window, position.
    cases.sort(key=lambda x: (x[0], x[2], x[3], x[4]))
    n_cases = len(cases)
    half = n_cases // 2
    bottom = np.array([c[1] for c in cases[:half]], dtype=float)
    top = np.array([c[1] for c in cases[n_cases - half:]], dtype=float) if half > 0 else np.array([], dtype=float)

    counts = {
        "cases": int(n_cases),
        "top-half cases": int(len(top)),
        "bottom-half cases": int(len(bottom)),
    }

    reading = ("Situation checked as the 3-bar close return above 0 inside each window (first 3 rows of a window left out); "
               "cases are pooled over all coins and split into halves by rank of the forecast (ties broken by coin, window and bar order, "
               "the middle case dropped when the count is odd); each coin's mean 5-bar return is taken on the same non-overlapping grid over all its windows.")

    top_mean = float(np.mean(top)) if len(top) > 0 else None
    bot_mean = float(np.mean(bottom)) if len(bottom) > 0 else None
    diff = (top_mean - bot_mean) if (top_mean is not None and bot_mean is not None) else None

    t_val = None
    if len(top) >= 2 and len(bottom) >= 2:
        t_res = stats.ttest_ind(top, bottom, equal_var=False)
        t_val = float(t_res.statistic) if np.isfinite(t_res.statistic) else None

    sup_passed = None if top_mean is None else bool(top_mean > 0)
    supporting = {"name": "mean excess 5-bar return of top-half cases above 0", "value": top_mean, "passed": sup_passed}
    main = {
        "name": main_name,
        "value": diff,
        "statistic": {"name": "Welch t", "value": t_val} if t_val is not None else None,
        "threshold": threshold_txt,
    }
    sit = {"agreement": agreement, "passed": True}

    if len(top) < MIN_PER_HALF or len(bottom) < MIN_PER_HALF:
        return {
            "status": "not observable",
            "situation_check": sit,
            "main_measure": main,
            "supporting_check": supporting,
            "counts": counts,
            "decided_by": "The plan's minimum of 40 cases in each half is not reached.",
            "reading": reading,
        }

    if t_val is None:
        status = "inconclusive"
        decided = "The Welch t could not be computed (zero variance), so neither the confirm nor the reject rule is met."
    elif t_val >= 2 and sup_passed:
        status = "confirmed"
        decided = "Welch t of 2 or more (top minus bottom half) and the top-half mean excess return is above 0."
    elif t_val <= -2:
        status = "rejected"
        decided = "Welch t of -2 or less: wider stretches are followed by smaller rises than narrow ones."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "Welch t of 2 or more but the top-half mean excess return is at or below 0."
    else:
        status = "inconclusive"
        decided = "Welch t between -2 and 2."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
