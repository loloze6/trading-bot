import numpy as np
import pandas as pd


def measure(bars):
    H = 7
    RAW = "debug_info.components.funding_gap.last_history_value"
    MIN_CASES = 300
    MIN_DAYS = 200

    # ---------- 1. Situation check ----------
    # Fidelity: the situation is funding above its prior 90-day mean. The raw value is
    # (prior mean - today's funding) x 10000, so the situation is raw < 0.
    # The outcome is a fall, so the expected side is short (forecast < 0).
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            active = f.notna() & (f != 0)
            n_active += int(active.sum())
            # A bar with no recorded raw value cannot be shown to be a bar of the situation.
            agree = active & raw.notna() & (raw < 0) & (f < 0)
            n_agree += int(agree.sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    main_name = "|forecast|-weighted mean directional (short) excess 7-bar return"
    threshold = ("confirm: weighted mean > 0 with day-clustered t >= 2 and top-minus-bottom third > 0; "
                 "reject: weighted mean < 0 with t <= -2; at least 300 cases on at least 200 distinct days")
    sup_name = "top third minus bottom third (by |forecast|) mean directional excess return"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": (f"Only {agreement:.1%} of the bars with a non-zero forecast are short bars on which "
                           "funding sits above its prior 90-day mean (raw gap < 0), below the 90 % required."),
            "reading": ("The situation is read as the recorded raw value being below 0 with a negative forecast; "
                        "active bars with no recorded raw value count as not agreeing."),
        }

    # ---------- 2. Criterion ----------
    case_x, case_w, case_day = [], [], []
    for coin, wins in bars.items():
        grid_rets = []      # every non-overlapping 7-bar return of the coin, over all its windows
        coin_cases = []     # (ret, |f|, day) for the grid bars with forecast < 0
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            days = ts.dt.strftime("%Y-%m-%d").to_numpy()
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] < 0:
                    coin_cases.append((r, abs(fc[i]), days[i]))
        if not grid_rets:
            continue
        mu = float(np.mean(grid_rets))
        for r, a, d in coin_cases:
            case_x.append(-(r - mu))
            case_w.append(a)
            case_day.append(d)

    x = np.asarray(case_x, dtype=float)
    wt = np.asarray(case_w, dtype=float)
    dayarr = np.asarray(case_day, dtype=object)
    n_cases = int(len(x))
    n_days = int(len(set(case_day)))

    value = None
    t = None
    diff = None
    if n_cases > 0 and wt.sum() > 0:
        W = wt.sum()
        value = float((wt * x).sum() / W)
        # Day-clustered standard error of the weighted mean: the cases' contributions are summed per day.
        contrib = wt * (x - value) / W
        per_day = pd.Series(contrib).groupby(pd.Series(dayarr)).sum().to_numpy()
        G = len(per_day)
        if G > 1:
            se = float(np.sqrt((per_day ** 2).sum() * G / (G - 1)))
            t = float(value / se) if se > 0 else None
        if n_cases >= 3:
            order = np.argsort(wt, kind="mergesort")
            thirds = np.array_split(order, 3)
            diff = float(x[thirds[2]].mean() - x[thirds[0]].mean())

    sup_passed = None if diff is None else bool(diff > 0)
    counts = {"cases": n_cases, "distinct days": n_days}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided_by = (f"The plan's minimum of 300 cases on 200 distinct days is not reached "
                      f"({n_cases} cases on {n_days} days).")
    elif value is not None and t is not None and value > 0 and t >= 2 and diff is not None and diff > 0:
        status = "confirmed"
        decided_by = ("The weighted mean directional excess return is positive with t >= 2 and the "
                      "top-minus-bottom third difference is above 0.")
    elif value is not None and t is not None and value < 0 and t <= -2:
        status = "rejected"
        decided_by = "The weighted mean directional excess return is negative with t <= -2."
    else:
        status = "inconclusive"
        if t is not None and t >= 2:
            decided_by = "t >= 2 but the top-minus-bottom third difference is at or below 0, which the plan calls inconclusive."
        else:
            decided_by = "The day-clustered t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": {
            "name": main_name,
            "value": value,
            "statistic": None if t is None else {"name": "day-clustered t of the weighted mean", "value": t},
            "threshold": threshold,
        },
        "supporting_check": {"name": sup_name, "value": diff, "passed": sup_passed},
        "counts": counts,
        "decided_by": decided_by,
        "reading": ("Cases are the grid bars at positions 0, 7, 14, ... of each window with a forecast below 0 and a "
                    "full 7-bar return inside the window; the coin's mean is taken over all its grid returns in all "
                    "windows; the t uses per-day sums of weighted deviations with a G/(G-1) correction; the thirds come "
                    "from sorting the cases by |forecast| (stable order) and splitting them into three near-equal groups, "
                    "compared by plain means; a shortfall in the plan's minimum counts is reported as 'not observable'."),
    }
