import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    CAP = 1.7320508
    VOL_PERIOD = 30
    PERIOD = 3
    EPS = 1e-9
    RAW_COL = "debug_info.components.push_size.last_history_value"

    def recompute_push(df):
        # (close - lowest close of last 3 bars incl. current) / that low / std of last 30 daily returns
        close = df["close"].astype(float)
        low = close.rolling(PERIOD, min_periods=PERIOD).min()
        rets = close.pct_change()
        vol = rets.rolling(VOL_PERIOD, min_periods=VOL_PERIOD).std()
        dist = (close - low) / low
        return dist / vol.replace(0, np.nan)

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            if RAW_COL in df.columns:
                raw = pd.to_numeric(df[RAW_COL], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            if raw.isna().any():
                raw = raw.fillna(recompute_push(df))
            active = fc != 0
            situation = (raw > EPS) & (raw <= CAP + EPS)
            agree = active & situation & (fc > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "forecast-weighted mean excess 3-bar return over holding (grid, forecast > 0, before costs)"
    main_thr = "confirm: > 0 with t >= 2 and slope check passes; reject: < 0 with t <= -2 or slope < 0 with t <= -2"
    sup_name = "OLS slope of excess 3-bar return on forecast, positive with t >= 1"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on long side": int(n_agree)},
            "decided_by": "Fewer than 90% of bars with a non-zero forecast are long bars where the close stands above its "
                          "3-day lowest close by no more than sqrt(3) 30-day daily swings, as the Fidelity's situation requires.",
            "reading": "Situation taken as 0 < raw push distance <= 1.7320508 with forecast > 0 (long), raw from "
                       "last_history_value or recomputed from closes where missing; regime not part of this check.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_grid = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_grid.append(r)
                f = fc[i]
                if np.isfinite(f) and f > 0:
                    rows.append((coin, float(f), r))
        if coin_grid:
            mu = float(np.mean(coin_grid))
            rows = [(c, f, r - mu) if c == coin and len(t) == 3 else t
                    for t in rows for c, f, r in [t]] if False else rows
            # mark this coin's mean for later
            bars_mean = mu
        else:
            bars_mean = np.nan
        rows = [(c, f, r, bars_mean) if (c == coin and len((c, f, r)) == 3 and not isinstance(r, tuple)) else (c, f, r)
                for (c, f, r, *rest) in [(t + ()) for t in rows]] if False else rows
        # store per-coin mean in dict
        if "_means" not in locals():
            _means = {}
        _means[coin] = bars_mean

    if "_means" not in locals():
        _means = {}

    f_arr = np.array([f for c, f, r in rows], dtype=float)
    x_arr = np.array([r - _means.get(c, np.nan) for c, f, r in rows], dtype=float)
    ok = np.isfinite(f_arr) & np.isfinite(x_arr)
    f_arr, x_arr = f_arr[ok], x_arr[ok]
    n_cases = int(len(x_arr))

    counts = {"grid cases with forecast > 0": n_cases}
    reading = ("Situation taken as 0 < raw push <= 1.7320508 with forecast > 0; holding is the coin's mean 3-bar "
               "return on the same non-overlapping grid over all its windows; the weighted mean's t uses the "
               "heteroskedasticity-robust standard error sqrt(n/(n-1) * sum(w^2 (x-m)^2)) / sum(w); the slope is "
               "ordinary least squares of excess return on forecast with its usual t; the plan's minimum of 50 "
               "cases is applied as 'not observable'.")
    sit = {"agreement": None if agreement is None else float(agreement), "passed": True}

    if n_cases < 50:
        wm = float(np.sum(f_arr * x_arr) / np.sum(f_arr)) if n_cases > 0 and np.sum(f_arr) > 0 else None
        return {
            "status": "not observable",
            "situation_check": sit,
            "main_measure": {"name": main_name, "value": wm, "statistic": None, "threshold": main_thr},
            "supporting_check": {"name": sup_name, "value": None, "passed": None},
            "counts": counts,
            "decided_by": f"Only {n_cases} grid cases with forecast > 0, fewer than the plan's minimum of 50.",
            "reading": reading,
        }

    sw = np.sum(f_arr)
    wm = float(np.sum(f_arr * x_arr) / sw)
    var = (n_cases / (n_cases - 1)) * np.sum((f_arr ** 2) * (x_arr - wm) ** 2) / sw ** 2
    se = float(np.sqrt(var))
    t_wm = float(wm / se) if se > 0 else float("nan")

    if np.ptp(f_arr) > 0:
        lr = stats.linregress(f_arr, x_arr)
        slope = float(lr.slope)
        t_slope = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else float("nan")
    else:
        slope, t_slope = float("nan"), float("nan")

    slope_pass = bool(np.isfinite(t_slope) and slope > 0 and t_slope >= 1)
    counts["grid cases with forecast > 0"] = n_cases

    main_confirm = np.isfinite(t_wm) and wm > 0 and t_wm >= 2
    reject_main = np.isfinite(t_wm) and wm < 0 and t_wm <= -2
    reject_slope = np.isfinite(t_slope) and slope < 0 and t_slope <= -2

    if reject_main or reject_slope:
        status = "rejected"
        if reject_main:
            decided = f"Reject: the weighted mean excess return is < 0 with t = {t_wm:.2f} <= -2."
        else:
            decided = f"Reject: the slope on the forecast is negative with t = {t_slope:.2f} <= -2."
    elif main_confirm and slope_pass:
        status = "confirmed"
        decided = (f"Confirm: weighted mean excess return > 0 with t = {t_wm:.2f} >= 2, and the slope is positive "
                   f"with t = {t_slope:.2f} >= 1.")
    else:
        status = "inconclusive"
        if main_confirm and not slope_pass:
            decided = (f"Inconclusive: the main measure meets the confirm rule (t = {t_wm:.2f}) but the slope check "
                       f"fails (slope t = {t_slope:.2f}).")
        else:
            decided = (f"Inconclusive: weighted mean excess t = {t_wm:.2f} meets neither the confirm nor the reject "
                       f"rule (slope t = {t_slope:.2f}).")

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": {"name": main_name, "value": wm,
                         "statistic": {"name": "t of the forecast-weighted mean", "value": t_wm},
                         "threshold": main_thr},
        "supporting_check": {"name": sup_name, "value": t_slope if np.isfinite(t_slope) else None,
                             "passed": slope_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
