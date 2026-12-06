import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    BAND = 2.0
    MIN_PER_THIRD = 30

    def _wkey(w):
        s = "".join(ch for ch in str(w) if ch.isdigit())
        return (int(s) if s else 0, str(w))

    # ---------- 1. Situation check: up day (close > open), long side ----------
    n_active = 0
    n_agree = 0
    for coin in sorted(bars.keys()):
        for w in sorted(bars[coin].keys(), key=_wkey):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            if "timestamp" in df.columns:
                df = df.sort_values("timestamp", kind="mergesort")
            f = pd.to_numeric(df["forecast"], errors="coerce")
            o = pd.to_numeric(df["open"], errors="coerce")
            c = pd.to_numeric(df["close"], errors="coerce")
            active = f.notna() & (f != 0)
            situation = (c > o) & o.notna() & c.notna()
            agree = active & situation & (f > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)
    situation_check = {"agreement": None if agreement is None else float(agreement), "passed": passed}

    main_name = "Excess 3-day return, top third minus bottom third of forecast among cases"
    main_threshold = "Welch t >= 2 confirms (with supporting check); Welch t <= -2 rejects; at least 30 cases in each third"
    sup_name = "Forecast-weighted mean excess 3-day return of cases above 0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": situation_check,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars on up days, long": int(n_agree)},
            "decided_by": "Fewer than 90 % of the bars with a non-zero forecast are up days (close above open) with a long forecast, so the config does not do what the plan's situation and side say.",
            "reading": "The situation is read as close strictly above open, computed from prices because the detector's components are not recorded; the expected side is long.",
        }

    # ---------- 2. Criterion ----------
    case_f = []
    case_ex = []
    for coin in sorted(bars.keys()):
        windows = sorted(bars[coin].keys(), key=_wkey)
        # coin's mean 3-day return over all windows (non-overlapping grid 0, 3, 6, ...)
        grid_rets = []
        prepared = []
        for w in windows:
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            if "timestamp" in df.columns:
                df = df.sort_values("timestamp", kind="mergesort")
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            n = len(c)
            for p in range(0, n - H, H):
                r = c[p + H] / c[p] - 1.0
                if np.isfinite(r):
                    grid_rets.append(r)
            prepared.append((c, f))
        if not grid_rets:
            continue
        coin_mean = float(np.mean(grid_rets))

        for c, f in prepared:
            n = len(c)
            # bets: rise of the forecast on the long side of >= BAND from its lowest level since last bet
            is_bet = np.zeros(n, dtype=bool)
            low = 0.0
            for i in range(n):
                fi = f[i]
                if not np.isfinite(fi) or fi <= 0:
                    low = 0.0
                    continue
                if fi - low >= BAND:
                    is_bet[i] = True
                    low = fi
                else:
                    low = min(low, fi)
            # once per 3-bar grid cell: first bet in the cell
            for start in range(0, n, H):
                idx = None
                for i in range(start, min(start + H, n)):
                    if is_bet[i]:
                        idx = i
                        break
                if idx is None or idx + H >= n:
                    continue
                r = c[idx + H] / c[idx] - 1.0
                if not np.isfinite(r):
                    continue
                case_f.append(float(f[idx]))
                case_ex.append(float(r - coin_mean))

    case_f = np.array(case_f, dtype=float)
    case_ex = np.array(case_ex, dtype=float)
    n_cases = len(case_f)
    k = n_cases // 3

    if n_cases > 0:
        order = np.argsort(case_f, kind="mergesort")
        bottom = case_ex[order[:k]] if k > 0 else np.array([])
        top = case_ex[order[n_cases - k:]] if k > 0 else np.array([])
    else:
        bottom = np.array([])
        top = np.array([])

    wsum = float(np.sum(case_f)) if n_cases > 0 else 0.0
    sup_val = float(np.sum(case_f * case_ex) / wsum) if wsum > 0 else None
    sup_pass = None if sup_val is None else bool(sup_val > 0)

    counts = {
        "cases": int(n_cases),
        "cases in top third": int(len(top)),
        "cases in bottom third": int(len(bottom)),
    }
    reading = ("Cases are pooled over all coins and windows, each case taken as the first bet bar (forecast rise of at least 2 "
               "from its lowest long level since the last bet, reset at 0) in each 3-bar grid cell from the window's first row, "
               "and the thirds are the n//3 lowest and n//3 highest forecasts after a stable sort, ties split by coin and time order; "
               "fewer than 30 cases in a third is reported as not observable.")

    if len(top) < MIN_PER_THIRD or len(bottom) < MIN_PER_THIRD:
        return {
            "status": "not observable",
            "situation_check": situation_check,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_threshold},
            "supporting_check": {"name": sup_name, "value": sup_val, "passed": sup_pass},
            "counts": counts,
            "decided_by": "Fewer than 30 cases in the top or the bottom third of forecast, the plan's minimum count.",
            "reading": reading,
        }

    diff = float(np.mean(top) - np.mean(bottom))
    t_res = stats.ttest_ind(top, bottom, equal_var=False)
    t = float(t_res.statistic)

    if np.isfinite(t) and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "Welch t of top minus bottom third is 2 or more and the forecast-weighted mean excess return is above 0."
    elif np.isfinite(t) and t <= -2:
        status = "rejected"
        decided = "Welch t of top minus bottom third is -2 or less."
    elif np.isfinite(t) and t >= 2:
        status = "inconclusive"
        decided = "Welch t of top minus bottom third is 2 or more but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "Welch t of top minus bottom third lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": situation_check,
        "main_measure": {
            "name": main_name,
            "value": diff,
            "statistic": {"name": "Welch t", "value": t},
            "threshold": main_threshold,
        },
        "supporting_check": {"name": sup_name, "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
