import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    MIN_CASES = 100
    VR_PERIOD = 30

    # ---------- 1. Situation check: heavy volume (vol / prior-30 mean > 1), long side ----------
    n_active = 0
    n_agree = 0
    n_active_uncomputable = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            vol = pd.to_numeric(d["volume"], errors="coerce").astype(float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").astype(float)
            prior_mean = vol.rolling(VR_PERIOD, min_periods=VR_PERIOD).mean().shift(1)
            prior_mean = prior_mean.where(prior_mean > 0)
            vr = vol / prior_mean
            active = fc.notna() & (fc != 0)
            computable = active & vr.notna()
            n_active_uncomputable += int((active & ~vr.notna()).sum())
            n_active += int(computable.sum())
            agree = computable & (vr > 1.0) & (fc > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of excess 5-day return on forecast (same-day cases averaged)"
    threshold = "confirm: t >= 2 with supporting check passed and >= 100 cases; reject: t <= -2 with >= 100 cases"
    supp_name = "forecast-weighted mean excess 5-day return > 0"
    reading_check = ("Situation recomputed from prices as volume over the mean of the 30 prior bars of the same window "
                     "(the detector's vr is not recorded), active bars without 30 prior bars in the window left out of "
                     "the check")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active),
                       "active bars without volume history": int(n_active_uncomputable)},
            "decided_by": ("Fewer than 90 % of the active bars are heavy-volume bars (volume above its prior 30-day mean) "
                           "with a long forecast, so the config does not do what the plan's Fidelity says"
                           if agreement is not None else
                           "No active bar could be checked against the plan's heavy-volume situation"),
            "reading": reading_check + ".",
        }

    # ---------- 2. Criterion ----------
    # Coin mean 5-day return over all windows (non-overlapping grid, all bars)
    coin_rets = {}
    case_rows = []
    for coin, wins in bars.items():
        all_r = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").astype(float).values
            fc = pd.to_numeric(d["forecast"], errors="coerce").astype(float).values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for t in range(0, n, H):
                if t + H >= n:
                    break
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                all_r.append(r)
                if np.isfinite(fc[t]) and fc[t] > 0:
                    case_rows.append({"coin": coin, "day": ts.iloc[t].floor("D"),
                                      "f": float(fc[t]), "r": r})
        coin_rets[coin] = float(np.mean(all_r)) if len(all_r) > 0 else np.nan

    cases = pd.DataFrame(case_rows, columns=["coin", "day", "f", "r"])
    if len(cases) > 0:
        cases["x"] = cases["r"] - cases["coin"].map(coin_rets)
        cases = cases.dropna(subset=["x", "f"])
    n_cases = int(len(cases))

    slope = None
    t_stat = None
    n_days = 0
    supp_val = None
    supp_pass = None
    if n_cases > 0:
        byday = cases.groupby("day")[["f", "x"]].mean()
        n_days = int(len(byday))
        if n_days >= 3 and byday["f"].nunique() > 1:
            lr = stats.linregress(byday["f"].values, byday["x"].values)
            slope = float(lr.slope)
            t_stat = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None
        sw = cases["f"].sum()
        if sw > 0:
            supp_val = float((cases["f"] * cases["x"]).sum() / sw)
            supp_pass = bool(supp_val > 0)

    counts = {"cases": n_cases, "days": n_days, "active bars checked": int(n_active)}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_cases} non-overlapping cases with a positive forecast, fewer than the plan's minimum of 100."
    elif t_stat is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_stat >= 2 and supp_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more, the forecast-weighted excess return is above 0, with at least 100 cases."
    elif t_stat <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less, with at least 100 cases."
    elif t_stat >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check fails (forecast-weighted excess return not above 0)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    reading = (reading_check + "; 'cases' are the coin grid bars (positions 0, 5, 10, ... of each window) with forecast "
               "above 0 and a full 5-bar return in the window, the coin's mean is over all its grid bars in all windows, "
               "the slope's t is the OLS t on the day-averaged cases, and the supporting check weights each case "
               "by its forecast.")

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {"name": main_name,
                         "value": slope,
                         "statistic": ({"name": "OLS slope t", "value": t_stat} if t_stat is not None else None),
                         "threshold": threshold},
        "supporting_check": {"name": supp_name, "value": supp_val, "passed": supp_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
