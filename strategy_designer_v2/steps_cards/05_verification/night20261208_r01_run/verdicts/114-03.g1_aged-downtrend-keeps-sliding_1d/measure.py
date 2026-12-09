import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    RAW = "debug_info.components.fall_age.last_history_value"

    # ---------- 1. situation check ----------
    # Situation (Fidelity): a falling state with an age, i.e. a run of closes under the 200-day mean.
    # This means a raw MovingAverageAgeComponent value < 0. Expected side: short (forecast < 0).
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            active = fc.notna() & (fc != 0)
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            situ = raw.notna() & (raw < 0)
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc < 0)).sum())
    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.90)

    main_name = "OLS slope of excess 10-bar return on abs(forecast), grid cases with forecast < 0"
    thr = "confirm: slope < 0 with t <= -2 and top-third mean excess < 0; reject: slope > 0 with t >= +2"
    sup_name = "mean excess 10-bar return of top third of cases by abs(forecast)"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a nonzero forecast are short bars with closes "
                           "under the 200-day mean (raw fall_age < 0). The plan's falling-state short "
                           "and the config's forecast disagree."),
            "reading": "Situation taken as raw fall_age < 0 with forecast < 0; missing raw values count as disagreement.",
        }

    # ---------- 2. criterion ----------
    # holding: each coin's mean non-overlapping 10-bar return over all its windows
    hold = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    rets.append(c[i + H] / c[i] - 1.0)
        hold[coin] = float(np.mean(rets)) if rets else np.nan

    rows = []
    for coin, wins in bars.items():
        if not np.isfinite(hold.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            days = ts.dt.floor("D").astype(str).to_numpy()
            for i in range(0, len(c) - H, H):
                if not (np.isfinite(fc[i]) and fc[i] < 0):
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                r = c[i + H] / c[i] - 1.0
                rows.append((coin, str(w), days[i], abs(fc[i]), r - hold[coin]))

    n_cases = len(rows)
    n_windows = len(set(r[1] for r in rows))
    n_days = len(set(r[2] for r in rows))
    counts = {"independent grid cases": n_cases, "windows with cases": n_windows,
              "days with cases": n_days}

    slope = None
    tstat = None
    top_mean = None
    if n_cases >= 3:
        a = np.array([r[3] for r in rows], dtype=float)
        y = np.array([r[4] for r in rows], dtype=float)
        d = np.array([r[2] for r in rows])
        X = np.column_stack([np.ones(n_cases), a])
        XtX = X.T @ X
        if np.linalg.matrix_rank(XtX) == 2:
            XtX_inv = np.linalg.inv(XtX)
            beta = XtX_inv @ (X.T @ y)
            e = y - X @ beta
            meat = np.zeros((2, 2))
            for day in np.unique(d):
                m = d == day
                s = (X[m] * e[m][:, None]).sum(axis=0)
                meat += np.outer(s, s)
            V = XtX_inv @ meat @ XtX_inv
            slope = float(beta[1])
            se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
            tstat = float(slope / se) if np.isfinite(se) and se > 0 else None
        order = np.argsort(-a, kind="mergesort")
        k = n_cases // 3
        if k > 0:
            top_mean = float(np.mean(y[order[:k]]))

    sup_pass = None if top_mean is None else bool(top_mean < 0)

    if n_cases < 100 or n_windows < 8:
        status = "not observable"
        decided = (f"The minimum counts are not reached: {n_cases} grid cases (need 100) "
                   f"in {n_windows} windows (need 8).")
    elif tstat is None or slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm rule nor the reject rule is met."
    elif slope < 0 and tstat <= -2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope is negative with t <= -2 and the top-third mean excess return is below 0."
        else:
            status = "inconclusive"
            decided = "The slope is confirming (t <= -2), but the top-third mean excess return is not below 0."
    elif slope > 0 and tstat >= 2:
        status = "rejected"
        decided = "The slope of excess return on forecast size is positive with t >= +2."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and +2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": None if tstat is None else
                         {"name": "t, SE clustered by day (CR0)", "value": tstat},
                         "threshold": thr},
        "supporting_check": {"name": sup_name, "value": top_mean, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": ("Several literal choices were made: the grid is positions 0,10,... of each window with a full 10 bars ahead; "
                    "holding is each coin's mean 10-bar return on that grid over all its windows; "
                    "the t uses CR0 day-clustered errors without small-sample correction; "
                    "the top third is the n//3 largest abs(forecast) cases; "
                    "the 'windows' minimum counts distinct window labels; "
                    "the plan's minimums for cases and windows are reported as 'not observable'."),
    }
