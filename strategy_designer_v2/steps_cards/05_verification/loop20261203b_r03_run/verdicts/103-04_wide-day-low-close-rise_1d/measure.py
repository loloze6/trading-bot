import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    BAND = 2.0
    MIN_CASES = 30
    MIN_DAYS = 20

    def to_ts(s):
        if np.issubdtype(s.dtype, np.number):
            unit = "ms" if s.dropna().abs().max() > 1e11 else "s"
            return pd.to_datetime(s, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            hi = pd.to_numeric(df["high"], errors="coerce").to_numpy(dtype=float)
            lo = pd.to_numeric(df["low"], errors="coerce").to_numpy(dtype=float)
            cl = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            rng = hi - lo
            with np.errstate(divide="ignore", invalid="ignore"):
                loc = np.where(rng > 0, (cl - lo) / rng, np.nan)
            situation = np.nan_to_num(loc, nan=1.0) < 0.5
            active = np.nan_to_num(f, nan=0.0) != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (f > 0)).sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.9
    else:
        agreement = None
        passed = True

    main_name = "mean unusual 5-bar move per case (return minus coin's normal 5-bar drift)"
    main_thr = "confirm: mean > 0 with day-clustered t >= 2 over >= 30 cases; reject: mean < 0 with t <= -2 over >= 30 cases"
    reading = ("Situation recomputed from prices as close location (close-low)/(high-low) < 0.5 with a positive forecast "
               "(zero-range bars count as outside it); cases are bets (forecast rise >= 2 points from its lowest long level "
               "since the last bet, reset at 0 after a flat) taking the first bet in each 5-bar grid cell from each window's "
               "first row, dropping cases without 5 bars left in the window; the median split puts cases with forecast above "
               "the median in the upper half and the rest in the lower half; the minimums are read as both 30 cases and "
               "20 distinct days, either one unmet making it not observable.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are lower-half-close days held long "
                           f"(agreement {agreement:.3f}): the config does not trade the plan's situation on its side."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    case_ret, case_coin, case_f, case_day = [], [], [], []
    drift = {}
    for coin, wins in bars.items():
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            cl = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            f = np.nan_to_num(pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float), nan=0.0)
            ts = to_ts(df["timestamp"])
            n = len(df)
            # normal drift grid
            for i in range(0, n - H, H):
                if np.isfinite(cl[i]) and np.isfinite(cl[i + H]) and cl[i] > 0:
                    grid_rets.append(cl[i + H] / cl[i] - 1.0)
            # bets
            bet = np.zeros(n, dtype=bool)
            ref = 0.0
            for i in range(n):
                fi = f[i]
                if fi <= 0:
                    ref = 0.0
                    continue
                if fi - ref >= BAND:
                    bet[i] = True
                    ref = fi
                else:
                    ref = min(ref, fi)
            for start in range(0, n, H):
                idx = np.where(bet[start:start + H])[0]
                if len(idx) == 0:
                    continue
                t = start + int(idx[0])
                if t + H >= n:
                    continue
                if not (np.isfinite(cl[t]) and np.isfinite(cl[t + H]) and cl[t] > 0):
                    continue
                case_ret.append(cl[t + H] / cl[t] - 1.0)
                case_coin.append(coin)
                case_f.append(f[t])
                case_day.append(ts.iloc[t].floor("D"))
        drift[coin] = float(np.mean(grid_rets)) if len(grid_rets) else np.nan

    um = np.array([r - drift.get(c, np.nan) for r, c in zip(case_ret, case_coin)], dtype=float)
    fc = np.array(case_f, dtype=float)
    days = np.array(case_day, dtype=object)
    ok = np.isfinite(um)
    um, fc, days = um[ok], fc[ok], days[ok]
    n_cases = int(len(um))
    n_days = int(len(set(days.tolist()))) if n_cases else 0

    mean_um = float(np.mean(um)) if n_cases else None
    t_stat = None
    if n_cases >= 2 and n_days >= 2:
        dev = pd.Series(um - mean_um).groupby(pd.Series(days)).sum().to_numpy()
        D = len(dev)
        var = (D / (D - 1)) * np.sum(dev ** 2) / (n_cases ** 2)
        se = np.sqrt(var)
        t_stat = float(mean_um / se) if se > 0 else None

    diff = None
    if n_cases >= 2:
        med = np.median(fc)
        up = um[fc > med]
        lw = um[fc <= med]
        if len(up) > 0 and len(lw) > 0:
            diff = float(np.mean(up) - np.mean(lw))
    sup_pass = (diff is not None and diff > 0)

    counts = {"cases": n_cases, "distinct days": n_days}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"Minimum count not reached: {n_cases} cases (need 30) on {n_days} distinct days (need 20).")
    elif t_stat is not None and mean_um > 0 and t_stat >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "Confirm rule met: mean unusual move > 0 with t >= 2 over >= 30 cases, and upper-minus-lower half difference > 0."
        else:
            status = "inconclusive"
            decided = "Inconclusive rule: a positive t >= 2 whose upper-minus-lower difference is 0 or below."
    elif t_stat is not None and mean_um < 0 and t_stat <= -2:
        status = "rejected"
        decided = "Reject rule met: mean unusual move < 0 with t <= -2 over >= 30 cases."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: t between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": {
            "name": main_name,
            "value": mean_um,
            "statistic": None if t_stat is None else {"name": "t of the mean, cases of one day taken together", "value": t_stat},
            "threshold": main_thr,
        },
        "supporting_check": {
            "name": "mean unusual move, upper-half forecast minus lower-half forecast",
            "value": diff,
            "passed": bool(sup_pass) if diff is not None else None,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
