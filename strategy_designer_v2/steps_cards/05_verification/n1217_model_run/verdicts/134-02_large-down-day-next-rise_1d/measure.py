import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    RAW = "debug_info.components.fall_depth.last_history_value"
    MIN_CASES = 300

    # ---------- coin mean daily return over all windows together ----------
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            d = df.sort_values("timestamp")
            c = d["close"].astype(float).values
            if len(c) > 1:
                rets.append(c[1:] / c[:-1] - 1.0)
        allr = np.concatenate(rets) if rets else np.array([])
        allr = allr[np.isfinite(allr)]
        coin_mean[coin] = float(np.mean(allr)) if len(allr) else np.nan

    # ---------- situation check and case collection ----------
    n_active = 0
    n_agree = 0
    cases = []  # (day, forecast, position, excess_return)
    for coin, wins in bars.items():
        for w, df in wins.items():
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = d["close"].astype(float)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            # raw value: one-day vol-scaled return; fallback to the sign of the one-day return
            prev_ret = close / close.shift(1) - 1.0
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
                raw = raw.where(raw.notna(), prev_ret)
            else:
                raw = prev_ret
            active = fc.notna() & (fc != 0)
            situation_long = raw.notna() & (raw < 0) & (fc > 0)
            n_active += int(active.sum())
            n_agree += int((active & situation_long).sum())

            # next-day return inside the window
            next_ret = close.shift(-1) / close - 1.0
            pos = pd.to_numeric(d["postRebalance_current_allocation"], errors="coerce")
            day = pd.to_datetime(d["timestamp"], utc=True).dt.floor("D")
            m = coin_mean[coin]
            sel = (fc > 0) & next_ret.notna() & pos.notna() & np.isfinite(m)
            for i in np.where(sel.values)[0]:
                cases.append((day.iloc[i], float(fc.iloc[i]), float(pos.iloc[i]),
                              float(next_ret.iloc[i] - m)))

    agreement = (n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.90)

    reading = ("Situation bars are those whose raw fall_depth value (one-day vol-scaled return) is below 0 with a "
               "positive forecast; cases are bars with forecast > 0 and a next close in the same window; the main "
               "t uses a day-clustered standard error (per-day sums of deviations, with D/(D-1) correction); thirds "
               "are cut at the 1/3 and 2/3 quantiles of the pooled cases' forecasts; the supporting check compares "
               "unweighted excess returns; the 300-case minimum gives 'not observable' when not reached.")

    main_name = "mean of position x (next-day return - coin mean daily return) on forecast > 0 bars"
    thr = "confirm t >= 2 with positive top-minus-bottom difference; reject t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the active bars are long bars after a down day (raw fall_depth < 0): "
                           "the config's forecast does not follow the plan's situation and side."),
            "reading": reading,
        }

    n_cases = len(cases)
    counts = {"down-day cases": int(n_cases)}
    if n_cases == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": float(agreement), "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "Fewer than 300 down-day cases across all coins and windows.",
            "reading": reading,
        }

    cdf = pd.DataFrame(cases, columns=["day", "fc", "pos", "ex"])
    cdf["gain"] = cdf["pos"] * cdf["ex"]

    # main measure with day-clustered t
    mean_gain = float(cdf["gain"].mean())
    dev = cdf["gain"] - mean_gain
    day_sums = dev.groupby(cdf["day"]).sum()
    D = len(day_sums)
    counts["days"] = int(D)
    if D > 1:
        se = np.sqrt(float((day_sums ** 2).sum()) * D / (D - 1)) / n_cases
        t_main = float(mean_gain / se) if se > 0 else np.nan
    else:
        t_main = np.nan

    # supporting check: top third minus bottom third of forecast size
    q1 = cdf["fc"].quantile(1 / 3)
    q2 = cdf["fc"].quantile(2 / 3)
    top = cdf.loc[cdf["fc"] >= q2, "ex"].values
    bot = cdf.loc[cdf["fc"] <= q1, "ex"].values
    counts["top third cases"] = int(len(top))
    counts["bottom third cases"] = int(len(bot))
    if len(top) >= 2 and len(bot) >= 2:
        diff = float(np.mean(top) - np.mean(bot))
        welch = float(stats.ttest_ind(top, bot, equal_var=False).statistic)
    else:
        diff = None
        welch = None
    sup_pass = (diff is not None) and (diff > 0)
    supporting = {"name": "top-minus-bottom third mean next-day excess return (Welch t %s)"
                          % ("n/a" if welch is None else "%.3f" % welch),
                  "value": diff, "passed": bool(sup_pass) if diff is not None else None}

    main = {"name": main_name, "value": mean_gain,
            "statistic": {"name": "t, cases of one day summed",
                          "value": None if not np.isfinite(t_main) else float(t_main)},
            "threshold": thr}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = "Fewer than 300 down-day cases across all coins and windows (%d)." % n_cases
    elif not np.isfinite(t_main):
        status = "inconclusive"
        decided = "The main measure's t could not be computed, so neither rule is met."
    elif t_main >= 2 and sup_pass:
        status = "confirmed"
        decided = "Confirm: the main measure has t >= 2 and the top-minus-bottom difference is positive."
    elif t_main <= -2:
        status = "rejected"
        decided = "Reject: the main measure has t <= -2."
    elif t_main >= 2:
        status = "inconclusive"
        decided = "Inconclusive: t >= 2 but the top-minus-bottom difference is not positive."
    else:
        status = "inconclusive"
        decided = "Inconclusive: the main-measure t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
