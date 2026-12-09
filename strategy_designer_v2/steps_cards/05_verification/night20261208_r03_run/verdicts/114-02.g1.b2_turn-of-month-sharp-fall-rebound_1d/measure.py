import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.scaled_fall.last_history_value"
    MIN_CASES = 100
    MIN_DAYS = 50

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    case_frames = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy()
            d["timestamp"] = pd.to_datetime(d["timestamp"], utc=True)
            d = d.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)

            # The month's turn: bars dated the 1st to the 3rd, or the month's last day.
            ts = d["timestamp"]
            dom = ts.dt.day
            next_day = (ts + pd.Timedelta(days=1)).dt.day
            tom = dom.between(1, 3) | (next_day == 1)

            # A one-day fall: read from the raw component where it is recorded,
            # otherwise from the prices inside the window.
            price_fall = close < close.shift(1)
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
                fall = np.where(raw.notna(), raw.fillna(0.0) != 0, price_fall.fillna(False))
                fall = pd.Series(fall, index=d.index).astype(bool)
            else:
                fall = price_fall.fillna(False).astype(bool)

            active = fc != 0
            ok = active & tom & fall & (fc > 0)
            n_active += int(active.sum())
            n_agree += int(ok.sum())

            # Next bar's return, inside the window only.
            ret1 = close.shift(-1) / close - 1.0
            coin_rets.append(ret1.dropna())

            trend = d["regime_trend"].astype(str) if "regime_trend" in d.columns else pd.Series("", index=d.index)
            agit = d["regime_agitation"].astype(str) if "regime_agitation" in d.columns else pd.Series("", index=d.index)
            in_regime = (trend == "rising") & (agit == "agitated")
            is_case = (fc > 0) & in_regime & ret1.notna()
            if is_case.any():
                coin_cases.append(pd.DataFrame({
                    "coin": coin,
                    "day": ts[is_case].dt.floor("D").values,
                    "forecast": fc[is_case].values,
                    "ret": ret1[is_case].values,
                }))
        if coin_cases:
            all_r = pd.concat(coin_rets) if coin_rets else pd.Series(dtype=float)
            mu = float(all_r.mean()) if len(all_r) else np.nan
            cc = pd.concat(coin_cases, ignore_index=True)
            cc["excess"] = cc["ret"] - mu
            case_frames.append(cc)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.90)

    main_name = "forecast-weighted mean next-bar excess return over the coin's mean daily return"
    threshold = "confirm: t >= 2 with >= 100 cases on >= 50 days and supporting check passed; reject: t <= -2"
    sup_name = "unweighted mean excess return, upper half of forecasts minus lower half"
    reading = ("A case is a bar with forecast > 0, regime_trend 'rising' and regime_agitation 'agitated', and a next bar in "
               "the same window; the fall in the situation check is a non-zero raw scaled_fall (or a lower close where "
               "it is not recorded); the forecast halves split at the cases' median forecast (upper: >= median, "
               "lower: < median); the day-clustered t sums the weighted deviations of one UTC day's cases, with a "
               "K/(K-1) correction over K days.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "agreeing bars": int(n_agree)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars on a one-day fall at the "
                           "month's turn (last day or days 1-3), as the plan's Fidelity requires."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    if case_frames:
        cases = pd.concat(case_frames, ignore_index=True)
        cases = cases.dropna(subset=["forecast", "excess"])
    else:
        cases = pd.DataFrame(columns=["coin", "day", "forecast", "ret", "excess"])

    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}
    sc = {"agreement": (float(agreement) if agreement is not None else None), "passed": True}

    wmean = None
    tval = None
    if n_cases > 0:
        wgt = cases["forecast"].astype(float).values
        ex = cases["excess"].astype(float).values
        sw = wgt.sum()
        if sw > 0:
            wmean = float((wgt * ex).sum() / sw)
            dev = wgt * (ex - wmean)
            per_day = pd.Series(dev).groupby(cases["day"].values).sum().values
            K = len(per_day)
            if K > 1:
                var = (K / (K - 1.0)) * float((per_day ** 2).sum()) / (sw ** 2)
                se = np.sqrt(var)
                tval = float(wmean / se) if se > 0 else None

    sup_val = None
    sup_pass = None
    if n_cases > 0:
        med = float(cases["forecast"].median())
        up = cases.loc[cases["forecast"] >= med, "excess"]
        lo = cases.loc[cases["forecast"] < med, "excess"]
        if len(up) > 0 and len(lo) > 0:
            sup_val = float(up.mean() - lo.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    main = {
        "name": main_name,
        "value": wmean,
        "statistic": ({"name": "day-clustered t of the weighted mean", "value": tval} if tval is not None else None),
        "threshold": threshold,
    }
    support = {"name": sup_name, "value": sup_val, "passed": sup_pass}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"The plan's minimum of {MIN_CASES} cases on at least {MIN_DAYS} distinct days is not reached "
                   f"({n_cases} cases on {n_days} days).")
    elif tval is None:
        status = "inconclusive"
        decided = "The day-clustered t could not be computed, so neither the confirm nor the reject rule is met."
    elif tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The forecast-weighted mean excess return has t >= 2 with at least 100 cases, and the upper half of forecasts beats the lower half."
    elif tval >= 2:
        status = "inconclusive"
        decided = "A positive t of 2 or more with a failed supporting check is inconclusive."
    elif tval <= -2:
        status = "rejected"
        decided = "The forecast-weighted mean excess return has t <= -2 with at least 100 cases."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
