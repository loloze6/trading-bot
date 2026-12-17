import numpy as np
import pandas as pd


def measure(bars):
    FWD = "debug_info.components.fwd.last_history_value"
    H = 6
    PERIOD = 24
    LEVEL = 0.3

    def _num(s):
        return pd.to_numeric(s, errors="coerce")

    # ---------- 1. Situation check ----------
    # rank24 = 24-bar mean of coin_rank (place in 0..1) minus 0.5, computed inside each window only.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = _num(df["forecast"]).to_numpy(dtype=float)
            cr = _num(df["coin_rank"])
            rank24 = (cr.rolling(PERIOD, min_periods=PERIOD).mean() - 0.5).to_numpy(dtype=float)
            known = np.isfinite(rank24) & np.isfinite(fc)
            active = known & (fc != 0)
            top = rank24 >= LEVEL - 1e-12
            bottom = rank24 <= -LEVEL + 1e-12
            ok = (top & (fc > 0)) | (bottom & (fc < 0))
            n_active += int(active.sum())
            n_agree += int((active & ok).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "mean signed excess 6-bar move of the coin against the market"
    threshold = "confirm: mean > 0 with day-clustered t >= 2 and slope > 0; reject: mean < 0 with t <= -2"
    reading = ("The rank24 situation is rebuilt as the within-window 24-bar mean of coin_rank minus 0.5 "
               "(bars of a window's first 23 rows, where it cannot be computed, are left out of the agreement); "
               "all coins present in the record are used together; the coin's mean is taken over every grid bar t "
               "of all its windows whose bar t+6 is in the same window; the day-clustered t sums the cases' "
               "deviations per UTC day of bar t, with standard error sqrt(D/(D-1) * sum of squared day sums) / n; "
               "the minimum counts (100 cases, 30 days) give 'not observable' when unmet.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are bars where the 24-bar mean "
                           "place minus 0.5 is >= +0.3 with a positive forecast or <= -0.3 with a negative one"
                           + ("" if n_active > 0 else " (no active bar could be checked)") + "."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    case_rows = []
    for coin, wins in bars.items():
        grid_vals = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0 or FWD not in df.columns:
                continue
            fc = _num(df["forecast"]).to_numpy(dtype=float)
            fwd = _num(df[FWD]).to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for t in range(0, n - H, H):
                v = fwd[t + H]
                if np.isfinite(v):
                    grid_vals.append(v)
                    if np.isfinite(fc[t]) and fc[t] != 0:
                        coin_cases.append((v, fc[t], ts.iloc[t].date()))
        if not grid_vals or not coin_cases:
            continue
        mu = float(np.mean(grid_vals))
        for v, f, d in coin_cases:
            case_rows.append((v - mu, f, d))

    n_cases = len(case_rows)
    days = sorted({r[2] for r in case_rows})
    n_days = len(days)
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    if n_cases < 100 or n_days < 30:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": ("Minimum count not reached: " +
                           ("fewer than 100 cases" if n_cases < 100 else "") +
                           (" and " if (n_cases < 100 and n_days < 30) else "") +
                           ("cases on fewer than 30 distinct days" if n_days < 30 else "") + "."),
            "reading": reading,
        }

    excess = np.array([r[0] for r in case_rows], dtype=float)
    fcs = np.array([r[1] for r in case_rows], dtype=float)
    dkeys = [r[2] for r in case_rows]
    signed = excess * np.sign(fcs)
    mean = float(np.mean(signed))

    dev = pd.Series(signed - mean).groupby(pd.Series(dkeys)).sum().to_numpy(dtype=float)
    D = len(dev)
    var_sum = float(np.sum(dev ** 2)) * (D / (D - 1) if D > 1 else 1.0)
    se = np.sqrt(var_sum) / n_cases
    t = float(mean / se) if se > 0 else float("nan")

    xc = fcs - fcs.mean()
    sxx = float(np.sum(xc ** 2))
    slope = float(np.sum(xc * (excess - excess.mean())) / sxx) if sxx > 0 else float("nan")
    slope_ok = bool(np.isfinite(slope) and slope > 0)

    if mean > 0 and np.isfinite(t) and t >= 2 and slope_ok:
        status = "confirmed"
        decided = "The mean signed excess relative move is above 0 with t >= 2 and the supporting slope is above 0."
    elif mean < 0 and np.isfinite(t) and t <= -2:
        status = "rejected"
        decided = "The mean signed excess relative move is below 0 with t <= -2."
    elif np.isfinite(t) and t >= 2 and not slope_ok:
        status = "inconclusive"
        decided = "t >= 2 but the supporting slope is not above 0, so the idea is neither confirmed nor rejected."
    else:
        status = "inconclusive"
        decided = "t is between -2 and 2, so the idea is neither confirmed nor rejected."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": mean,
                         "statistic": {"name": "t of the mean, cases summed per day",
                                       "value": t if np.isfinite(t) else None},
                         "threshold": threshold},
        "supporting_check": {"name": "OLS slope of excess relative move at t+6 on forecast at t",
                             "value": slope if np.isfinite(slope) else None,
                             "passed": slope_ok},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
