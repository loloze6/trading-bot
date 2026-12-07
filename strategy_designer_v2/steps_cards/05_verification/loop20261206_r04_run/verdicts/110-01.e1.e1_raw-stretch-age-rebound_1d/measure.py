import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    RAW = "debug_info.components.stretch_age.last_history_value"
    H = 5

    # ---------- 1. Situation check ----------
    # Situation (Fidelity): the coin is in a falling, agitated stretch, counted in days.
    # The day count is the stretch_age raw value: 1 on the regime's first day, then it grows.
    # So the situation holds where the raw value is recorded and is >= 1. Expected side: long.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").values
            else:
                raw = np.full(len(df), np.nan)
            active = fc != 0
            situation = np.isfinite(raw) & (np.nan_to_num(raw, nan=-np.inf) >= 1)
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    threshold_txt = "confirm: slope t >= 2 with supporting check passed; reject: slope t <= -2"
    main_name = "slope of excess 5-day return on day count (pooled, day-clustered)"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None,
                             "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars inside the "
                           "falling agitated stretch (stretch_age day count >= 1)"
                           if n_active > 0 else
                           "The forecast is never non-zero, so the config never takes the plan's long position "
                           "in the falling agitated stretch"),
            "reading": "The situation is read as a stretch_age raw value (the day count) of 1 or more, "
                       "on the long side.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) <= H:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").values
            else:
                raw = np.full(len(df), np.nan)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            trend = df["regime_trend"].astype(str).values
            agit = df["regime_agitation"].astype(str).values
            for i in range(0, len(df) - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                if trend[i] == "falling" and agit[i] == "agitated" and np.isfinite(raw[i]):
                    coin_cases.append((r, float(raw[i]), ts.iloc[i].floor("D")))
        if not coin_rets:
            continue
        mu = float(np.mean(coin_rets))
        for r, x, day in coin_cases:
            rows.append({"coin": coin, "excess": r - mu, "x": x, "day": day})

    cases = pd.DataFrame(rows, columns=["coin", "excess", "x", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    n_long = int((cases["x"] > 30).sum()) if n_cases else 0
    n_short = int((cases["x"] <= 10).sum()) if n_cases else 0

    # Main measure: OLS slope, standard error clustered by day (CR1).
    slope = None
    t_slope = None
    if n_cases >= 3 and cases["x"].nunique() > 1 and n_days > 1:
        y = cases["excess"].values.astype(float)
        X = np.column_stack([np.ones(n_cases), cases["x"].values.astype(float)])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        u = y - X @ beta
        meat = np.zeros((2, 2))
        for _, idx in cases.groupby("day").indices.items():
            s = X[idx].T @ u[idx]
            meat += np.outer(s, s)
        G = n_days
        k = 2
        corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - k)) if n_cases > k else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        slope = float(beta[1])
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        t_slope = float(slope / se) if np.isfinite(se) and se > 0 else None

    # Supporting check: Welch t of (day count > 30) minus (day count <= 10).
    sup_t = None
    sup_diff = None
    if n_long >= 2 and n_short >= 2:
        a = cases.loc[cases["x"] > 30, "excess"].values
        b = cases.loc[cases["x"] <= 10, "excess"].values
        sup_diff = float(np.mean(a) - np.mean(b))
        tt = stats.ttest_ind(a, b, equal_var=False)
        sup_t = float(tt.statistic) if np.isfinite(tt.statistic) else None
    sup_pass = (sup_t is not None and sup_t >= 2)

    counts = {
        "independent cases": n_cases,
        "cases with a day count above 30": n_long,
        "cases with a day count of 10 or less": n_short,
        "days the cases fall on": n_days,
    }

    if n_cases < 100:
        status = "not observable"
        decided = f"Minimum not reached: {n_cases} independent cases, fewer than the plan's 100."
    elif n_long < 30:
        status = "not observable"
        decided = f"Minimum not reached: {n_long} cases with a day count above 30, fewer than the plan's 30."
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_slope >= 2 and sup_pass:
        status = "confirmed"
        decided = "Confirm rule met: the slope's t is 2 or more and the supporting check's Welch t is 2 or more."
    elif t_slope <= -2:
        status = "rejected"
        decided = "Reject rule met: the slope's t is -2 or less, the rise shrinks as the stretch lengthens."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "Inconclusive rule met: a positive slope (t >= 2) whose supporting check fails."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule met: the slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "slope t, day-clustered SE", "value": t_slope}
                          if t_slope is not None else None),
            "threshold": threshold_txt,
        },
        "supporting_check": {
            "name": "Welch t of mean excess return, day count > 30 minus day count <= 10",
            "value": sup_t,
            "passed": sup_pass if sup_t is not None else (False if n_long and n_short else None),
        },
        "counts": counts,
        "decided_by": decided,
        "reading": ("The day count is the stretch_age last_history_value as the plan names it. The coin's mean "
                    "5-day return is taken over all its windows' 5-bar grid cells. 'Cases of one day summed as one "
                    "piece of evidence' is read as a slope standard error clustered by UTC day (CR1). The "
                    "'independent cases' are the non-overlapping grid cases. Per the workflow, the plan's minimum "
                    "counts lead to 'not observable'."),
    }
