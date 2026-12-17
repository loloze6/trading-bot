import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    comp_ids = ["sat1", "sat2", "sat3", "sat4", "sat5", "sat6", "sat7", "sat8"]
    raw_cols = ["debug_info.components.%s.last_history_value" % c for c in comp_ids]

    n_active = 0
    n_agree = 0
    cases = []        # Friday bars with a non-zero forecast and a following Saturday
    all_sat = []      # every coin's Saturday return, for the cross-coin mean

    for coin, windows in bars.items():
        # The coin's mean daily return over all windows together, never across two windows.
        daily_rets = []
        prepared = []
        for wname, df in windows.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy()
            d["ts"] = pd.to_datetime(d["timestamp"], utc=True)
            d = d.sort_values("ts").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            nxt_close = close.shift(-1)
            nxt_ts = d["ts"].shift(-1)
            d["ret_next"] = nxt_close / close - 1.0
            d["next_is_sat_day_after"] = (
                (nxt_ts - d["ts"]) == pd.Timedelta(days=1)
            ) & (nxt_ts.dt.weekday == 5)
            daily_rets.append(d["ret_next"].dropna().values)
            prepared.append((wname, d))
        if daily_rets:
            allr = np.concatenate(daily_rets)
            coin_mean = float(np.mean(allr)) if len(allr) else np.nan
        else:
            coin_mean = np.nan

        for wname, d in prepared:
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            # Situation: the coming bar is a Saturday (the bar starts on a Friday).
            coming_wd = (d["ts"] + pd.Timedelta(days=1)).dt.weekday
            is_friday = coming_wd == 5
            # Idea's graded quantity: mean of the eight scaled Saturday returns (raw values).
            present = [c for c in raw_cols if c in d.columns]
            if len(present) == len(raw_cols):
                raw = d[raw_cols].apply(pd.to_numeric, errors="coerce")
                raw_mean = raw.mean(axis=1, skipna=False)
            else:
                raw_mean = pd.Series(np.nan, index=d.index)

            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & is_friday & raw_mean.notna() & (np.sign(raw_mean) == np.sign(fc))
            n_agree += int(agree.sum())

            sat_ok = is_friday & d["next_is_sat_day_after"] & d["ret_next"].notna()
            for i in np.where(sat_ok.values)[0]:
                day = d["ts"].iloc[i].normalize()
                all_sat.append((day, coin, float(d["ret_next"].iloc[i])))

            pos = pd.to_numeric(d["postRebalance_current_allocation"], errors="coerce")
            use = sat_ok & active & pos.notna()
            for i in np.where(use.values)[0]:
                cases.append({
                    "day": d["ts"].iloc[i].normalize(),
                    "coin": coin,
                    "forecast": float(fc.iloc[i]),
                    "pos": float(pos.iloc[i]),
                    "sat_ret": float(d["ret_next"].iloc[i]),
                    "coin_mean": coin_mean,
                })

    main_name = "mean of position x (Saturday return - coin's mean daily return) on Friday bars"
    main_thr = "confirm: mean > 0 with t >= 2.0 (and supporting slope > 0 with t >= 2.0); reject: mean < 0 with t <= -2.0"
    sup_name = "slope of (Saturday return - 12-coin mean Saturday return) on Friday forecast"
    reading = ("Friday bars are those whose next bar (one day later) is a Saturday; the idea's side is the sign of the mean "
               "of the eight raw scaled Saturday returns; the cross-coin mean uses every coin with a Saturday return that day; "
               "the supporting slope uses the main measure's cases with an ordinary OLS t.")

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": {"name": sup_name, "value": None, "passed": None},
            "counts": {"distinct Fridays": 0, "coin-Friday cases": 0},
            "decided_by": "No bar has a non-zero forecast, so the minimum of 200 Fridays and 1,500 coin-Friday cases is not reached.",
            "reading": reading,
        }

    agreement = n_agree / n_active
    if agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"distinct Fridays": None, "coin-Friday cases": None},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are Friday bars whose forecast sign matches "
                           "the sign of the mean of the eight scaled Saturday returns."),
            "reading": reading,
        }

    cdf = pd.DataFrame(cases)
    if len(cdf):
        cdf = cdf.dropna(subset=["pos", "sat_ret", "coin_mean", "forecast"])
    n_cases = int(len(cdf))
    n_days = int(cdf["day"].nunique()) if n_cases else 0
    counts = {"distinct Fridays": n_days, "coin-Friday cases": n_cases}

    # Main measure, t with each Friday's cases summed as one piece of evidence.
    main_val, main_t = None, None
    if n_cases > 0:
        x = cdf["pos"] * (cdf["sat_ret"] - cdf["coin_mean"])
        m = float(x.mean())
        main_val = m
        if n_days > 1:
            dev = (x - m).groupby(cdf["day"]).sum()
            var = (n_days / (n_days - 1.0)) * float((dev ** 2).sum())
            se = np.sqrt(var) / n_cases
            main_t = float(m / se) if se > 0 else None

    # Supporting check: cross-sectionally demeaned Saturday return on the Friday forecast.
    slope, slope_t = None, None
    if n_cases > 2 and all_sat:
        sdf = pd.DataFrame(all_sat, columns=["day", "coin", "r"])
        xs_mean = sdf.groupby("day")["r"].mean()
        y = cdf["sat_ret"].values - cdf["day"].map(xs_mean).values
        xf = cdf["forecast"].values
        ok = np.isfinite(y) & np.isfinite(xf)
        if ok.sum() > 2 and np.std(xf[ok]) > 0:
            res = stats.linregress(xf[ok], y[ok])
            slope = float(res.slope)
            slope_t = float(res.slope / res.stderr) if res.stderr and res.stderr > 0 else None
    sup_pass = None
    if slope is not None:
        sup_pass = bool(slope > 0 and slope_t is not None and slope_t >= 2.0)

    main_block = {
        "name": main_name,
        "value": main_val,
        "statistic": {"name": "t of the mean, Fridays' cases summed per day", "value": main_t} if main_t is not None else None,
        "threshold": main_thr,
    }
    sup_block = {"name": sup_name, "value": slope, "passed": sup_pass}
    sc = {"agreement": float(agreement), "passed": True}

    if n_days < 200 or n_cases < 1500:
        missing = []
        if n_days < 200:
            missing.append("200 distinct Fridays (%d)" % n_days)
        if n_cases < 1500:
            missing.append("1,500 coin-Friday cases (%d)" % n_cases)
        return {
            "status": "not observable",
            "situation_check": sc,
            "main_measure": main_block,
            "supporting_check": sup_block,
            "counts": counts,
            "decided_by": "The plan's minimum of " + " and ".join(missing) + " is not reached.",
            "reading": reading,
        }

    if main_val is not None and main_t is not None and main_val > 0 and main_t >= 2.0:
        if sup_pass:
            status = "confirmed"
            decided = "The main mean is positive with t >= 2.0 and the supporting slope is positive with t >= 2.0."
        else:
            status = "inconclusive"
            decided = "The main mean is positive with t >= 2.0 but the supporting slope does not reach positive with t >= 2.0."
    elif main_val is not None and main_t is not None and main_val < 0 and main_t <= -2.0:
        status = "rejected"
        decided = "The main mean is negative with t <= -2.0: recent strong Saturdays are followed by weaker ones."
    else:
        status = "inconclusive"
        decided = "The main measure's t lies between -2 and 2 (or cannot be computed), meeting neither the confirm nor the reject rule."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": main_block,
        "supporting_check": sup_block,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
