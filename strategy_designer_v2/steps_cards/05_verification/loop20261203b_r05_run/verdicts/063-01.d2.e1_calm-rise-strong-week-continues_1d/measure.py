import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    RAW = "debug_info.components.scaled_week.last_history_value"

    # ---------- 1. Situation check ----------
    # Situation: the coin's scaled 5-day move. Side: the same direction as that move
    # (a rise -> long, a fall -> short). The regime is not part of this check.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            raw = pd.to_numeric(df[RAW], errors="coerce") if RAW in df.columns else pd.Series(np.nan, index=df.index)
            # Fallback where the raw value is not recorded: the 5-day return, which has
            # the same sign as the volatility-scaled 5-day return.
            ret5 = close / close.shift(5) - 1.0
            sit = raw.where(raw.notna(), ret5)
            active = fc.notna() & (fc != 0)
            for i in np.where(active.values)[0]:
                n_active += 1
                s = sit.iloc[i]
                if pd.notna(s) and s != 0 and np.sign(s) == np.sign(fc.iloc[i]):
                    n_agree += 1
    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.90)

    main_name = "mean of forecast/10 x excess 10-bar return on grid cases"
    main_threshold = "confirm: mean > 0 with t >= 2 and tercile check passing; reject: mean < 0 with t <= -2"
    reading_situation = ("The situation is read as the scaled 5-day move on either side (long after a rise, short after a fall, "
                         "per the Outcome's 'same direction'), from last_history_value or, where missing, the sign of the 5-day return.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_threshold},
            "supporting_check": None,
            "counts": {"grid cases": None, "distinct days": None},
            "decided_by": (f"Only {agreement:.1%} of the {n_active} bars with a non-zero forecast have a forecast whose sign "
                           f"matches the sign of the scaled 5-day move, below the 90 % required."),
            "reading": reading_situation,
        }

    # ---------- 2. Criterion ----------
    cases = []  # (day, forecast, excess return)
    for coin, wins in bars.items():
        # coin's mean 10-bar return over all its windows (non-overlapping grid)
        all_rets = []
        per_win = []
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            n = len(df)
            for p in range(0, n - H, H):
                c0, c1 = close[p], close[p + H]
                r = c1 / c0 - 1.0 if (np.isfinite(c0) and np.isfinite(c1) and c0 != 0) else np.nan
                if np.isfinite(r):
                    all_rets.append(r)
                per_win.append((df, p, r))
        if not all_rets:
            continue
        coin_mean = float(np.mean(all_rets))
        for df, p, r in per_win:
            if not np.isfinite(r):
                continue
            fc = pd.to_numeric(pd.Series([df["forecast"].iloc[p]]), errors="coerce").iloc[0]
            if not np.isfinite(fc) or fc == 0:
                continue
            if not (str(df["regime_trend"].iloc[p]) == "rising" and str(df["regime_agitation"].iloc[p]) == "calm"):
                continue
            day = pd.to_datetime(df["timestamp"].iloc[p], utc=True).floor("D")
            cases.append((day, float(fc), r - coin_mean))

    n_cases = len(cases)
    days = sorted(set(c[0] for c in cases))
    n_days = len(days)
    counts = {"grid cases": n_cases, "distinct days": n_days}

    reading = (reading_situation + " Grid cases are bars at positions 0, 10, 20, ... of each window with a full 10-bar return, "
               "a non-zero forecast and regime_trend 'rising' with regime_agitation 'calm'; the coin's mean 10-bar return is over "
               "the full non-overlapping grid of all its windows; the t is the mean over its standard error with case deviations "
               "summed per UTC day; terciles split the cases sorted by forecast into three near-equal groups; the plan's "
               "minimum counts (50 cases, 30 days) give 'not observable' when unmet.")

    if n_cases == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_threshold},
            "supporting_check": {"name": "top minus bottom forecast tercile mean excess 10-bar return", "value": None, "passed": None},
            "counts": counts,
            "decided_by": "No grid cases: fewer than 50 grid cases and fewer than 30 distinct days.",
            "reading": reading,
        }

    df_c = pd.DataFrame(cases, columns=["day", "fc", "ex"])
    df_c["prod"] = df_c["fc"] / 10.0 * df_c["ex"]
    mean = float(df_c["prod"].mean())
    dev = (df_c["prod"] - mean).groupby(df_c["day"]).sum().values
    D = len(dev)
    if D > 1 and n_cases > 0:
        var_mean = float(np.sum(dev ** 2)) / (n_cases ** 2) * D / (D - 1)
        se = np.sqrt(var_mean)
        t = float(mean / se) if se > 0 else float("nan")
    else:
        t = float("nan")

    # supporting check: forecast terciles
    sorted_c = df_c.sort_values("fc", kind="mergesort").reset_index(drop=True)
    groups = np.array_split(np.arange(len(sorted_c)), 3)
    if len(sorted_c) >= 3 and all(len(g) > 0 for g in groups):
        top = float(sorted_c.loc[groups[2], "ex"].mean())
        bot = float(sorted_c.loc[groups[0], "ex"].mean())
        terc = top - bot
        terc_pass = bool(terc > 0)
    else:
        terc, terc_pass = None, None

    t_out = t if np.isfinite(t) else None
    result = {
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": mean,
                         "statistic": {"name": "t of the mean, cases of one day summed", "value": t_out},
                         "threshold": main_threshold},
        "supporting_check": {"name": "top minus bottom forecast tercile mean excess 10-bar return",
                             "value": terc, "passed": terc_pass},
        "counts": counts,
        "reading": reading,
    }

    if n_cases < 50 or n_days < 30:
        result["status"] = "not observable"
        result["decided_by"] = (f"The plan's minimum is not reached: {n_cases} grid cases (minimum 50) and "
                                f"{n_days} distinct days (minimum 30).")
        return result

    if t_out is None:
        result["status"] = "inconclusive"
        result["decided_by"] = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean > 0 and t >= 2 and terc_pass:
        result["status"] = "confirmed"
        result["decided_by"] = "The main measure's mean is positive with t >= 2 and the top-minus-bottom tercile difference is above 0."
    elif mean < 0 and t <= -2:
        result["status"] = "rejected"
        result["decided_by"] = "The main measure's mean is negative with t <= -2."
    elif t >= 2:
        result["status"] = "inconclusive"
        result["decided_by"] = "t >= 2 but the tercile check fails, which the plan calls inconclusive."
    else:
        result["status"] = "inconclusive"
        result["decided_by"] = "The t lies between -2 and 2, which the plan calls inconclusive."
    return result
