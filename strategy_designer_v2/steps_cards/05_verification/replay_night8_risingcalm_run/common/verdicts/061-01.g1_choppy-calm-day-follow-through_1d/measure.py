import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    RAW = "debug_info.components.scaled_day_move.last_history_value"

    # ---------- 1. Situation check ----------
    # Fidelity: a coin with a one-day move (the day's signed return); the outcome is that the
    # price keeps moving in that day's direction: long after an up day, short after a down day.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            f = pd.to_numeric(d["forecast"], errors="coerce").to_numpy(dtype=float)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            # The day's return from prices, inside the window only.
            day_ret = np.full(len(d), np.nan)
            if len(d) > 1:
                day_ret[1:] = close[1:] / close[:-1] - 1.0
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce").to_numpy(dtype=float)
            else:
                raw = np.full(len(d), np.nan)
            # Use the component's raw value where it is recorded; otherwise use the price return.
            move = np.where(np.isfinite(raw), raw, day_ret)
            active = np.isfinite(f) & (f != 0)
            n_active += int(active.sum())
            ok = active & np.isfinite(move) & (move != 0) & (np.sign(f) == np.sign(move))
            n_agree += int(ok.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of 5-bar forward return minus coin mean 5-bar return on forecast (grid bars, forecast != 0, coins pooled)"
    main_thr = "confirm: slope > 0 with t >= 2 (and check > 0); reject: slope < 0 with t <= -2; else inconclusive"
    check_name = "mean of sign(forecast) x (5-bar fwd return - coin mean 5-bar return) on grid bars with |forecast| >= 10"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"grid cases with a non-zero forecast": None},
            "decided_by": ("No active bars in the record." if agreement is None else
                           "Fewer than 90% of non-zero forecast bars have the sign of the day's return "
                           "(long after an up day, short after a down day) the Fidelity requires."),
            "reading": "The situation is a non-zero day's return, its side the sign of that return, read from the raw component value or from closes where it is not recorded.",
        }

    # ---------- 2. Criterion ----------
    rows = []  # (coin, forecast, fwd)
    coin_all = {}
    for coin, wins in bars.items():
        allf = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            f = pd.to_numeric(d["forecast"], errors="coerce").to_numpy(dtype=float)
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                allf.append(r)
                rows.append((coin, f[i], r))
        coin_all[coin] = float(np.mean(allf)) if len(allf) else np.nan

    fx, ex = [], []
    for coin, fv, r in rows:
        if not np.isfinite(fv) or fv == 0:
            continue
        m = coin_all.get(coin, np.nan)
        if not np.isfinite(m):
            continue
        fx.append(fv)
        ex.append(r - m)
    fx = np.asarray(fx, dtype=float)
    ex = np.asarray(ex, dtype=float)
    n_cases = int(len(fx))

    slope, tval = None, None
    if n_cases >= 3 and np.std(fx) > 0:
        res = stats.linregress(fx, ex)
        slope = float(res.slope)
        tval = float(res.slope / res.stderr) if res.stderr and res.stderr > 0 else None

    big = np.abs(fx) >= 10
    n_big = int(big.sum())
    check_val = float(np.mean(np.sign(fx[big]) * ex[big])) if n_big > 0 else None
    check_pass = bool(check_val is not None and check_val > 0)

    counts = {"grid cases with a non-zero forecast": n_cases,
              "grid cases with |forecast| >= 10": n_big}

    if n_cases < 100:
        status = "not observable"
        decided = f"Only {n_cases} grid cases with a non-zero forecast, under the plan's minimum of 100."
    elif slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed."
    elif slope > 0 and tval >= 2 and check_pass:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 and the supporting check is above 0."
    elif slope > 0 and tval >= 2:
        status = "inconclusive"
        decided = "The slope is positive with t >= 2 but the supporting check is not above 0."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The slope's |t| is below 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": ({"name": "OLS slope t", "value": tval} if tval is not None else None),
                         "threshold": main_thr},
        "supporting_check": {"name": check_name, "value": check_val, "passed": check_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": ("The coin's mean 5-bar return is taken over all its non-overlapping grid bars "
                    "(positions 0,5,10,... of each window) of all windows. The regression is OLS with an intercept. "
                    "A minimum count not reached gives 'not observable', as the workflow requires, "
                    "in place of the plan's 'inconclusive'."),
    }
