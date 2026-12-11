import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    BAND = 2.0
    MIN_CASES = 30
    GAP_COL = "debug_info.components.near_gap.last_history_value"

    def gap_series(df):
        close = df["close"].astype(float).reset_index(drop=True)
        hi = close.rolling(30, min_periods=30).max()
        sd = close.pct_change().rolling(30, min_periods=30).std(ddof=1)
        d = (close - hi) / hi / sd
        d = d.replace([np.inf, -np.inf], np.nan)
        if GAP_COL in df.columns:
            rec = pd.to_numeric(df[GAP_COL], errors="coerce").reset_index(drop=True)
            d = rec.where(rec.notna(), d)
        return d.values

    n_active = 0
    n_agree = 0
    cases = []  # (coin, day, return, gap)
    drift = {}

    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            d = gap_series(df)
            n = len(df)

            # Normal 10-bar drift: non-overlapping grid returns, all windows
            for p in range(0, n - H, H):
                if close[p] > 0 and np.isfinite(close[p]) and np.isfinite(close[p + H]):
                    grid_rets.append(close[p + H] / close[p] - 1.0)

            # Situation check: active bars must be d >= -1 and short
            for i in range(n):
                if fc[i] != 0:
                    n_active += 1
                    if fc[i] < 0 and np.isfinite(d[i]) and d[i] >= -1.0 - 1e-9:
                        n_agree += 1

            # Short bets: a rise of the short forecast of at least the band
            ref = 0.0
            prev_short = False
            bet = np.zeros(n, dtype=bool)
            for i in range(n):
                if fc[i] < 0:
                    mag = -fc[i]
                    if not prev_short:
                        ref = 0.0
                    if mag - ref >= BAND - 1e-12:
                        bet[i] = True
                        ref = mag
                    else:
                        ref = min(ref, mag)
                    prev_short = True
                else:
                    ref = 0.0
                    prev_short = False

            # Once per 10-bar grid cell: the first bet in the cell
            for start in range(0, n, H):
                idx = [i for i in range(start, min(start + H, n)) if bet[i]]
                if not idx:
                    continue
                t = idx[0]
                if t + H >= n:
                    continue
                if not (np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] > 0):
                    continue
                r = close[t + H] / close[t] - 1.0
                coin_cases.append((coin, ts.iloc[t].floor("D"), r, d[t]))
        drift[coin] = float(np.mean(grid_rets)) if grid_rets else np.nan
        cases.extend(coin_cases)

    reading = ("The situation checked is the plan's near-high rule only (gap >= -1 swing, short side), from the recorded "
               "gap or recomputed from closes where missing; a case is the first short bet (a rise of the short forecast of "
               "at least 2 points) in each 10-bar grid cell with a full 10-bar return in its window; the minimum of 30 "
               "independent cases counts these cases; the day-pooled t uses per-day summed deviations with a D/(D-1) "
               "correction; the nearer half is the cases with gap at or above the median gap, the farther half those below.")

    main_name = "mean short-side unusual 10-bar move (return minus coin's normal 10-bar drift, short side)"
    threshold = "confirm: mean > 0 with t >= 2 (and nearer-minus-farther > 0); reject: mean < 0 with t <= -2"

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"independent cases": 0},
            "decided_by": "The book took no position, so fewer than 30 independent cases exist.",
            "reading": reading,
        }

    agreement = n_agree / n_active
    if agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90 % of the active bars are short bars with the close within one 30-day swing "
                           "of the 30-day closing high (gap >= -1), as the plan's situation requires."),
            "reading": reading,
        }

    rows = []
    for coin, day, r, g in cases:
        dr = drift.get(coin, np.nan)
        if not np.isfinite(dr) or not np.isfinite(r):
            continue
        rows.append((day, -(r - dr), g))
    n = len(rows)
    days = len(set(x[0] for x in rows))
    counts = {"independent cases": int(n), "days": int(days)}

    mean = float(np.mean([x[1] for x in rows])) if n else None
    tstat = None
    if n >= 2 and days >= 2:
        dev = pd.DataFrame({"day": [x[0] for x in rows], "v": [x[1] - mean for x in rows]})
        s = dev.groupby("day")["v"].sum().values
        var = (days / (days - 1.0)) * float(np.sum(s ** 2)) / (n ** 2)
        if var > 0:
            tstat = float(mean / np.sqrt(var))

    diff = None
    gaps = [(x[2], x[1]) for x in rows if np.isfinite(x[2])]
    if gaps:
        med = float(np.median([g for g, _ in gaps]))
        near = [v for g, v in gaps if g >= med]
        far = [v for g, v in gaps if g < med]
        if near and far:
            diff = float(np.mean(near) - np.mean(far))
    sup_passed = (diff is not None and diff > 0)

    main = {"name": main_name, "value": mean,
            "statistic": ({"name": "t of the mean, cases of one day pooled", "value": tstat}
                          if tstat is not None else None),
            "threshold": threshold}
    support = {"name": "nearer-half minus farther-half mean unusual move (split at median gap)",
               "value": diff, "passed": bool(sup_passed) if diff is not None else None}

    if n < MIN_CASES:
        status = "not observable"
        decided = f"Only {n} independent cases, fewer than the plan's minimum of 30."
    elif tstat is not None and mean > 0 and tstat >= 2:
        if sup_passed:
            status = "confirmed"
            decided = "The mean short-side unusual move is above 0 with t >= 2 and the nearer-minus-farther difference is positive."
        else:
            status = "inconclusive"
            decided = "The main measure confirms (mean > 0, t >= 2) but the nearer-minus-farther difference is 0 or below (or not computable)."
    elif tstat is not None and mean < 0 and tstat <= -2:
        status = "rejected"
        decided = "The mean short-side unusual move is below 0 with t <= -2: near-high closes go on rising against the short."
    else:
        status = "inconclusive"
        decided = "The t of the mean short-side unusual move lies between -2 and 2 (or cannot be computed)."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
