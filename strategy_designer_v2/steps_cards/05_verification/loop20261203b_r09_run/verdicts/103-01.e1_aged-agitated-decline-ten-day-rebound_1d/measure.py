import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    AGE_COL = "debug_info.components.stretch_age.last_history_value"

    # ---------- 1. Situation check ----------
    # Situation (Fidelity): the coin is in a falling, agitated stretch, i.e. the joint age of
    # below-200-day-mean and above-median 90-day swing is >= 1. Expected side: long (a rise).
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            if AGE_COL in df.columns:
                age = pd.to_numeric(df[AGE_COL], errors="coerce").values
            else:
                age = np.full(len(df), np.nan)
            active = fc != 0
            situation = np.where(np.isnan(age), False, age >= 1)
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "older-half minus younger-half mean 10-day excess return (split at median stretch age)"
    threshold = "difference > 0 with Welch t >= 2 to confirm; difference < 0 with Welch t <= -2 to reject"
    reading = ("The situation is taken as a recorded stretch_age raw value >= 1 with a positive forecast; "
               "cases are regime bars (regime_trend 'falling' and regime_agitation 'agitated') with forecast > 0 "
               "at grid positions 0, 10, 20, ... of each window with a 10-bar return inside the window; the coin's "
               "mean 10-day return is the mean over all grid points of all its windows; the older half is age "
               "strictly above the median of the cases' ages, the younger half age at or below it.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the active bars (forecast not 0) are long bars inside a falling "
                           "agitated stretch (stretch_age >= 1), as the plan's situation requires."
                           if n_active > 0 else "The record has no active bars to compare with the plan's situation."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    case_ret = []
    case_age = []
    case_coin = []
    coin_mean = {}
    for coin, wins in bars.items():
        all_grid = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            trend = df["regime_trend"].astype(str).values
            agit = df["regime_agitation"].astype(str).values
            if AGE_COL in df.columns:
                age = pd.to_numeric(df[AGE_COL], errors="coerce").values
            else:
                age = np.full(len(df), np.nan)
            n = len(df)
            for t in range(0, n, H):
                if t + H >= n:
                    break
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_grid.append(r)
                if trend[t] == "falling" and agit[t] == "agitated" and fc[t] > 0 and np.isfinite(age[t]):
                    case_ret.append(r)
                    case_age.append(float(age[t]))
                    case_coin.append(coin)
        coin_mean[coin] = float(np.mean(all_grid)) if len(all_grid) > 0 else np.nan

    case_ret = np.array(case_ret, dtype=float)
    case_age = np.array(case_age, dtype=float)
    excess = np.array([r - coin_mean[c] for r, c in zip(case_ret, case_coin)], dtype=float)
    ok = np.isfinite(excess) & np.isfinite(case_age)
    excess = excess[ok]
    case_age = case_age[ok]

    if len(excess) > 0:
        med = float(np.median(case_age))
        older = excess[case_age > med]
        younger = excess[case_age <= med]
    else:
        med = None
        older = np.array([])
        younger = np.array([])

    counts = {"grid cases": int(len(excess)),
              "older-half grid cases": int(len(older)),
              "younger-half grid cases": int(len(younger))}

    diff = None
    t_val = None
    if len(older) >= 2 and len(younger) >= 2:
        diff = float(np.mean(older) - np.mean(younger))
        tt = stats.ttest_ind(older, younger, equal_var=False)
        t_val = float(tt.statistic) if np.isfinite(tt.statistic) else None
    older_mean = float(np.mean(older)) if len(older) > 0 else None
    support_pass = (older_mean is not None and older_mean > 0)

    main = {"name": main_name, "value": diff,
            "statistic": ({"name": "Welch t", "value": t_val} if t_val is not None else None),
            "threshold": threshold}
    supp = {"name": "older half's mean 10-day excess return above 0",
            "value": older_mean, "passed": bool(support_pass) if older_mean is not None else None}

    if len(older) < 30 or len(younger) < 30:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": main,
            "supporting_check": supp,
            "counts": counts,
            "decided_by": "Fewer than 30 grid cases in at least one half (the plan's minimum count).",
            "reading": reading,
        }

    if diff is None or t_val is None:
        status = "inconclusive"
        decided = "The Welch t could not be computed, so neither the confirm nor the reject rule is met."
    elif diff > 0 and t_val >= 2 and support_pass:
        status = "confirmed"
        decided = ("Confirm: the older-minus-younger difference is above 0 with Welch t >= 2 and the older "
                   "half's mean excess return is above 0.")
    elif diff < 0 and t_val <= -2:
        status = "rejected"
        decided = "Reject: the older-minus-younger difference is below 0 with Welch t <= -2."
    elif t_val >= 2 and not support_pass:
        status = "inconclusive"
        decided = "Inconclusive: t >= 2 but the older half's mean excess return is at or below 0."
    else:
        status = "inconclusive"
        decided = "Inconclusive: the Welch t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
