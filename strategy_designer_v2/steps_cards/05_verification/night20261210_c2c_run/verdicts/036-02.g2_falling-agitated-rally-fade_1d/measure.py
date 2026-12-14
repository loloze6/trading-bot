import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    RAW = "debug_info.components.scaled_rise.last_history_value"

    def recompute_raw(df):
        # 3-day return divided by the 30-day mean of (high - low) / close
        c = df["close"].astype(float)
        h = df["high"].astype(float)
        l = df["low"].astype(float)
        ret = c / c.shift(H) - 1.0
        rng = ((h - l) / c).rolling(30, min_periods=30).mean()
        out = ret / rng
        out[(rng == 0) | rng.isna()] = np.nan
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            if raw.isna().any():
                raw = raw.fillna(recompute_raw(df))
            active = f.notna() & (f != 0)
            # situation: a rise (scaled 3-day return > 0); expected side: short
            agree = active & (raw > 0) & (f < 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean unusual short gain over 3 bars (forward return minus coin drift, sign flipped), before costs"
    threshold = "confirm: mean > 0 with t >= 2 and supporting check passed; reject: mean < 0 with t <= -2"
    reading = ("Situation is a positive raw scaled 3-day return with a short forecast; regime cases are bars with "
               "regime_trend 'falling' and regime_agitation 'agitated' on each window's 3-bar grid from its first row; "
               "the coin's drift is the mean of its non-overlapping 3-bar grid returns over all its windows; "
               "the supporting check splits cases into |forecast| strictly above the median versus at or below it "
               "(an empty half fails the check); the plan's 'fewer than 30 cases or 20 distinct days' is reported "
               "as not observable.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of the active bars are short forecasts on bars with a positive scaled "
                           "3-day rise, so the config does not trade the plan's situation on its side"
                           if n_active > 0 else
                           "The forecast is never active, so the config does not trade the plan's situation"),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").values
            f = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                r = c[i + H] / c[i] - 1.0
                grid_rets.append(r)
                if rt[i] == "falling" and ra[i] == "agitated" and np.isfinite(f[i]) and f[i] <= -2:
                    coin_cases.append((r, f[i], ts.iloc[i].floor("D")))
        if not coin_cases or not grid_rets:
            continue
        drift = float(np.mean(grid_rets))
        for r, fv, day in coin_cases:
            rows.append({"coin": coin, "gain": -(r - drift), "absf": abs(fv), "day": day})

    n_cases = len(rows)
    cases = pd.DataFrame(rows) if rows else pd.DataFrame(columns=["coin", "gain", "absf", "day"])
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    mean_gain = float(cases["gain"].mean()) if n_cases else None
    t_stat = None
    if n_cases >= 2 and n_days >= 2:
        dev = cases["gain"] - mean_gain
        s_day = dev.groupby(cases["day"]).sum().values
        D = len(s_day)
        var = (D / (D - 1)) * float(np.sum(s_day ** 2)) / (n_cases ** 2)
        se = np.sqrt(var)
        if se > 0:
            t_stat = float(mean_gain / se)

    # supporting check
    sup_value = None
    sup_pass = None
    if n_cases:
        med = float(cases["absf"].median())
        big = cases.loc[cases["absf"] > med, "gain"]
        small = cases.loc[cases["absf"] <= med, "gain"]
        if len(big) > 0 and len(small) > 0:
            sup_value = float(big.mean() - small.mean())
            sup_pass = bool(sup_value > 0)
        else:
            sup_pass = False

    main = {
        "name": main_name,
        "value": mean_gain,
        "statistic": ({"name": "t of the mean, cases of one day summed", "value": t_stat}
                      if t_stat is not None else None),
        "threshold": threshold,
    }
    supporting = {
        "name": "mean unusual short gain, larger-|forecast| half minus smaller half",
        "value": sup_value,
        "passed": sup_pass,
    }

    if n_cases < 30 or n_days < 20:
        status = "not observable"
        decided = (f"The plan's minimum of 30 cases and 20 distinct days is not reached "
                   f"({n_cases} cases on {n_days} days).")
    elif t_stat is None:
        status = "inconclusive"
        decided = "The t of the mean unusual short gain cannot be computed (zero standard error), so neither rule is met."
    elif mean_gain > 0 and t_stat >= 2 and sup_pass:
        status = "confirmed"
        decided = "Confirm: the mean unusual short gain is above 0 with t >= 2 and the larger-|forecast| half gains more."
    elif mean_gain < 0 and t_stat <= -2:
        status = "rejected"
        decided = "Reject: the mean unusual short gain is below 0 with t <= -2, scaled rallies keep rising beyond drift."
    elif mean_gain > 0 and t_stat >= 2:
        status = "inconclusive"
        decided = "Inconclusive: confirm-level t with a failed supporting check."
    else:
        status = "inconclusive"
        decided = "Inconclusive: the t of the mean unusual short gain lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
