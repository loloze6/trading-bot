import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 14
    RET_PERIOD = 28
    RAW_COL = "debug_info.components.up_share.last_history_value"

    # ---------- 1. Situation check (plan's Fidelity: 28-day return > 0, long side) ----------
    n_active = 0
    n_agree = 0
    n_active_uncomputable = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = (pd.to_numeric(d[RAW_COL], errors="coerce").to_numpy(dtype=float)
                   if RAW_COL in d.columns else np.full(len(d), np.nan))
            n = len(d)
            ret28 = np.full(n, np.nan)
            if n > RET_PERIOD:
                ret28[RET_PERIOD:] = close[RET_PERIOD:] / close[:-RET_PERIOD] - 1.0
            for i in range(n):
                if not np.isfinite(fc[i]) or fc[i] == 0:
                    continue
                if not np.isfinite(ret28[i]):
                    n_active_uncomputable += 1
                    continue
                n_active += 1
                in_situation = (ret28[i] > 0) and np.isfinite(raw[i]) and (raw[i] >= 0)
                if in_situation and fc[i] > 0:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    reading = ("Situation = recomputed 28-bar close-to-close return > 0 within the window with the up_share raw value "
               "recorded, side long (forecast > 0); active bars in a window's first 28 bars, where the return cannot be "
               "computed from recorded closes, are left out of the agreement; holding = the coin's mean 14-bar return "
               "on the non-overlapping grid (positions 0, 14, 28, ... of each window) over all its windows; the slope's "
               "t is the ordinary OLS t; top and bottom thirds are the n//3 highest and n//3 lowest forecasts after a "
               "stable sort; fewer than 200 in-regime grid cases gives 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active),
                       "active bars not checkable (first 28 bars)": int(n_active_uncomputable)},
            "decided_by": ("Fewer than 90 % of the active bars are long bars with a positive 28-day return and the "
                           "up-close share recorded: the config's forecast does not follow the plan's situation and side."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    # Holding: coin's mean 14-bar return over all windows, on the non-overlapping grid
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").to_numpy(dtype=float)
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0):
                    continue
                r = close[i + H] / close[i] - 1.0
                coin_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] > 0:
                    coin_cases.append((fc[i], r))
        if len(coin_rets) == 0:
            continue
        mu = float(np.mean(coin_rets))
        for f, r in coin_cases:
            rows.append((f, r - mu))

    n_cases = len(rows)
    counts = {"in-regime grid cases": int(n_cases)}
    threshold = "slope > 0 with t >= 2 (and top third above bottom third) confirms; slope < 0 with t <= -2 rejects"

    if n_cases < 200:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": "slope of 14-bar excess return on forecast (in-regime, grid, pooled)",
                             "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": f"Only {n_cases} in-regime grid cases, fewer than the 200 the plan requires.",
            "reading": reading,
        }

    x = np.array([r[0] for r in rows], dtype=float)
    y = np.array([r[1] for r in rows], dtype=float)
    if np.var(x) == 0:
        slope, t = 0.0, 0.0
    else:
        res = stats.linregress(x, y)
        slope = float(res.slope)
        t = float(res.slope / res.stderr) if res.stderr and res.stderr > 0 else 0.0

    order = np.argsort(x, kind="mergesort")
    k = n_cases // 3
    bottom = y[order[:k]]
    top = y[order[-k:]]
    top_mean = float(np.mean(top))
    bot_mean = float(np.mean(bottom))
    diff = top_mean - bot_mean
    check_passed = bool(diff > 0)
    counts["top third cases"] = int(k)
    counts["bottom third cases"] = int(k)

    if slope > 0 and t >= 2:
        if check_passed:
            status = "confirmed"
            decided = "The slope is positive with t >= 2 and the top third's mean excess return exceeds the bottom third's."
        else:
            status = "inconclusive"
            decided = "The slope is positive with t >= 2 but the supporting check fails (top third not above bottom third)."
    elif slope < 0 and t <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": "slope of 14-bar excess return on forecast (in-regime, grid, pooled)",
                         "value": slope,
                         "statistic": {"name": "OLS slope t", "value": t},
                         "threshold": threshold},
        "supporting_check": {"name": "mean excess return, top third minus bottom third of forecasts",
                             "value": diff, "passed": check_passed},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
