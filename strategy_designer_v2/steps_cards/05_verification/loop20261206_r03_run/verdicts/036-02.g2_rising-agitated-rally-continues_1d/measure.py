import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    BAND = 2.0
    LHV = "debug_info.components.scaled_rise.last_history_value"

    def to_days(ts):
        s = pd.Series(ts)
        if pd.api.types.is_numeric_dtype(s):
            v = float(np.nanmax(np.abs(s.values))) if len(s) else 0.0
            unit = "ns" if v > 1e17 else "us" if v > 1e14 else "ms" if v > 1e11 else "s"
            dt = pd.to_datetime(s, unit=unit, utc=True)
        else:
            dt = pd.to_datetime(s, utc=True)
        return dt.dt.strftime("%Y-%m-%d").values

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            high = pd.to_numeric(df["high"], errors="coerce")
            low = pd.to_numeric(df["low"], errors="coerce")
            # fallback recomputation where the raw value is not recorded
            ret1 = close / close.shift(1) - 1.0
            mrr = ((high - low) / close).rolling(30, min_periods=30).mean()
            rise_re = ret1 / mrr
            if LHV in df.columns:
                rise = pd.to_numeric(df[LHV], errors="coerce")
                rise = rise.where(rise.notna(), rise_re)
            else:
                rise = rise_re
            active = fc.notna() & (fc != 0)
            usable = active & rise.notna()
            n_active += int(usable.sum())
            n_agree += int((usable & (rise >= 1.0) & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "mean unusual 3-bar move after a forecast rise of >= 2 points (long side)"
    thr = "confirm: mean > 0 with day-clustered t >= 2 and check passing; reject: mean < 0 with t <= -2; at least 30 cases on 30 distinct days"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"cases": 0, "distinct days": 0},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are long bars where the 1-day return scaled by the 30-day mean relative range is at least 1.0, as the plan's Fidelity situation requires.",
            "reading": "none",
        }

    # ---------- 2. criterion ----------
    cases = []  # (unusual, forecast, day)
    for coin, wins in bars.items():
        # normal drift: mean of non-overlapping 3-bar returns over all windows of the coin
        grid_rets = []
        prepared = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            n = len(close)
            for p in range(0, n - H, H):
                r = close[p + H] / close[p] - 1.0
                if np.isfinite(r):
                    grid_rets.append(r)
            prepared.append(df)
        if not grid_rets:
            continue
        drift = float(np.mean(grid_rets))

        for df in prepared:
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            days = to_days(df["timestamp"])
            n = len(df)
            # bets: rise of forecast on its side of >= BAND from its lowest level on that side since last bet
            side = 0
            ref = 0.0
            seen_cells = set()
            for t in range(n):
                f = fc[t]
                s = 1 if f > 0 else (-1 if f < 0 else 0)
                if s == 0:
                    side, ref = 0, 0.0
                    continue
                if s != side:
                    side, ref = s, 0.0
                mag = abs(f)
                if mag - ref >= BAND:
                    ref = mag
                    cell = t // H
                    if cell in seen_cells:
                        continue
                    seen_cells.add(cell)
                    if t + H >= n:
                        continue
                    r = close[t + H] / close[t] - 1.0
                    if not np.isfinite(r):
                        continue
                    cases.append((s * (r - drift), float(f), days[t]))
                else:
                    ref = min(ref, mag)

    n_cases = len(cases)
    n_days = len(set(c[2] for c in cases))
    counts = {"cases": n_cases, "distinct days": n_days}

    mean_u = None
    tval = None
    sup = None
    if n_cases > 0:
        u = np.array([c[0] for c in cases])
        f = np.array([c[1] for c in cases])
        d = np.array([c[2] for c in cases])
        mean_u = float(u.mean())
        dev = pd.Series(u - mean_u).groupby(d).sum().values
        D = len(dev)
        if D > 1:
            var = (D / (D - 1.0)) * float(np.sum(dev ** 2)) / (n_cases ** 2)
            se = np.sqrt(var)
            tval = float(mean_u / se) if se > 0 else None
        med = float(np.median(f))
        above = u[f > med]
        below = u[f < med]
        if len(above) > 0 and len(below) > 0:
            diff = float(above.mean() - below.mean())
            sup = {"name": "mean unusual move, cases above minus below median forecast", "value": diff, "passed": bool(diff > 0)}
        else:
            sup = {"name": "mean unusual move, cases above minus below median forecast", "value": None, "passed": False}

    reading = ("A case is the first bet (forecast rise of >= 2 points from its lowest level since the last bet, from 0 after a flat) "
               "in each 3-bar grid cell counted from each window's first row, with its 3-bar return from that bar's close inside the window; "
               "the t clusters the deviations by UTC day with a D/(D-1) correction; the median split puts cases strictly above versus strictly below the median forecast, ties left out.")

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided = f"The plan's minimum of 30 cases on 30 distinct days is not reached ({n_cases} cases on {n_days} days)."
    elif tval is None:
        status = "inconclusive"
        decided = "The t of the mean unusual move could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_u > 0 and tval >= 2:
        if sup is not None and sup["passed"]:
            status = "confirmed"
            decided = "Mean unusual move above 0 with t >= 2 and the above-median cases move more than the below-median ones: the confirm rule."
        else:
            status = "inconclusive"
            decided = "A confirming t with the supporting median-split check failing is inconclusive by the plan."
    elif mean_u < 0 and tval <= -2:
        status = "rejected"
        decided = "Mean unusual move below 0 with t <= -2: the reject rule."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (or does not match the mean's sign): inconclusive by the plan."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_u,
            "statistic": ({"name": "t of the mean, same-day cases summed", "value": tval} if tval is not None else None),
            "threshold": thr,
        },
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
