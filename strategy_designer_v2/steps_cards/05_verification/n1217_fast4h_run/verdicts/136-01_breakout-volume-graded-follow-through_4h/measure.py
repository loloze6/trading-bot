import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    BRK_N = 6
    VOL_N = 30
    RAW = "debug_info.components.vol.last_history_value"
    POST = "debug_info.components.vol.post_pipeline_value"
    EPS = 1e-12

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = d["close"].astype(float).values
            high = d["high"].astype(float).values
            vol = d["volume"].astype(float).values
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            raw = (pd.to_numeric(d[RAW], errors="coerce").values
                   if RAW in d.columns else np.full(len(d), np.nan))
            prior_high = pd.Series(high).shift(1).rolling(BRK_N, min_periods=BRK_N).max().values
            prior_vol = pd.Series(vol).shift(1).rolling(VOL_N, min_periods=VOL_N).mean().values
            for i in range(len(d)):
                if abs(fc[i]) <= EPS:
                    continue
                if np.isnan(prior_high[i]):
                    continue  # breakout not computable inside the window
                r = raw[i]
                if np.isnan(r):
                    if np.isnan(prior_vol[i]) or prior_vol[i] <= 0 or vol[i] <= 0:
                        continue
                    r = np.log(vol[i] / prior_vol[i])
                n_active += 1
                is_brk = close[i] > prior_high[i]
                side_ok = np.sign(fc[i]) == np.sign(r) and np.sign(r) != 0
                if is_brk and side_ok:
                    n_agree += 1

    reading_check = ("Situation check: breakout = close above the max high of the 6 prior bars of the same window, "
                     "expected side = sign of the raw log volume ratio (last_history_value, recomputed from volume "
                     "when missing); active bars without 6 prior bars in their window are left out of the check")

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": "t of slope of excess 3-bar return on forecast",
                             "value": None, "statistic": None,
                             "threshold": "t >= 2 confirm (with supporting check), t <= -2 reject"},
            "supporting_check": None,
            "counts": {"independent cases": 0},
            "decided_by": "No active bar in the record: the minimum of 100 independent cases is not reached.",
            "reading": reading_check + ".",
        }

    agreement = n_agree / n_active
    if agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": "t of slope of excess 3-bar return on forecast",
                             "value": None, "statistic": None,
                             "threshold": "t >= 2 confirm (with supporting check), t <= -2 reject"},
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active)},
            "decided_by": ("Fewer than 90% of active bars are breakout bars (close above the prior 6-bar high) "
                           "with the forecast's sign equal to the sign of the bar's log volume ratio."),
            "reading": reading_check + ".",
        }

    # ---------- 2. criterion ----------
    # coin mean 3-bar return on non-overlapping grid over all windows
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = df["close"].astype(float).values
            for p in range(0, len(c) - H, H):
                if c[p] > 0 and np.isfinite(c[p]) and np.isfinite(c[p + H]):
                    rets.append(c[p + H] / c[p] - 1.0)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    xs, ys = [], []
    for coin, wins in bars.items():
        m = coin_mean.get(coin, np.nan)
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            c = d["close"].astype(float).values
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            reg = d["regime"].astype(str).values
            post = (pd.to_numeric(d[POST], errors="coerce").values
                    if POST in d.columns else np.full(len(d), np.nan))
            last = -10 ** 9
            for i in range(len(d)):
                if reg[i] != "trending" or abs(fc[i]) <= EPS:
                    continue
                if i - last < H:
                    continue
                last = i  # first case within any 3 bars
                if i + H >= len(d) or not np.isfinite(m):
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                x = post[i]
                if not np.isfinite(x):
                    continue
                xs.append(float(x))
                ys.append(c[i + H] / c[i] - 1.0 - m)

    xs = np.array(xs)
    ys = np.array(ys)
    n = len(xs)

    reading = (reading_check + "; cases are bars with detector regime 'trending' and forecast != 0, thinned greedily "
               "to the first case in any 3 bars per coin-window, cases without a full 3-bar return in their window "
               "or without post_pipeline_value dropped; thirds are the floor(n/3) lowest and highest forecasts; the "
               "plan's minimum of 100 independent cases, if unmet, gives 'not observable'.")

    main = {"name": "t of OLS slope of excess 3-bar return on forecast (pooled)",
            "value": None, "statistic": None,
            "threshold": "slope t >= 2 with supporting check to confirm; slope t <= -2 to reject"}
    counts = {"independent cases": int(n)}

    if n < 100:
        return {
            "status": "not observable",
            "situation_check": {"agreement": float(agreement), "passed": True},
            "main_measure": main,
            "supporting_check": {"name": "heaviest third minus lightest third, Welch t >= 2",
                                 "value": None, "passed": None},
            "counts": counts,
            "decided_by": f"Only {n} independent cases, below the plan's minimum of 100.",
            "reading": reading,
        }

    if np.std(xs) > 0:
        lr = stats.linregress(xs, ys)
        slope_t = float(lr.slope / lr.stderr) if lr.stderr > 0 else float("nan")
    else:
        slope_t = float("nan")
    main["value"] = slope_t
    main["statistic"] = {"name": "OLS slope t", "value": slope_t}

    order = np.argsort(xs, kind="mergesort")
    k = n // 3
    low = ys[order[:k]]
    hi = ys[order[n - k:]]
    welch_t = float(stats.ttest_ind(hi, low, equal_var=False).statistic) if k >= 2 else float("nan")
    diff = float(np.mean(hi) - np.mean(low)) if k >= 1 else float("nan")
    sup_pass = bool(np.isfinite(welch_t) and welch_t >= 2 and diff > 0)
    counts["cases per third"] = int(k)

    if np.isfinite(slope_t) and slope_t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the heaviest third beats the lightest third with Welch t >= 2."
    elif np.isfinite(slope_t) and slope_t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: the move after a breakout falls as its volume grows."
    elif np.isfinite(slope_t) and slope_t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check (Welch t >= 2) fails."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": {"name": "heaviest third minus lightest third mean excess return, Welch t",
                             "value": welch_t, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
