import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 48
    BAND = 2.0
    FALL_COL = "debug_info.components.fall.last_history_value"

    def _ts(df):
        return pd.to_datetime(df["timestamp"], utc=True, errors="coerce")

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    n_active_uncomputable = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            vol = pd.to_numeric(df["volume"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)

            # 24-bar return: the recorded raw value of the identical strategy component where present,
            # otherwise recomputed from the closes inside the window
            fall_calc = close / close.shift(24) - 1.0
            if FALL_COL in df.columns:
                fall_rec = pd.to_numeric(df[FALL_COL], errors="coerce")
                fall = fall_rec.where(fall_rec.notna(), fall_calc)
            else:
                fall = fall_calc

            # share of the last 24 bars' volume carried by their 3 largest hours
            top3 = vol.rolling(24, min_periods=24).apply(
                lambda a: np.sort(a)[-3:].sum(), raw=True)
            tot = vol.rolling(24, min_periods=24).sum()
            share = top3 / tot.replace(0.0, np.nan)

            active = fc != 0
            computable = fall.notna() & share.notna()
            situation = (fall < 0) & (share <= 0.25)
            on_side = fc < 0  # the idea expects a fall: short

            n_active_uncomputable += int((active & ~computable).sum())
            a = active & computable
            n_active += int(a.sum())
            n_agree += int((a & situation & on_side).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    reading = ("Situation recomputed per window from closes and volumes (24-bar return < 0, top-3 hourly volumes "
               "of the last 24 bars <= 25 % of their total, side short), active bars where it cannot be computed "
               f"({n_active_uncomputable}) left out of the agreement; a case is the first short bet "
               "(a fall of the forecast of at least 2 points from its lowest short level since the last bet, "
               "from 0 after flat or a side change) in each 48-bar cell counted from each window's first row; "
               "drift is the coin's mean 48-bar return on that grid over all its windows; the day t sums deviations "
               "per UTC day of the signal bar; the size check splits cases sorted by |forecast| into the top and "
               "bottom n//2 (the middle case dropped when n is odd) and passes when the difference is above 0.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are short bars on which the 24-bar "
                           "return is below 0 and the top 3 hourly volumes carry at most 25 % of the day's volume."),
            "reading": reading,
        }

    # ---------- 2. Drift per coin ----------
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    rets.append(c[p + H] / c[p] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------- 3. Cases ----------
    cases = []  # (unusual move, |forecast|, day)
    for coin, wins in bars.items():
        if not np.isfinite(drift.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy()
            ts = _ts(df)
            side = 0
            ref = 0.0
            taken = set()
            for i in range(len(f)):
                s = int(np.sign(f[i]))
                if s != side:
                    side = s
                    ref = 0.0
                if s == 0:
                    ref = 0.0
                    continue
                m = abs(f[i])
                if m - ref >= BAND - 1e-12:
                    ref = m
                    if s < 0:
                        cell = i // H
                        if cell not in taken:
                            taken.add(cell)
                            if i + H < len(c) and np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                                r = c[i + H] / c[i] - 1.0
                                u = -(r - drift[coin])
                                day = ts.iloc[i]
                                day = str(day.date()) if pd.notna(day) else None
                                if day is not None:
                                    cases.append((u, m, day))
                else:
                    ref = min(ref, m)

    n_cases = len(cases)
    days = sorted(set(d for _, _, d in cases))
    n_days = len(days)
    counts = {"cases": n_cases, "distinct days": n_days}

    main_name = "mean unusual 48-bar move of short cases (short-signed, after drift)"
    thr = "confirm: mean > 0 with day-grouped t >= 2 and size check > 0; reject: mean < 0 with t <= -2"

    if n_cases == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": {"name": "larger-|forecast| half minus smaller half", "value": None, "passed": None},
            "counts": counts,
            "decided_by": "The minimum of 100 cases on at least 30 distinct days is not reached (no case).",
            "reading": reading,
        }

    u = np.array([x[0] for x in cases], dtype=float)
    mag = np.array([x[1] for x in cases], dtype=float)
    dd = np.array([x[2] for x in cases])
    mean_u = float(np.mean(u))
    dev = pd.Series(u - mean_u).groupby(dd).sum().to_numpy()
    se = np.sqrt(np.sum(dev ** 2)) / n_cases
    t_main = float(mean_u / se) if se > 0 else None

    # supporting check
    order = np.argsort(-mag, kind="mergesort")
    half = n_cases // 2
    diff = None
    welch = None
    if half >= 1:
        hi = u[order[:half]]
        lo = u[order[n_cases - half:]]
        diff = float(np.mean(hi) - np.mean(lo))
        if half >= 2:
            tt = stats.ttest_ind(hi, lo, equal_var=False)
            welch = float(tt.statistic) if np.isfinite(tt.statistic) else None
    sup_passed = None if diff is None else bool(diff > 0)
    supporting = {"name": "larger-|forecast| half minus smaller half (Welch t %s)" %
                          ("n/a" if welch is None else f"{welch:.3f}"),
                  "value": diff, "passed": sup_passed}

    main = {"name": main_name, "value": mean_u,
            "statistic": {"name": "t grouped by day", "value": t_main} if t_main is not None else None,
            "threshold": thr}

    if n_cases < 100 or n_days < 30:
        status = "not observable"
        decided = f"The minimum of 100 cases on at least 30 distinct days is not reached ({n_cases} cases on {n_days} days)."
    elif t_main is None:
        status = "inconclusive"
        decided = "The day-grouped t cannot be computed, so neither the confirm nor the reject rule is met."
    elif mean_u > 0 and t_main >= 2:
        if sup_passed:
            status = "confirmed"
            decided = "The mean unusual move is positive with t >= 2 and the larger-|forecast| half beats the smaller half."
        else:
            status = "inconclusive"
            decided = "The main measure confirms (positive, t >= 2) but the larger-|forecast| half minus the smaller half is at or below 0."
    elif mean_u < 0 and t_main <= -2:
        status = "rejected"
        decided = "The mean unusual move is negative with t <= -2: the price rises more than its drift after these falls."
    else:
        status = "inconclusive"
        decided = "The day-grouped t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
