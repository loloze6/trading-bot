import numpy as np
import pandas as pd


def measure(bars):
    H = 18
    BAND = 2.0
    MAX_RUN = 30
    MIN_CASES = 30
    MIN_DAYS = 30

    def _prep(df):
        df = df.copy()
        df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
        df = df.sort_values("timestamp").reset_index(drop=True)
        df["forecast"] = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
        df["close"] = pd.to_numeric(df["close"], errors="coerce")
        return df

    def _uprun(close):
        # length of the up-close run that the current down close breaks (0 elsewhere)
        n = len(close)
        up = np.zeros(n, dtype=bool)
        down = np.zeros(n, dtype=bool)
        if n > 1:
            d = close[1:] - close[:-1]
            up[1:] = d > 0
            down[1:] = d < 0
        run_up = np.zeros(n, dtype=int)
        for i in range(1, n):
            run_up[i] = run_up[i - 1] + 1 if up[i] else 0
        out = np.zeros(n, dtype=int)
        for i in range(1, n):
            if down[i]:
                out[i] = min(run_up[i - 1], MAX_RUN)
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        prepared[coin] = {}
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = _prep(df)
            prepared[coin][w] = d
            close = d["close"].to_numpy(dtype=float)
            f = d["forecast"].to_numpy(dtype=float)
            event = _uprun(close) >= 2
            active = f != 0
            n_active += int(active.sum())
            n_agree += int((active & event & (f > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean unusual 18-bar move per case (return from signal close minus coin's normal 18-bar drift)"
    main_thr = "confirm: mean > 0 with day-clustered t >= 2 and supporting difference > 0; reject: mean < 0 with t <= -2"
    sup_name = "mean unusual move, upper half minus lower half of entry forecast (split at median)"
    reading = ("Cases are long bets (forecast rise of >= 2 from its lowest level since the last bet, from 0 after a flat), "
               "the first bet of each 18-bar grid cell per coin and window; the situation is checked as a down close after "
               ">= 2 up closes (counted inside the window) with a positive forecast, the rising-calm profile being added by code; "
               "the upper half is entry forecast above the median and the lower half at or below it; "
               "'fewer than 30 cases on fewer than 30 distinct days' is read as both minimums (30 cases and 30 days) being required; "
               "the clustered t uses per-day summed deviations with a G/(G-1) correction.")

    if agreement is not None and not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None, "active bars": n_active},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are long bars on a first down close after "
                           "a run of at least 2 up closes, as the plan's situation requires."),
            "reading": reading,
        }

    # ---------- 2. normal drift per coin ----------
    drift = {}
    for coin, wins in prepared.items():
        rets = []
        for w, d in wins.items():
            c = d["close"].to_numpy(dtype=float)
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    rets.append(c[p + H] / c[p] - 1.0)
        drift[coin] = float(np.mean(rets)) if len(rets) else np.nan

    # ---------- 3. cases ----------
    cases = []
    for coin, wins in prepared.items():
        for w, d in wins.items():
            c = d["close"].to_numpy(dtype=float)
            f = d["forecast"].to_numpy(dtype=float)
            ts = d["timestamp"]
            n = len(d)
            ref = 0.0
            taken_cells = set()
            for t in range(n):
                ft = f[t]
                bet = False
                if ft <= 0:
                    ref = 0.0
                else:
                    if ft - ref >= BAND:
                        bet = True
                        ref = ft
                    else:
                        ref = min(ref, ft)
                if not bet:
                    continue
                cell = t // H
                if cell in taken_cells:
                    continue
                taken_cells.add(cell)
                if t + H >= n:
                    continue
                if not (np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0):
                    continue
                if not np.isfinite(drift.get(coin, np.nan)):
                    continue
                r = c[t + H] / c[t] - 1.0
                cases.append({
                    "unusual": r - drift[coin],
                    "forecast": ft,
                    "day": ts.iloc[t].strftime("%Y-%m-%d"),
                })

    n_cases = len(cases)
    days = sorted(set(x["day"] for x in cases))
    n_days = len(days)
    counts = {"cases": n_cases, "distinct days": n_days}

    mean_u = None
    t_stat = None
    diff = None
    sup_passed = None
    if n_cases > 0:
        u = np.array([x["unusual"] for x in cases], dtype=float)
        fc = np.array([x["forecast"] for x in cases], dtype=float)
        dy = np.array([x["day"] for x in cases])
        mean_u = float(u.mean())
        dev = pd.Series(u - mean_u).groupby(dy).sum().to_numpy()
        G = len(dev)
        if G > 1:
            se = np.sqrt(G / (G - 1.0) * np.sum(dev ** 2)) / n_cases
            t_stat = float(mean_u / se) if se > 0 else None
        med = float(np.median(fc))
        upper = u[fc > med]
        lower = u[fc <= med]
        if len(upper) > 0 and len(lower) > 0:
            diff = float(upper.mean() - lower.mean())
            sup_passed = bool(diff > 0)
        else:
            sup_passed = False

    stat = {"name": "t of the mean, clustered by day", "value": t_stat} if t_stat is not None else None
    sup = {"name": sup_name, "value": diff, "passed": sup_passed}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"The plan's minimum of 30 cases on 30 distinct days is not reached "
                   f"({n_cases} cases on {n_days} days).")
    elif t_stat is None:
        status = "inconclusive"
        decided = "The clustered t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_u > 0 and t_stat >= 2 and sup_passed:
        status = "confirmed"
        decided = "The mean unusual move is positive with t >= 2 and the upper-minus-lower half difference is above 0."
    elif mean_u > 0 and t_stat >= 2:
        status = "inconclusive"
        decided = "The mean unusual move has t >= 2 but the supporting difference is at or below 0, which the plan calls inconclusive."
    elif mean_u < 0 and t_stat <= -2:
        status = "rejected"
        decided = "The mean unusual move is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t of the mean unusual move lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": passed},
        "main_measure": {"name": main_name, "value": mean_u, "statistic": stat, "threshold": main_thr},
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
