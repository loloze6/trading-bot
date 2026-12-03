import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    RAW = "debug_info.components.scaled_rise.last_history_value"

    # ---------- 1. Situation check: active bars must be bars of a 7-day rise, on the long side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            # 7-day return recomputed inside the window: the fallback where the component is not recorded
            ret7 = close / close.shift(7) - 1.0
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            # The raw value's sign is the 7-day return's sign, because the volatility is positive
            rise = np.where(raw.notna(), raw > 0, ret7 > 0)
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & (fc > 0) & pd.Series(rise, index=df.index).astype(bool)).sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"grid cases with forecast > 0": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars after a positive "
                           "7-day scaled return, which is the plan's situation (a 7-day rise, long only)."),
            "reading": "The situation check takes a positive raw component value (or a positive 7-day return "
                       "inside the window where the component is not recorded) with forecast > 0; calm is left "
                       "to the regime columns.",
        }

    # ---------- 2. Criterion ----------
    xs, ys = [], []
    for coin, wins in bars.items():
        # Normal 5-day drift: the mean over the non-overlapping grid of all the coin's windows
        all_fwd = []
        per_win = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy()
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_fwd.append(r)
                per_win.append((fc[i], r))
        if len(all_fwd) == 0:
            continue
        drift = float(np.mean(all_fwd))
        for f, r in per_win:
            if np.isfinite(f) and f > 0:
                xs.append(float(f))
                ys.append(r - drift)

    n_cases = len(xs)
    counts = {"grid cases with forecast > 0": n_cases}
    reading = ("The sample is every bar at positions 0, 5, 10, ... of each window with forecast > 0 and a "
               "5-bar forward close inside the window (no extra filter on the regime columns, as the plan "
               "writes it); the drift is the coin's mean 5-day return on the same grid over all its windows; "
               "the regression is one pooled OLS across all coins, and the slope's t is slope / its standard error.")

    mean_unusual = float(np.mean(ys)) if n_cases > 0 else None
    slope = None
    t_slope = None
    x = np.asarray(xs)
    y = np.asarray(ys)
    if n_cases >= 3 and np.std(x) > 0:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        if lr.stderr is not None and lr.stderr > 0 and np.isfinite(lr.stderr):
            t_slope = float(lr.slope / lr.stderr)

    main = {
        "name": "t of the slope of the 5-day unusual return on the forecast",
        "value": t_slope,
        "statistic": ({"name": "OLS slope t", "value": t_slope} if t_slope is not None else None),
        "threshold": "confirm if t >= 2 (with mean unusual move > 0); reject if t <= -2; otherwise inconclusive",
    }
    sup_passed = (mean_unusual > 0) if mean_unusual is not None else None
    support = {
        "name": "mean unusual 5-day move over the cases > 0",
        "value": mean_unusual,
        "passed": sup_passed,
    }
    sit = {"agreement": (float(agreement) if agreement is not None else None), "passed": True}

    if n_cases < 100:
        return {
            "status": "not observable",
            "situation_check": sit,
            "main_measure": main,
            "supporting_check": support,
            "counts": counts,
            "decided_by": f"Only {n_cases} grid cases with forecast > 0 across all coins, below the plan's minimum of 100.",
            "reading": reading,
        }

    if t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in the forecast), so it meets neither the confirm nor the reject rule."
    elif t_slope >= 2 and sup_passed:
        status = "confirmed"
        decided = "The slope's t is >= 2 and the mean unusual 5-day move is > 0."
    elif t_slope <= -2:
        status = "rejected"
        decided = "The slope's t is <= -2: larger scaled rises are followed by smaller or reversing 5-day moves."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "The slope's t is >= 2 but the mean unusual 5-day move is <= 0, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
