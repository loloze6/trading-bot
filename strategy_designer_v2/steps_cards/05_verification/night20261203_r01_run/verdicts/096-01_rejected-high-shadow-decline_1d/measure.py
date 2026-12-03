import numpy as np
import pandas as pd
from scipy import stats


def _to_time(s):
    s = pd.Series(s)
    if pd.api.types.is_numeric_dtype(s):
        v = s.astype(float)
        med = np.nanmedian(v.values) if len(v) else 0.0
        if med > 1e17:
            unit = "ns"
        elif med > 1e14:
            unit = "us"
        elif med > 1e11:
            unit = "ms"
        else:
            unit = "s"
        return pd.to_datetime(v, unit=unit, utc=True)
    return pd.to_datetime(s, utc=True)


def measure(bars):
    H = 3
    LOOK = 20
    BAND = 2.0
    MIN_CASES = 30
    MIN_DAYS = 30
    EPS = 1e-12

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            hi = df["high"].astype(float)
            lo = df["low"].astype(float)
            op = df["open"].astype(float)
            cl = df["close"].astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)

            prior_hi = hi.shift(1).rolling(LOOK, min_periods=LOOK).max()
            prior_lo = lo.shift(1).rolling(LOOK, min_periods=LOOK).min()
            rng = hi - lo
            loc = (cl - lo) / rng.where(rng > 0)

            computable = prior_hi.notna() & prior_lo.notna() & loc.notna()
            new_high = hi > prior_hi + EPS
            no_new_low = (lo >= prior_lo - EPS) & (cl >= prior_lo - EPS)
            lower_half = loc <= 0.5 + EPS
            situation = new_high & no_new_low & lower_half

            active = (fc != 0) & computable
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean sign-flipped drift-removed 3-bar return after a new short bet"
    threshold = "confirm: mean > 0 with t >= 2 and Spearman > 0; reject: t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": 0, "distinct days": 0, "active bars checked": n_active},
            "decided_by": ("No active bars could be checked against the plan's situation."
                           if n_active == 0 else
                           "Fewer than 90% of the bars with a non-zero forecast are short bets on a new 20-day high "
                           "with no new 20-day low and a close in the lower half of the day's range."),
            "reading": "Situation recomputed from prices: high above the prior 20 bars' highs, low and close at or above "
                       "the prior 20 bars' low, close location <= 0.5; bars without 20 prior bars in the window are left out.",
        }

    # ---------- 2. criterion ----------
    case_moves = []
    case_abs_fc = []
    case_days = []

    for coin, wins in bars.items():
        # coin's normal 3-bar drift: non-overlapping grid of all its windows
        grid_rets = []
        prepared = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            cl = df["close"].astype(float).values
            n = len(cl)
            for p in range(0, n - H, H):
                if np.isfinite(cl[p]) and np.isfinite(cl[p + H]) and cl[p] > 0:
                    grid_rets.append(cl[p + H] / cl[p] - 1.0)
            prepared.append(df)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for df in prepared:
            cl = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            ts = _to_time(df["timestamp"]).dt.floor("D").values
            n = len(df)
            ref = 0.0
            seen_cells = set()
            for t in range(n):
                m = -fc[t] if fc[t] < 0 else 0.0
                if m <= 0:
                    ref = 0.0
                    continue
                if m - ref >= BAND:
                    ref = m
                    cell = t // H
                    if cell in seen_cells:
                        continue
                    seen_cells.add(cell)
                    if t + H < n and np.isfinite(cl[t]) and np.isfinite(cl[t + H]) and cl[t] > 0:
                        r = cl[t + H] / cl[t] - 1.0
                        case_moves.append(-(r - drift))
                        case_abs_fc.append(abs(fc[t]))
                        case_days.append(ts[t])
                else:
                    ref = min(ref, m)

    x = np.array(case_moves, dtype=float)
    n_cases = int(len(x))
    days = pd.Series(pd.to_datetime(case_days)) if n_cases else pd.Series([], dtype="datetime64[ns]")
    n_days = int(days.nunique()) if n_cases else 0

    mean = float(np.mean(x)) if n_cases else None
    t_val = None
    if n_cases >= 2 and n_days >= 2:
        dev = x - mean
        S = pd.Series(dev).groupby(days.values).sum().values
        G = len(S)
        var_mean = (G / (G - 1)) * float(np.sum(S ** 2)) / (n_cases ** 2)
        if var_mean > 0:
            t_val = float(mean / np.sqrt(var_mean))

    rho = None
    if n_cases >= 3:
        r, _ = stats.spearmanr(np.array(case_abs_fc), x)
        if np.isfinite(r):
            rho = float(r)
    sup_pass = None if rho is None else bool(rho > 0)

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"The plan's minimum of {MIN_CASES} cases on {MIN_DAYS} distinct days is not reached "
                   f"({n_cases} cases on {n_days} days).")
    elif t_val is not None and mean > 0 and t_val >= 2 and sup_pass:
        status = "confirmed"
        decided = "The mean drift-removed fall is above 0 with t >= 2 and the Spearman correlation is above 0."
    elif t_val is not None and t_val <= -2:
        status = "rejected"
        decided = "The mean drift-removed fall has t <= -2: the coin rises more than its usual drift."
    elif t_val is not None and t_val >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the Spearman correlation is at or below 0, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean,
            "statistic": None if t_val is None else {"name": "t of the mean, same-day cases summed", "value": t_val},
            "threshold": threshold,
        },
        "supporting_check": {"name": "Spearman(|forecast|, drift-removed fall) > 0", "value": rho, "passed": sup_pass},
        "counts": {"cases": n_cases, "distinct days": n_days},
        "decided_by": decided,
        "reading": "A case is the first short bet (forecast magnitude rising >= 2 from its lowest level since the last bet, "
                   "reset to 0 when flat) in each 3-bar grid cell of a window counted from its first row, its return taken "
                   "from that bet's close, the drift being the coin's mean non-overlapping 3-bar return over all its windows, "
                   "and the t clusters cases by UTC day with a G/(G-1) correction.",
    }
