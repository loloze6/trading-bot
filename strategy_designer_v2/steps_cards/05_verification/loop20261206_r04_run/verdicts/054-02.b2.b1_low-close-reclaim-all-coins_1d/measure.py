import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    PERIOD = 30
    BAND = 2.0
    FC = "forecast"

    # ---------- 1. Situation check: reclaimed 30-day-low pierce, long side ----------
    n_active = 0
    n_agree = 0
    n_active_unverifiable = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            low = pd.to_numeric(d["low"], errors="coerce")
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d[FC], errors="coerce").fillna(0.0)
            prior_low = low.shift(1).rolling(PERIOD, min_periods=PERIOD).min()
            depth = (prior_low - low) / prior_low * 100.0
            situation = (depth > 0) & (close >= prior_low)
            verifiable = prior_low.notna() & low.notna() & close.notna()
            active = fc != 0
            n_active_unverifiable += int((active & ~verifiable).sum())
            act_v = active & verifiable
            n_active += int(act_v.sum())
            n_agree += int((act_v & situation & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    reading_check = ("situation recomputed per window as low below the minimum low of the 30 prior bars "
                     "(bar t excluded) with close at or above it, long side; active bars in a window's first "
                     "30 rows cannot be verified and are left out of the agreement share")

    main_name = "forecast-weighted mean unusual 5-day move (vs coin's mean 5-day return)"
    threshold = "confirm: > 0 with t >= 2 and supporting difference > 0; reject: < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active),
                       "active bars unverifiable": int(n_active_unverifiable)},
            "decided_by": ("fewer than 90% of the bars with a non-zero forecast are long bars of a reclaimed "
                           "30-day-low pierce" if n_active > 0 else
                           "no verifiable bar with a non-zero forecast, so the forecast cannot be shown to follow the plan's situation"),
            "reading": reading_check + ".",
        }

    # ---------- 2. Criterion ----------
    cases = []  # (coin, date, forecast, r5)
    coin_drift = {}
    for coin, wins in bars.items():
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            n = len(d)
            # coin's normal 5-day drift: non-overlapping grid 0, 5, 10, ... per window
            for i in range(0, n - H, H):
                if np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0:
                    grid_rets.append(close[i + H] / close[i] - 1.0)
        coin_drift[coin] = float(np.mean(grid_rets)) if grid_rets else np.nan

    for coin, wins in bars.items():
        drift = coin_drift.get(coin, np.nan)
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d[FC], errors="coerce").fillna(0.0).values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            prev = np.concatenate([[0.0], fc[:-1]])
            rise = fc - prev
            n = len(d)
            last_kept = None
            for i in range(n):
                if not (rise[i] >= BAND and fc[i] > 0):
                    continue
                if last_kept is not None and i - last_kept <= H:
                    continue
                last_kept = i
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1) and c0 > 0) or not np.isfinite(drift):
                    continue
                r = c1 / c0 - 1.0
                cases.append((coin, ts.iloc[i].normalize(), float(fc[i]), r - drift))

    n_cases = len(cases)
    days = sorted(set(c[1] for c in cases))
    n_days = len(days)
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    reading = (reading_check + "; a case is a bar whose forecast is at least 2 points above the previous bar's "
               "(0 before a window's first bar), dropped if within 5 bars after the last kept case in the same window "
               "or if t+5 falls outside the window; the coin's drift is the mean of its non-overlapping 5-day returns "
               "over all windows; the t clusters the forecast-weighted deviations by calendar day; cases at the "
               "median forecast are in neither supporting group.")

    if n_cases < 30 or n_days < 30:
        return {
            "status": "not observable",
            "situation_check": {"agreement": float(agreement), "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "the plan's minimum of 30 cases on at least 30 distinct days is not reached",
            "reading": reading,
        }

    f = np.array([c[2] for c in cases])
    u = np.array([c[3] for c in cases])
    dates = [c[1] for c in cases]
    m = float(np.sum(f * u) / np.sum(f))

    dev = pd.Series(f * (u - m)).groupby(pd.Index(dates)).sum().values
    D = len(dev)
    se = np.sqrt(np.sum(dev ** 2) * D / (D - 1)) / np.sum(f) if D > 1 else np.nan
    t = float(m / se) if (np.isfinite(se) and se > 0) else float("nan")

    med = np.median(f)
    above = u[f > med]
    below = u[f < med]
    if len(above) >= 2 and len(below) >= 2:
        diff = float(above.mean() - below.mean())
        wt = stats.ttest_ind(above, below, equal_var=False)
        sup_passed = bool(diff > 0)
    else:
        diff = None
        sup_passed = None

    if np.isfinite(t) and m > 0 and t >= 2:
        if sup_passed:
            status = "confirmed"
            decided = "weighted mean unusual move above 0 with t >= 2 and supporting difference above 0"
        else:
            status = "inconclusive"
            decided = "confirming main measure but supporting difference at or below 0 (or not computable): inconclusive"
    elif np.isfinite(t) and m < 0 and t <= -2:
        status = "rejected"
        decided = "weighted mean unusual move below 0 with t <= -2"
    else:
        status = "inconclusive"
        decided = "t between -2 and 2 (neither confirm nor reject rule met): inconclusive"

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {"name": main_name, "value": m,
                         "statistic": {"name": "t of weighted mean, same-day cases pooled",
                                       "value": t if np.isfinite(t) else None},
                         "threshold": threshold},
        "supporting_check": {"name": "mean unusual move, forecast above minus below median (Welch)",
                             "value": diff, "passed": sup_passed},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
