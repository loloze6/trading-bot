import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    RAW = "debug_info.components.scaled_rise.last_history_value"
    MIN_CASES = 100

    # ---------- 1. Situation check ----------
    # The situation is kept as "the scaled 10-day move on every bar inside the regime".
    # The expected side follows from "the larger that rise, the more the coin rises":
    # long after a rise (raw value > 0) and, graded, short after a fall (raw value < 0).
    # So the forecast's sign must match the sign of the raw scaled 10-day move.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            # Where the raw value is missing, use the price's 10-day return sign
            # (inside the window only). Its sign equals the scaled value's sign.
            ret10_past = close / close.shift(H) - 1.0
            raw_filled = raw.where(raw.notna(), ret10_past)
            active = f.notna() & (f != 0)
            for i in np.where(active.values)[0]:
                n_active += 1
                r = raw_filled.iloc[i]
                if pd.notna(r) and r != 0 and np.sign(r) == np.sign(f.iloc[i]):
                    n_agree += 1

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "pooled OLS slope of next-10-bar return minus coin drift on the forecast"
    threshold = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; otherwise inconclusive; at least 100 grid cases with a non-zero forecast"
    reading = ("The side is checked as the forecast's sign matching the sign of the raw scaled 10-day move (long after a rise, "
               "short after a fall, as the kept graded relation reads); a coin's normal drift is the mean of its 10-bar returns "
               "on every point of the non-overlapping grid of all its windows; the slope is an ordinary least-squares fit with "
               "an intercept on the pooled grid cases with a non-zero forecast, with its ordinary OLS t; the plan's "
               "'fewer than 100 grid cases' is applied as the minimum count (not observable).")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast have a forecast whose sign follows the sign of "
                           "the coin's scaled 10-day move, as the plan's continuation situation requires."
                           if n_active > 0 else "The record has no bar with a non-zero forecast."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    xs, ys = [], []
    for coin, wins in bars.items():
        grid_rets = []
        cases = []  # (forecast, fwd return)
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            f = pd.to_numeric(df["forecast"], errors="coerce").values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                if np.isfinite(f[i]) and f[i] != 0:
                    cases.append((float(f[i]), r))
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))
        for fv, r in cases:
            xs.append(fv)
            ys.append(r - drift)

    n_cases = len(xs)
    counts = {"grid cases with a non-zero forecast": int(n_cases)}

    if n_cases < MIN_CASES:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": f"Only {n_cases} grid cases with a non-zero forecast, fewer than the plan's minimum of 100.",
            "reading": reading,
        }

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    if np.var(x) == 0:
        slope, t = None, None
    else:
        res = stats.linregress(x, y)
        slope = float(res.slope)
        t = float(res.slope / res.stderr) if res.stderr and res.stderr > 0 else None

    if slope is not None and t is not None and slope > 0 and t >= 2:
        status = "confirmed"
        decided = f"The slope is positive ({slope:.3g}) with t = {t:.2f} >= 2 on {n_cases} grid cases: the plan's confirm rule."
    elif slope is not None and t is not None and slope < 0 and t <= -2:
        status = "rejected"
        decided = f"The slope is negative ({slope:.3g}) with t = {t:.2f} <= -2 on {n_cases} grid cases: the plan's reject rule."
    else:
        status = "inconclusive"
        decided = (f"The t of the slope ({t if t is None else round(t, 2)}) lies between -2 and 2 on {n_cases} grid cases: "
                   "the plan's inconclusive rule.")

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": {"name": "OLS t of the slope", "value": t} if t is not None else None,
            "threshold": threshold,
        },
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
