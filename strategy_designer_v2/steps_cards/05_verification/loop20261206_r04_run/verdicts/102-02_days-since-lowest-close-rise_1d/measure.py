import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    RAW = "debug_info.components.days_since_low.last_history_value"
    MIN_CASES = 100

    # ---------- 1. Situation check: does the forecast do what the Fidelity says? ----------
    # Situation: the days since the lowest of the last 30 closes are known (raw value 30 - k, k in 0..29).
    # Expected side: long (outcome: price rises).
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            active = fc.notna() & (fc != 0)
            situation = raw.notna() & (raw >= 0.0) & (raw <= 30.0 + 1e-9)
            on_side = fc > 0
            n_active += int(active.sum())
            n_agree += int((active & situation & on_side).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "OLS slope of excess 5-bar forward return on forecast"
    threshold = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the active bars (forecast not 0) carry a valid days-since-30-day-closing-low "
                           "value with a long (positive) forecast, so the config does not do what the plan's situation "
                           "and long side say."
                           if n_active > 0 else
                           "The record has no active bar (forecast never non-zero), so the plan's situation is never traded."),
            "reading": "none",
        }

    # ---------- 2. Criterion ----------
    xs, ys = [], []
    for coin, wins in bars.items():
        # coin's mean 5-bar return over all its windows, on the non-overlapping grid
        all_rets = []
        per_window = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            n = len(close)
            grid = np.arange(0, n, H)
            grid = grid[grid + H < n]
            r = close[grid + H] / close[grid] - 1.0 if len(grid) else np.array([])
            ok = np.isfinite(r)
            all_rets.extend(r[ok].tolist())
            per_window.append((df, grid, r))
        if len(all_rets) == 0:
            continue
        coin_mean = float(np.mean(all_rets))
        for df, grid, r in per_window:
            if len(grid) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            tr = df["regime_trend"].astype(str).to_numpy()
            ag = df["regime_agitation"].astype(str).to_numpy()
            for i, t in enumerate(grid):
                if tr[t] != "falling" or ag[t] != "agitated":
                    continue
                if not (np.isfinite(r[i]) and np.isfinite(fc[t])):
                    continue
                xs.append(fc[t])
                ys.append(r[i] - coin_mean)

    n_cases = len(xs)
    counts = {"grid cases inside the regime": n_cases}
    reading = ("A case is a falling-agitated bar (record's regime columns) at positions 0, 5, 10, ... of each window "
               "with close[t+5] in the same window; the regressor is the record's forecast at that bar; the coin's mean "
               "5-bar return is taken on the same non-overlapping grid over all its windows; the t is the ordinary OLS "
               "slope t.")

    if n_cases < MIN_CASES:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": f"Only {n_cases} grid cases inside the falling agitated regime, fewer than the plan's minimum of 100.",
            "reading": reading,
        }

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    if np.var(x) == 0:
        return {
            "status": "inconclusive",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "The forecast does not vary across the cases, so the slope and its t are undefined: neither rule is met.",
            "reading": reading,
        }

    res = stats.linregress(x, y)
    slope = float(res.slope)
    se = float(res.stderr)
    t = float(slope / se) if se > 0 else (float(np.sign(slope)) * np.inf if slope != 0 else 0.0)

    if slope > 0 and t >= 2:
        status = "confirmed"
        decided = f"Confirm rule: the slope is positive ({slope:.6g}) with t = {t:.2f} >= 2 over {n_cases} cases."
    elif slope < 0 and t <= -2:
        status = "rejected"
        decided = f"Reject rule: the slope is negative ({slope:.6g}) with t = {t:.2f} <= -2 over {n_cases} cases."
    else:
        status = "inconclusive"
        decided = f"Inconclusive rule: t = {t:.2f} lies between -2 and 2 over {n_cases} cases."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": {"name": "OLS slope t", "value": t},
                         "threshold": threshold},
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
