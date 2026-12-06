import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    # ---------- 1. situation check: down day, and close[t-1] < close[t-11], side long ----------
    n_active = 0
    n_agree = 0
    n_active_undetermined = 0
    coin_frames = []

    for coin, windows in bars.items():
        coin_rets = []
        coin_cases = []
        for wname, df in windows.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy()
            d = d.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")

            prev_close = close.shift(1)
            lag1 = close.shift(1)
            lag11 = close.shift(11)
            day_fall = close < prev_close
            prior_fall = lag1 < lag11
            determinable = prev_close.notna() & lag11.notna() & close.notna()
            situation = day_fall & prior_fall

            active = fc != 0
            act_det = active & determinable
            n_active += int(act_det.sum())
            n_active_undetermined += int((active & ~determinable).sum())
            n_agree += int((act_det & situation & (fc > 0)).sum())

            # next-day return inside the window
            nxt = close.shift(-1) / close - 1.0
            coin_rets.append(nxt.dropna())

            case_mask = (fc > 0) & nxt.notna()
            if case_mask.any():
                cdf = pd.DataFrame({
                    "coin": coin,
                    "day": ts[case_mask].dt.floor("D").astype(str).values,
                    "f": fc[case_mask].values,
                    "r": nxt[case_mask].values,
                })
                coin_cases.append(cdf)

        if coin_rets:
            allr = pd.concat(coin_rets)
            coin_mean = float(allr.mean()) if len(allr) else np.nan
        else:
            coin_mean = np.nan
        if coin_cases:
            cc = pd.concat(coin_cases, ignore_index=True)
            cc["x"] = cc["r"] - coin_mean
            coin_frames.append(cc)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    reading = ("The situation is checked from closes inside each window (a down day close[t] < close[t-1] and "
               "close[t-1] < close[t-11]), active bars whose 11 prior bars are not in the window are left out of the "
               "agreement share; the coin's mean daily return is the mean of all its in-window next-day returns over "
               "all windows; the t of the forecast-weighted mean is a ratio estimator with each UTC day's weighted "
               "deviations summed into one term; the thirds are the pooled cases sorted by forecast, n//3 at each end; "
               "the plan's 'fewer than 30 case days' is reported as not observable, as the workflow requires.")

    main_name = "forecast-weighted mean excess next-day return (cases forecast > 0)"
    main_thr = "confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars checked": n_active, "active bars undetermined": n_active_undetermined},
            "decided_by": ("Fewer than 90 % of the active bars are long bars of a down day after a negative 10-day "
                           "return ending the day before (agreement %s)." % (
                               "n/a" if agreement is None else "%.3f" % agreement)),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    if coin_frames:
        cases = pd.concat(coin_frames, ignore_index=True)
        cases = cases.dropna(subset=["x", "f"])
    else:
        cases = pd.DataFrame(columns=["coin", "day", "f", "r", "x"])

    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    m = None
    t = None
    if n_cases > 0 and cases["f"].sum() > 0:
        W = float(cases["f"].sum())
        m = float((cases["f"] * cases["x"]).sum() / W)
        g = cases.assign(fx=cases["f"] * cases["x"]).groupby("day").agg(S=("fx", "sum"), Wd=("f", "sum"))
        dev = g["S"] - m * g["Wd"]
        nd = len(g)
        if nd > 1:
            var = (nd / (nd - 1.0)) * float((dev ** 2).sum()) / (W ** 2)
            se = np.sqrt(var)
            t = float(m / se) if se > 0 else None

    # supporting check
    sup_val = None
    sup_t = None
    sup_pass = None
    if n_cases >= 6:
        s = cases.sort_values("f", kind="mergesort").reset_index(drop=True)
        k = n_cases // 3
        bottom = s["x"].iloc[:k].values
        top = s["x"].iloc[n_cases - k:].values
        if len(top) >= 2 and len(bottom) >= 2:
            sup_val = float(np.mean(top) - np.mean(bottom))
            tt = stats.ttest_ind(top, bottom, equal_var=False)
            sup_t = float(tt.statistic) if np.isfinite(tt.statistic) else None
            sup_pass = bool(sup_t is not None and sup_t > 0)

    counts = {"distinct case days": n_days, "cases": n_cases}

    if n_days < 30:
        status = "not observable"
        decided_by = "Fewer than the plan's minimum of 30 distinct case days (%d)." % n_days
    elif m is None or t is None:
        status = "inconclusive"
        decided_by = "The t of the forecast-weighted mean could not be computed, so neither rule is met."
    elif m > 0 and t >= 2:
        if sup_pass:
            status = "confirmed"
            decided_by = ("The forecast-weighted mean excess next-day return is above 0 with t >= 2 and the top "
                          "third beats the bottom third (Welch t > 0).")
        else:
            status = "inconclusive"
            decided_by = ("The forecast-weighted mean is above 0 with t >= 2 but the supporting check fails, "
                          "which the plan calls inconclusive.")
    elif m < 0 and t <= -2:
        status = "rejected"
        decided_by = "The forecast-weighted mean excess next-day return is below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided_by = "The t of the forecast-weighted mean lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": {
            "name": main_name,
            "value": m,
            "statistic": ({"name": "t, cases of a day summed", "value": t} if t is not None else None),
            "threshold": main_thr,
        },
        "supporting_check": {
            "name": "top-third minus bottom-third mean excess return (Welch t > 0)",
            "value": sup_t,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
