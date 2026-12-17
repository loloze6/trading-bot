import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    GAP = "debug_info.components.funding_gap.last_history_value"

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            active = fc.notna() & (fc != 0)
            if not active.any():
                continue
            reg = df["regime"].astype(str) if "regime" in df.columns else pd.Series("", index=df.index)
            gap = pd.to_numeric(df[GAP], errors="coerce") if GAP in df.columns else pd.Series(np.nan, index=df.index)
            # Situation: detector's veto (gap z >= 2) chose mean_reversion, and the recorded gap
            # (prior 90-day mean minus today's rate) is positive, i.e. funding below its average.
            in_sit = (reg == "mean_reversion") & gap.notna() & (gap > 0)
            on_side = fc > 0  # expected side: long (outcome "the coin rises")
            n_active += int(active.sum())
            n_agree += int((active & in_sit & on_side).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean excess 3-day return of long grid cases over the coin's mean 3-day return"
    main_thr = "confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2; at least 30 grid cases"
    sup_name = "mean excess return, upper half minus lower half of forecast (split at median)"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"grid cases": None},
            "decided_by": ("Fewer than 90% of the active (non-zero forecast) bars are long bars in the "
                           "far-below-funding regime with a positive funding gap"
                           if n_active > 0 else "No active bars in the record to compare with the plan's situation."),
            "reading": ("The situation is read as the detector's recorded regime 'mean_reversion' (its gap z >= 2 veto) "
                        "with a positive recorded funding gap, on the long side."),
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        grid_all = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_all.append(r)
                if np.isfinite(fc[i]) and fc[i] > 0:
                    coin_cases.append((r, float(fc[i]), ts.iloc[i].strftime("%Y-%m-%d")))
        if len(grid_all) == 0:
            continue
        drift = float(np.mean(grid_all))
        for r, f, day in coin_cases:
            rows.append({"coin": coin, "excess": r - drift, "forecast": f, "day": day})

    cases = pd.DataFrame(rows, columns=["coin", "excess", "forecast", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    mean_ex = float(cases["excess"].mean()) if n_cases else None
    t = None
    if n_cases >= 2:
        dev = cases["excess"] - mean_ex
        per_day = dev.groupby(cases["day"]).sum()
        se = np.sqrt(float((per_day ** 2).sum())) / n_cases
        if n_days > 1:
            se *= np.sqrt(n_days / (n_days - 1))
        t = float(mean_ex / se) if se > 0 else None

    sup_val = None
    sup_pass = None
    if n_cases >= 2:
        med = float(cases["forecast"].median())
        up = cases.loc[cases["forecast"] > med, "excess"]
        lo = cases.loc[cases["forecast"] <= med, "excess"]
        if len(up) > 0 and len(lo) > 0:
            sup_val = float(up.mean() - lo.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    if n_cases < 30:
        status = "not observable"
        decided = f"Only {n_cases} grid cases, below the plan's minimum of 30."
    elif t is None:
        status = "inconclusive"
        decided = "The t of the mean excess return could not be computed; neither confirm nor reject is met."
    elif mean_ex > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The mean excess 3-day return is positive with t >= 2 and the upper-minus-lower forecast half difference is above 0."
    elif mean_ex < 0 and t <= -2:
        status = "rejected"
        decided = "The mean excess 3-day return is negative with t <= -2."
    elif mean_ex > 0 and t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting check (upper half minus lower half above 0) failed."
    else:
        status = "inconclusive"
        decided = "The t of the mean excess 3-day return lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_ex,
            "statistic": ({"name": "t of the mean, cases of one day taken together", "value": t}
                          if t is not None else None),
            "threshold": main_thr,
        },
        "supporting_check": {"name": sup_name, "value": sup_val, "passed": sup_pass},
        "counts": {"grid cases": n_cases, "days": n_days},
        "decided_by": decided,
        "reading": ("Situation read as the recorded detector regime 'mean_reversion' with a positive recorded gap on the long side; "
                    "the grid is positions 0,3,6,... of each window with cases where forecast > 0 and a full 3-bar return inside the window, "
                    "the coin's mean 3-day return is over all its grid cells in all windows, the t clusters deviations by calendar day, "
                    "and the median split puts forecasts above the median in the upper half and the rest in the lower half."),
    }
