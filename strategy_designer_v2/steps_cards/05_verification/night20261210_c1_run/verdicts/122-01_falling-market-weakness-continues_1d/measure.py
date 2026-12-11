import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    RAW = "debug_info.components.drop20.last_history_value"
    MIN_CASES = 30

    # ---------- 1. Situation check ----------
    # Situation: the coin is below its close of 20 bars ago (raw drop20 < 0). Expected side: short (forecast < 0).
    # The falling regime is left out here: the instructions check it separately, from the regime columns.
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        prepared[coin] = {}
        for w, df in wins.items():
            d = df.copy()
            if "timestamp" in d.columns:
                d = d.sort_values("timestamp")
            d = d.reset_index(drop=True)
            prepared[coin][w] = d
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)
            # Where the component was not recorded, recompute the 20-bar return from prices within the window.
            recomputed = close / close.shift(20) - 1.0
            raw = raw.where(raw.notna(), recomputed)
            active = fc.notna() & (fc != 0)
            agree = active & (fc < 0) & raw.notna() & (raw < 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "slope t of next-10-bar excess return (over holding) regressed on forecast, short-forecast grid bars"
    threshold = "confirm: t >= 2 with the supporting check passing; reject: t <= -2; otherwise inconclusive"
    reading = ("The situation check counts an active bar as agreeing when its forecast is below 0 and its raw 20-bar return "
               "(last_history_value, recomputed from closes where missing) is below 0; holding is the mean of the coin's "
               "non-overlapping 10-bar grid returns over all its windows; the supporting check weights each case by the "
               "forecast's absolute value and takes the excess return with its sign flipped (short direction); the plan's "
               "minimum of 30 cases is applied as 'not observable' when it is not reached.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active, "agreeing bars": n_agree},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars where the coin is below its "
                           "close of 20 bars ago, so the forecast does not follow the plan's situation and side."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    xs, ys = [], []
    for coin, wins in prepared.items():
        all_rets = []
        cases = []
        for w, d in wins.items():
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
                all_rets.append(r)
                f = fc[i]
                if np.isfinite(f) and f < 0:
                    cases.append((f, r))
        if not all_rets:
            continue
        hold = float(np.mean(all_rets))
        for f, r in cases:
            xs.append(float(f))
            ys.append(r - hold)

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n_cases = int(len(x))
    counts = {"independent grid cases with a forecast below 0": n_cases}

    slope = None
    t = None
    if n_cases >= 3 and np.std(x) > 0:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        if lr.stderr is not None and np.isfinite(lr.stderr) and lr.stderr > 0:
            t = float(lr.slope / lr.stderr)

    w = np.abs(x)
    sup_val = float(np.sum(-y * w) / np.sum(w)) if n_cases > 0 and np.sum(w) > 0 else None
    sup_pass = (sup_val > 0) if sup_val is not None else None

    main = {
        "name": main_name,
        "value": slope,
        "statistic": ({"name": "OLS slope t", "value": t} if t is not None else None),
        "threshold": threshold,
    }
    supporting = {
        "name": "forecast-weighted mean excess 10-bar return, short direction",
        "value": sup_val,
        "passed": sup_pass,
    }

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = (f"Only {n_cases} independent grid cases with a forecast below 0, fewer than the plan's minimum of 30.")
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in the forecast), so neither rule is met."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the forecast-weighted mean excess return in the short direction is above 0."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: deeper drops are followed by smaller falls or rebounds relative to holding."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check fails (weighted mean excess in the short direction not above 0)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
