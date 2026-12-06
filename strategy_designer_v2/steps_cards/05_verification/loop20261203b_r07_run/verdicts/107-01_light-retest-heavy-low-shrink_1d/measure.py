import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    PERIOD = 30
    VOL_PERIOD = 20
    BAND = 2.0
    HEAVY = 1.5
    H = 5
    BET_BAND = 2.0
    EPS = 1e-9

    # ---------- 1. Situation check (from prices, the plan's Fidelity) ----------
    n_active = 0
    n_agree = 0
    n_active_uncheckable = 0

    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            low = d["low"].astype(float).values
            close = d["close"].astype(float).values
            vol = d["volume"].astype(float).values
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            n = len(d)
            for t in range(n):
                if fc[t] == 0:
                    continue
                # need bars t-30..t-1 and, for the low day, its 20 prior bars
                if t < PERIOD + VOL_PERIOD:
                    n_active_uncheckable += 1
                    continue
                lows = low[t - PERIOD:t]
                if np.any(~np.isfinite(lows)):
                    n_active_uncheckable += 1
                    continue
                j = t - PERIOD + int(np.argmin(lows))
                prior_low = low[j]
                pv = vol[j - VOL_PERIOD:j]
                if np.any(~np.isfinite(pv)) or not np.isfinite(vol[j]):
                    n_active_uncheckable += 1
                    continue
                mv = pv.mean()
                heavy = mv > 0 and vol[j] / mv >= HEAVY - EPS
                dist = (close[t] / prior_low - 1.0) * 100.0 if prior_low > 0 else np.nan
                near = np.isfinite(dist) and (-BAND - EPS <= dist <= BAND + EPS)
                lighter = np.isfinite(vol[t]) and vol[t] < vol[j]
                side_ok = fc[t] > 0  # a fall... no: outcome is a rise -> long
                n_active += 1
                if heavy and near and lighter and side_ok:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    reading = (
        "The situation is checked on active bars with at least 50 prior bars in their window "
        "(30-day low plus the low day's 20-day volume mean), others are left out of the check; the 30-day low is "
        "the lowest low of bars t-30..t-1 (earliest bar on ties), 'near' is a close within +/-2 % of it, 'heavy' is the "
        "low day's volume at least 1.5x the mean of its 20 prior bars, 'lighter' is today's volume below the low day's; "
        "a case is the first bet (forecast rise of >=2 points from its lowest level since the last bet, from 0 after "
        "flat) in each 5-bar grid cell from each window's first row, cases whose 5-bar return leaves the window are "
        "dropped, and the t is the t of the mean of the per-day summed unusual moves."
    )

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": "mean 5-bar unusual move of cases", "value": None,
                             "statistic": None,
                             "threshold": "mean > 0 with t >= 2 (confirm); mean < 0 with t <= -2 (reject)"},
            "supporting_check": None,
            "counts": {"cases": 0, "distinct days": 0},
            "decided_by": "No checkable active bar: the strategy took no position the situation check could read.",
            "reading": reading,
        }

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active), "active bars agreeing": int(n_agree)},
            "decided_by": ("Fewer than 90 % of the active bars are light-volume long retests (close within 2 % of a "
                           "30-day low made on volume >= 1.5x its prior 20-day mean); the config's positions and the "
                           "plan's situation disagree."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    # coin's normal 5-bar drift: non-overlapping grid over all windows
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = df["close"].astype(float).values
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    rets.append(c[p + H] / c[p] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []  # (day, forecast, unusual)
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            c = d["close"].astype(float).values
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            ref = 0.0
            bets = []
            for t in range(n):
                f = fc[t]
                if f <= 0:
                    ref = 0.0
                    continue
                if f - ref >= BET_BAND - EPS:
                    bets.append(t)
                    ref = f
                else:
                    ref = min(ref, f)
            seen = set()
            for t in bets:
                cell = t // H
                if cell in seen:
                    continue
                seen.add(cell)
                if t + H >= n:
                    continue
                if not (np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0):
                    continue
                if not np.isfinite(drift.get(coin, np.nan)):
                    continue
                r = c[t + H] / c[t] - 1.0
                cases.append((ts.iloc[t].date().isoformat(), float(fc[t]), r - drift[coin]))

    n_cases = len(cases)
    days = sorted(set(x[0] for x in cases))
    n_days = len(days)
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    mean_u = float(np.mean([x[2] for x in cases])) if n_cases else None
    t_val = None
    if n_days >= 2:
        s = pd.Series([x[2] for x in cases], index=[x[0] for x in cases]).groupby(level=0).sum()
        sd = s.std(ddof=1)
        if sd > 0:
            t_val = float(s.mean() / (sd / np.sqrt(len(s))))
    rho = None
    if n_cases >= 3:
        fv = np.array([x[1] for x in cases])
        uv = np.array([x[2] for x in cases])
        if np.std(fv) > 0 and np.std(uv) > 0:
            rho = float(stats.spearmanr(fv, uv).correlation)

    main = {"name": "mean 5-bar unusual move of cases (return minus coin's mean 5-bar return)",
            "value": mean_u,
            "statistic": {"name": "t of the mean, cases of one day summed", "value": t_val} if t_val is not None else None,
            "threshold": "confirm: mean > 0 with t >= 2 and rank correlation > 0; reject: mean < 0 with t <= -2"}
    supp = {"name": "Spearman rank correlation of forecast at signal vs unusual move",
            "value": rho,
            "passed": (bool(rho > 0) if rho is not None else None)}

    if n_cases < 30 or n_days < 20:
        status = "not observable"
        decided = ("Minimum count not reached: %d cases (30 needed) on %d distinct days (20 needed)."
                   % (n_cases, n_days))
    elif t_val is None or mean_u is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_u > 0 and t_val >= 2:
        if rho is not None and rho > 0:
            status = "confirmed"
            decided = "Confirm: the mean unusual move is above 0 with t >= 2 and the rank correlation is above 0."
        else:
            status = "inconclusive"
            decided = "Inconclusive: a confirming t with a rank correlation of 0 or below."
    elif mean_u < 0 and t_val <= -2:
        status = "rejected"
        decided = "Reject: the mean unusual move is below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "Inconclusive: the t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
