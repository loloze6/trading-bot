import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    MIN_CASES = 50

    # ---------- 1. Situation check ----------
    # Fidelity: situation = close below the midpoint of the last-3-day high-low range
    # (DonchianBreakoutComponent period 3, high_low, exclude_current 0 -> includes the current bar);
    # outcome "a larger rise" -> long side.
    n_active = 0
    n_agree = 0

    # ---------- 2. Criterion data ----------
    coin_grid = {}  # coin -> list of DataFrames (grid rows with fwd return, forecast)

    for coin, wins in bars.items():
        rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy()
            if "timestamp" in d.columns:
                d = d.sort_values("timestamp")
            d = d.reset_index(drop=True)
            high = pd.to_numeric(d["high"], errors="coerce")
            low = pd.to_numeric(d["low"], errors="coerce")
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce")

            # situation inside this window only
            hh = high.rolling(3, min_periods=3).max()
            ll = low.rolling(3, min_periods=3).min()
            mid = (hh + ll) / 2.0
            in_sit = close < mid
            determinable = mid.notna() & close.notna()

            active = fc.notna() & (fc != 0) & determinable
            n_active += int(active.sum())
            n_agree += int((active & in_sit & (fc > 0)).sum())

            # non-overlapping grid: positions 0, H, 2H, ... of each window
            idx = np.arange(0, len(d), H)
            idx = idx[idx + H < len(d)]
            if len(idx) == 0:
                continue
            c0 = close.values[idx]
            c1 = close.values[idx + H]
            ret = c1 / c0 - 1.0
            rows.append(pd.DataFrame({"ret": ret, "forecast": fc.values[idx]}))
        if rows:
            coin_grid[coin] = pd.concat(rows, ignore_index=True)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope t of 5-bar excess forward return on forecast (forecast > 0, non-overlapping grid, coins pooled)"
    threshold = "confirm: slope t >= 2 and mean excess > 0 with >= 50 grid cases; reject: slope t <= -2 with >= 50 grid cases"
    reading = ("The situation is recomputed from prices as close < (max high + min low)/2 over the current and two "
               "previous bars of the same window (the detector's loc3 is not recorded), bars where it cannot be "
               "computed are left out of the agreement, and the coin's mean 5-bar return is taken on the same "
               "non-overlapping grid over all its windows.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars whose close is below "
                           "the 3-day high-low midpoint, as the plan's situation requires."),
            "reading": reading,
        }

    # ---------- criterion ----------
    xs, ys = [], []
    for coin, g in coin_grid.items():
        g = g.dropna(subset=["ret"])
        if len(g) == 0:
            continue
        coin_mean = g["ret"].mean()
        sel = g[g["forecast"].notna() & (g["forecast"] > 0)]
        xs.extend(sel["forecast"].tolist())
        ys.extend((sel["ret"] - coin_mean).tolist())

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n = int(len(x))

    slope = None
    t_slope = None
    if n >= 3 and np.std(x) > 0:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        if lr.stderr is not None and np.isfinite(lr.stderr) and lr.stderr > 0:
            t_slope = float(lr.slope / lr.stderr)
    mean_ex = float(np.mean(y)) if n > 0 else None
    sup_pass = (mean_ex > 0) if mean_ex is not None else None

    counts = {"grid cases with a forecast above 0": n}

    if n < MIN_CASES:
        status = "not observable"
        decided = f"Only {n} grid cases with a forecast above 0, fewer than the plan's minimum of 50."
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope t could not be computed (no variation in the forecast), so neither confirm nor reject is met."
    elif t_slope >= 2 and mean_ex > 0:
        status = "confirmed"
        decided = "Slope t is 2 or more and the mean excess 5-bar return is above 0, with at least 50 grid cases."
    elif t_slope <= -2:
        status = "rejected"
        decided = "Slope t is -2 or less, with at least 50 grid cases."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "Slope t is 2 or more but the mean excess 5-bar return is 0 or below."
    else:
        status = "inconclusive"
        decided = "Slope t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": t_slope,
            "statistic": ({"name": "OLS slope t", "value": t_slope} if t_slope is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean excess 5-bar return over the same cases above 0",
            "value": mean_ex,
            "passed": (bool(sup_pass) if sup_pass is not None else None),
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
