import numpy as np
import pandas as pd


def measure(bars):
    H = 2
    RAW = "debug_info.components.widening.last_history_value"

    # ---------- 1. Situation check ----------
    # Fidelity: a down-closing day (close below open), position graded by the widening,
    # outcome a rise -> long. A positive forecast needs a down close and a positive raw
    # widening (standardise scales, it does not centre).
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            op = pd.to_numeric(df["open"], errors="coerce").values
            cl = pd.to_numeric(df["close"], errors="coerce").values
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").values
            else:
                raw = np.full(len(df), np.nan)
            active = fc != 0
            with np.errstate(invalid="ignore"):
                situ = (cl < op) & (raw > 0)
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc > 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean of forecast/10 x 2-bar excess return over holding, on cases (forecast > 0) of the 2-bar grid"
    threshold = "confirm: mean > 0 with day-clustered t >= 2 and upper-minus-lower > 0; reject: mean < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of active bars are down-close bars with a positive widening "
                           "carrying a long forecast; the config does not trade the plan's situation on its side"
                           if n_active > 0 else "No active bar: the config never takes a position."),
            "reading": "The situation is a bar closing below its open with a positive raw widening (needed for a positive forecast), on the long side; regime not checked here.",
        }

    # ---------- 2. Criterion ----------
    case_rows = []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            cl = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n - H, H):
                if not (np.isfinite(cl[i]) and np.isfinite(cl[i + H]) and cl[i] > 0):
                    continue
                r = cl[i + H] / cl[i] - 1.0
                grid_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] > 0:
                    coin_cases.append((ts.iloc[i].normalize(), float(fc[i]), r))
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))
        for day, f, r in coin_cases:
            ex = r - drift
            case_rows.append({"day": day, "forecast": f, "excess": ex, "value": f / 10.0 * ex})

    cases = pd.DataFrame(case_rows, columns=["day", "forecast", "excess", "value"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases > 0 else 0

    mean_val = float(cases["value"].mean()) if n_cases > 0 else None
    t_val = None
    if n_cases > 0 and n_days >= 2:
        dev = cases["value"] - mean_val
        day_sums = dev.groupby(cases["day"]).sum().values
        var = (n_days / (n_days - 1.0)) * float(np.sum(day_sums ** 2)) / (n_cases ** 2)
        se = np.sqrt(var)
        if se > 0:
            t_val = float(mean_val / se)

    diff = None
    if n_cases > 0:
        med = float(cases["forecast"].median())
        up = cases.loc[cases["forecast"] > med, "excess"]
        lo = cases.loc[cases["forecast"] < med, "excess"]
        if len(up) > 0 and len(lo) > 0:
            diff = float(up.mean() - lo.mean())
    sup_pass = None if diff is None else bool(diff > 0)

    counts = {"cases": n_cases, "distinct days carrying cases": n_days}

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided = f"Minimum not reached: {n_cases} cases (need 30) on {n_days} distinct days (need 30)."
    elif t_val is None:
        status = "inconclusive"
        decided = "The main t could not be computed (zero spread), so neither confirm nor reject is met."
    elif mean_val > 0 and t_val >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The main mean is above 0 with t >= 2 and the upper-half minus lower-half difference is above 0."
        else:
            status = "inconclusive"
            decided = "The main t is 2 or more but the upper-minus-lower difference is 0 or below (or not computable)."
    elif mean_val < 0 and t_val <= -2:
        status = "rejected"
        decided = "The main mean is below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "The main t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_val,
            "statistic": None if t_val is None else {"name": "t of the mean, cases summed per day (day-clustered)", "value": t_val},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "upper-half minus lower-half mean excess return (split at median forecast)",
            "value": diff,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": ("Holding is each coin's mean 2-bar return on the same non-overlapping grid over all its windows; the split puts cases strictly above "
                    "the median forecast in the upper half and strictly below in the lower half (ties excluded); a day is the UTC date of the case bar."),
    }
