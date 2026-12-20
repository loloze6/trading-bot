import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    FC = "forecast"

    # ---------- 1. Situation check: breakout above the prior 6-bar high, long side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            high = pd.to_numeric(d["high"], errors="coerce")
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d[FC], errors="coerce")
            prior_high = high.shift(1).rolling(6, min_periods=6).max()
            dist = (close - prior_high) / prior_high * 100.0
            active = fc.notna() & (fc != 0) & dist.notna()
            situ = dist > 0
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc > 0)).sum())

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": "mean 3-bar excess return of breakout bars over the coin's mean 3-bar return",
                             "value": None, "statistic": None,
                             "threshold": "confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2"},
            "supporting_check": None,
            "counts": {"cases": 0, "independent cases (days)": 0},
            "decided_by": "No bar has a non-zero forecast, so no case exists and the 100 independent cases are not reached.",
            "reading": "none",
        }

    agreement = n_agree / n_active
    if agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are long bars whose close is above "
                           "the highest high of the previous 6 bars, as the Fidelity's situation and side require."),
            "reading": "The situation is recomputed from prices inside each window; bars without 6 prior bars in the window are left out.",
        }

    # ---------- 2. Criterion ----------
    cases = []  # (day, excess, forecast)
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(d[FC], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for i in range(0, n - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] > 0:
                    coin_cases.append((ts.iloc[i].date(), r, fc[i]))
        if not grid_rets:
            continue
        mu = float(np.mean(grid_rets))
        for day, r, f in coin_cases:
            cases.append((day, r - mu, f))

    n_cases = len(cases)
    days = sorted(set(c[0] for c in cases))
    n_days = len(days)
    counts = {"cases": n_cases, "independent cases (days)": n_days}

    reading = ("Independent cases are counted as the distinct UTC days the cases fall on (cases on the same day summed "
               "into one piece of evidence); the main t uses deviations summed per day; the heavier half is forecast "
               "above the median, the lighter half forecast at or below it; the coin's mean 3-bar return is over its "
               "non-overlapping grid of all windows; the plan's 'else inconclusive' minimum is applied as 'not observable'.")

    main_name = "mean 3-bar excess return of breakout bars over the coin's mean 3-bar return"
    main_thr = "confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2"

    if n_days < 100 or n_cases < 2:
        mean_ex = float(np.mean([c[1] for c in cases])) if n_cases else None
        return {
            "status": "not observable",
            "situation_check": {"agreement": float(agreement), "passed": True},
            "main_measure": {"name": main_name, "value": mean_ex, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": counts,
            "decided_by": f"Only {n_days} independent cases (days), below the plan's minimum of 100.",
            "reading": reading,
        }

    cdf = pd.DataFrame(cases, columns=["day", "ex", "fc"])
    mean_ex = float(cdf["ex"].mean())
    dev = cdf["ex"] - mean_ex
    s_day = dev.groupby(cdf["day"]).sum().to_numpy()
    D = len(s_day)
    var_mean = (D / (D - 1.0)) * float(np.sum(s_day ** 2)) / (n_cases ** 2) if D > 1 else np.nan
    se = np.sqrt(var_mean) if np.isfinite(var_mean) else np.nan
    t_main = float(mean_ex / se) if (np.isfinite(se) and se > 0) else None

    med = float(cdf["fc"].median())
    heavy = cdf.loc[cdf["fc"] > med, "ex"].to_numpy()
    light = cdf.loc[cdf["fc"] <= med, "ex"].to_numpy()
    diff = None
    welch_t = None
    if len(heavy) > 0 and len(light) > 0:
        diff = float(heavy.mean() - light.mean())
        if len(heavy) > 1 and len(light) > 1:
            tt = stats.ttest_ind(heavy, light, equal_var=False).statistic
            welch_t = float(tt) if np.isfinite(tt) else None
    check_pass = (diff is not None) and (diff > 0)

    counts["heavier half cases"] = int(len(heavy))
    counts["lighter half cases"] = int(len(light))

    if t_main is not None and mean_ex < 0 and t_main <= -2:
        status = "rejected"
        decided = "Reject: the mean excess return is below 0 with t <= -2."
    elif welch_t is not None and welch_t <= -2:
        status = "rejected"
        decided = "Reject: the heavier-minus-lighter difference has a Welch t <= -2."
    elif t_main is not None and mean_ex > 0 and t_main >= 2 and check_pass:
        status = "confirmed"
        decided = "Confirm: the mean excess return is above 0 with t >= 2 and the heavier-minus-lighter difference is above 0."
    elif t_main is not None and mean_ex > 0 and t_main >= 2:
        status = "inconclusive"
        decided = "Inconclusive: the main measure meets the confirm rule but the heavier-minus-lighter difference is not above 0."
    else:
        status = "inconclusive"
        decided = "Inconclusive: the main t lies between -2 and 2 (or its sign does not match), and no reject rule is met."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_ex,
            "statistic": ({"name": "t of the mean, deviations summed per day", "value": t_main}
                          if t_main is not None else None),
            "threshold": main_thr,
        },
        "supporting_check": {
            "name": "heavier-minus-lighter half (median forecast) mean excess return",
            "value": diff,
            "passed": bool(check_pass) if diff is not None else None,
        },
        "counts": counts,
        "decided_by": decided + (f" (Welch t of the difference: {welch_t:.3f})" if welch_t is not None else ""),
        "reading": reading,
    }
