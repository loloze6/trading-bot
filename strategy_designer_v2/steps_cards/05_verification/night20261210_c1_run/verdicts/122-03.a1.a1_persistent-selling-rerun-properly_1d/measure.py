import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    RAW = "debug_info.components.down_share.last_history_value"
    PERIOD = 20

    def recompute_raw(close):
        # Share of up closes over the last 20 days minus 0.5, inside the window only.
        up = (close.diff() > 0).astype(float)
        valid = close.diff().notna().astype(float)
        share = up.rolling(PERIOD, min_periods=PERIOD).sum() / PERIOD
        cnt = valid.rolling(PERIOD, min_periods=PERIOD).sum()
        share = share.where(cnt >= PERIOD)
        return share - 0.5

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            rec = recompute_raw(close)
            raw = raw.where(raw.notna(), rec)
            active = fc.notna() & (fc != 0)
            situation = raw.notna() & (raw < 0)
            agree = active & situation & (fc < 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)
    situation_check = {"agreement": float(agreement), "passed": passed}

    main_name = "abs(forecast)-weighted mean 10-bar short excess gain vs the coin's mean 10-bar return"
    main_thr = "confirm: mean > 0 with t >= 2 and upper half beats lower half; reject: mean < 0 with t <= -2"
    reading = ("Situation is the recorded raw value (up-close share minus 0.5) below 0 with a short forecast, "
               "recomputed from closes where missing; cases are grid bars (positions 0,10,20,... per window) with "
               "forecast < 0 and a full 10-bar return inside the window; the coin's mean 10-bar return is taken over all "
               "its grid bars in all windows; t clusters cases by calendar day (weighted deviations summed per day); "
               "the median split puts abs(forecast) above the median in the upper half and the rest in the lower half, "
               "with unweighted half means; fewer than 30 case-days is reported as not observable.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": situation_check,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "agreeing bars": int(n_agree)},
            "decided_by": ("Only %.1f%% of the bars with a non-zero forecast are bars where more than half of the last "
                           "20 days closed down with a short forecast, below the 90%% required." % (100 * agreement)),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            for p in range(0, n, H):
                if p + H >= n:
                    break
                c0, c1 = close[p], close[p + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                f = fc[p]
                if np.isfinite(f) and f < 0 and not pd.isna(ts.iloc[p]):
                    coin_cases.append((r, abs(float(f)), ts.iloc[p].normalize()))
        if len(coin_rets) == 0:
            continue
        mu = float(np.mean(coin_rets))
        for r, a, d in coin_cases:
            rows.append({"gain": -(r - mu), "w": a, "day": d})

    cases = pd.DataFrame(rows, columns=["gain", "w", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    value = None
    tval = None
    if n_cases > 0 and cases["w"].sum() > 0:
        W = float(cases["w"].sum())
        m = float((cases["gain"] * cases["w"]).sum() / W)
        value = m
        dev = cases["w"] * (cases["gain"] - m)
        per_day = dev.groupby(cases["day"]).sum().values
        k = len(per_day)
        if k > 1:
            se = np.sqrt((per_day ** 2).sum() * k / (k - 1)) / W
            tval = float(m / se) if se > 0 else None

    sup_value = None
    sup_passed = None
    if n_cases > 0:
        med = float(cases["w"].median())
        upper = cases.loc[cases["w"] > med, "gain"]
        lower = cases.loc[cases["w"] <= med, "gain"]
        if len(upper) > 0 and len(lower) > 0:
            sup_value = float(upper.mean() - lower.mean())
            sup_passed = bool(sup_value > 0)
        else:
            sup_passed = False

    counts = {"independent case-days": n_days, "cases": n_cases}

    if n_days < 30:
        status = "not observable"
        decided = "Only %d independent case-days, fewer than the 30 the plan requires." % n_days
    elif value is None or tval is None:
        status = "inconclusive"
        decided = "The t of the weighted mean could not be computed, so it lies in no confirm or reject rule."
    elif value > 0 and tval >= 2 and sup_passed:
        status = "confirmed"
        decided = "The weighted mean short excess gain is above 0 with t >= 2 and the upper half beats the lower half."
    elif value < 0 and tval <= -2:
        status = "rejected"
        decided = "The weighted mean short excess gain is below 0 with t <= -2: a rebound beyond the coin's usual move."
    elif tval >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the upper half does not beat the lower half, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": situation_check,
        "main_measure": {
            "name": main_name,
            "value": None if value is None else float(value),
            "statistic": None if tval is None else {"name": "t of the weighted mean, cases summed per day",
                                                    "value": float(tval)},
            "threshold": main_thr,
        },
        "supporting_check": {
            "name": "mean short excess gain, upper minus lower half of abs(forecast)",
            "value": sup_value,
            "passed": sup_passed,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
