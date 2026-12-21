import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    BAND = 2.0
    RISE_COL = "debug_info.components.rise_3d.last_history_value"
    BREADTH_COL = "debug_info.components.breadth_3d.last_history_value"

    reading = ("Situation from the recorded raw values of rise_3d (>0) and breadth_3d (centred up-share >0, i.e. share >0.5), "
               "recomputed from closes and other_close_k (3 bars back, same window, share over the other coins with both closes present) where not recorded; "
               "a case is the first bar of each 5-bar grid cell (from each window's first row) where the short forecast rises by at least the 2-point band "
               "from its lowest level since its last bet (from 0 after flat or a side change); drift is the coin's mean 5-bar return on the 0,5,10,... grid of all its windows; "
               "t uses the cases' deviations from the mean summed per UTC day of the signal (cluster standard error with G/(G-1)); "
               "the supporting split puts |forecast| > median in the upper half and the rest in the lower half; "
               "the plan's minimums (100 cases, 60 days) unmet give 'not observable' as the workflow requires.")

    n_active = 0
    n_agree = 0
    cases = []  # dicts: coin, ts, u, absf

    for coin, wins in bars.items():
        # coin's normal drift over all its windows
        drift_rets = []
        for w, df in wins.items():
            c = df["close"].to_numpy(dtype=float)
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    drift_rets.append(c[p + H] / c[p] - 1.0)
        drift = float(np.mean(drift_rets)) if drift_rets else np.nan

        for w, df in wins.items():
            df = df.reset_index(drop=True)
            n = len(df)
            if n == 0:
                continue
            close = df["close"].to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)

            # price recomputation of the situation's two conditions
            rise_px = np.full(n, np.nan)
            rise_px[3:] = close[3:] / close[:-3] - 1.0
            other_cols = [c for c in df.columns if c.startswith("other_close_")]
            up_cnt = np.zeros(n)
            valid_cnt = np.zeros(n)
            for oc in other_cols:
                o = pd.to_numeric(df[oc], errors="coerce").to_numpy(dtype=float)
                prev = np.full(n, np.nan)
                prev[3:] = o[:-3]
                ok = np.isfinite(o) & np.isfinite(prev)
                up_cnt += (ok & (o > prev)).astype(float)
                valid_cnt += ok.astype(float)
            with np.errstate(invalid="ignore", divide="ignore"):
                share_px = np.where(valid_cnt > 0, up_cnt / valid_cnt, np.nan)
            breadth_px = share_px - 0.5

            rise_rec = pd.to_numeric(df[RISE_COL], errors="coerce").to_numpy(dtype=float) if RISE_COL in df.columns else np.full(n, np.nan)
            br_rec = pd.to_numeric(df[BREADTH_COL], errors="coerce").to_numpy(dtype=float) if BREADTH_COL in df.columns else np.full(n, np.nan)
            rise = np.where(np.isfinite(rise_rec), rise_rec, rise_px)
            breadth = np.where(np.isfinite(br_rec), br_rec, breadth_px)
            situation = np.isfinite(rise) & np.isfinite(breadth) & (rise > 0) & (breadth > 0)

            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc < 0)).sum())

            # bets on the short side
            base = 0.0
            taken_cells = set()
            for t in range(n):
                f = fc[t]
                if f < 0:
                    m = -f
                    if m - base >= BAND:
                        base = m
                        cell = t // H
                        if cell not in taken_cells:
                            taken_cells.add(cell)
                            if t + H < n and np.isfinite(close[t]) and np.isfinite(close[t + H]) \
                                    and close[t] > 0 and np.isfinite(drift):
                                r = close[t + H] / close[t] - 1.0
                                u = -(r - drift)
                                cases.append({"coin": coin, "day": ts.iloc[t].floor("D"),
                                              "u": float(u), "absf": float(abs(f))})
                    else:
                        base = min(base, m)
                else:
                    base = 0.0

    agreement = (n_agree / n_active) if n_active > 0 else None
    mm_name = "mean unusual move per short case over 5 bars (short direction, drift removed)"
    thr = "confirm: mean > 0 with day-clustered t >= 2 and the check passing; reject: mean < 0 with t <= -2"

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"cases": 0, "distinct days with cases": 0},
            "decided_by": "The forecast is never active, so there are fewer than 100 cases and fewer than 60 days with cases.",
            "reading": reading,
        }

    passed_sit = agreement >= 0.9
    if not passed_sit:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": None,
            "decided_by": (f"Only {agreement:.1%} of the active bars are short bars where the coin's 3-day return is above 0 "
                           "and more than half of the other coins rose over 3 days, below the 90 % required."),
            "reading": reading,
        }

    cdf = pd.DataFrame(cases)
    n_cases = int(len(cdf))
    n_days = int(cdf["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days with cases": n_days}

    mean_u = float(cdf["u"].mean()) if n_cases else None
    t_val = None
    if n_cases >= 2 and n_days >= 2:
        dev = cdf["u"] - mean_u
        dsum = dev.groupby(cdf["day"]).sum().to_numpy()
        G = len(dsum)
        var = (dsum ** 2).sum() * G / (G - 1) / (n_cases ** 2)
        se = np.sqrt(var)
        t_val = float(mean_u / se) if se > 0 else None

    sup = None
    sup_pass = None
    if n_cases >= 2:
        med = cdf["absf"].median()
        up = cdf.loc[cdf["absf"] > med, "u"]
        lo = cdf.loc[cdf["absf"] <= med, "u"]
        if len(up) > 0 and len(lo) > 0:
            diff = float(up.mean() - lo.mean())
            sup_pass = bool(diff > 0)
            sup = {"name": "mean unusual move, upper minus lower half of |forecast|", "value": diff, "passed": sup_pass}
        else:
            sup = {"name": "mean unusual move, upper minus lower half of |forecast|", "value": None, "passed": None}
    else:
        sup = {"name": "mean unusual move, upper minus lower half of |forecast|", "value": None, "passed": None}

    main = {"name": mm_name, "value": mean_u,
            "statistic": ({"name": "t of the mean, cases of one day summed", "value": t_val} if t_val is not None else None),
            "threshold": thr}

    if n_cases < 100 or n_days < 60:
        missing = []
        if n_cases < 100:
            missing.append(f"{n_cases} cases (fewer than 100)")
        if n_days < 60:
            missing.append(f"{n_days} distinct days with cases (fewer than 60)")
        status = "not observable"
        decided = "The plan's minimum count is not reached: " + " and ".join(missing) + "."
    elif t_val is None:
        status = "inconclusive"
        decided = "The t could not be computed (zero standard error), so neither the confirm nor the reject rule is met."
    elif mean_u > 0 and t_val >= 2 and sup_pass:
        status = "confirmed"
        decided = "The mean unusual move is positive with t >= 2 and the upper |forecast| half beats the lower half."
    elif mean_u < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean unusual move is negative with t <= -2: the coin rises against its drift after broad rises."
    elif mean_u > 0 and t_val >= 2:
        status = "inconclusive"
        decided = "The mean unusual move is positive with t >= 2 but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
