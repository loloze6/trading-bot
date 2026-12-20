import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    RAW = "debug_info.components.rise2d_scaled.last_history_value"
    MIN_CASES = 30

    # ---------- 1. Situation check: a two-day rise -> short ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            ret2 = close / close.shift(2) - 1.0  # inside the window only
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            # Where the component is not recorded, use the sign of the two-day return
            # (the component is that return over a positive volatility).
            rise = np.where(raw.notna(), raw > 0, ret2 > 0)
            active = (fc != 0) & fc.notna()
            n_active += int(active.sum())
            n_agree += int((active & pd.Series(rise, index=df.index) & (fc < 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "OLS slope of 10-bar excess return on |forecast|, on grid bars with forecast < 0"
    threshold = "confirm: slope t <= -2 with mean excess < 0 on >= 30 cases; reject: slope t >= +2"
    sup_name = "mean excess 10-bar return below 0"
    reading = ("Cases are the grid bars (positions 0, 10, 20, ... of each window) with forecast < 0 and a "
               "10-bar forward return inside the window; holding is the coin's mean 10-bar return over the "
               "same grid of all its windows; the regime filter is left to the forecast, which is already 0 "
               "outside choppy agitated bars; the situation check treats a positive raw component (or, where "
               "unrecorded, a positive two-day return) as the two-day rise, expected short.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars after a two-day "
                           "rise, which is the situation and side the plan's Fidelity sets."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] < 0:
                    coin_cases.append((r, abs(fc[i])))
        if len(coin_rets) == 0:
            continue
        mu = float(np.mean(coin_rets))
        for r, a in coin_cases:
            rows.append((r - mu, a))

    n_cases = len(rows)
    counts = {"independent cases": int(n_cases)}

    if n_cases < MIN_CASES:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": sup_name, "value": None, "passed": None},
            "counts": counts,
            "decided_by": f"Only {n_cases} independent cases, fewer than the plan's minimum of 30.",
            "reading": reading,
        }

    ex = np.array([x[0] for x in rows], dtype=float)
    a = np.array([x[1] for x in rows], dtype=float)
    mean_ex = float(np.mean(ex))
    sup_pass = bool(mean_ex < 0)

    slope = None
    t_slope = None
    if np.std(a) > 0:
        res = stats.linregress(a, ex)
        slope = float(res.slope)
        t_slope = float(res.slope / res.stderr) if res.stderr and res.stderr > 0 else None

    if t_slope is None:
        status = "inconclusive"
        decided = "The slope's t cannot be computed (no spread in the forecast's size), so neither confirm nor reject is met."
    elif t_slope <= -2 and sup_pass:
        status = "confirmed"
        decided = f"The slope's t ({t_slope:.2f}) is -2 or less and the mean excess return is below 0, on {n_cases} cases."
    elif t_slope >= 2:
        status = "rejected"
        decided = f"The slope's t ({t_slope:.2f}) is +2 or more: larger scaled rises are followed by larger excess rises."
    elif t_slope <= -2:
        status = "inconclusive"
        decided = f"The slope's t ({t_slope:.2f}) is -2 or less but the mean excess return is 0 or above."
    else:
        status = "inconclusive"
        decided = f"The slope's t ({t_slope:.2f}) lies between -2 and +2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "OLS slope t", "value": t_slope} if t_slope is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {"name": sup_name, "value": mean_ex, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
