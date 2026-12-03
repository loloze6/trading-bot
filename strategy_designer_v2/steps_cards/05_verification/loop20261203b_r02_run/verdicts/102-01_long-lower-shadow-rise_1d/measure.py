import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    BAND = 2.0
    WICK_MIN = 0.5
    COL_RAW = "debug_info.components.lower_wick.last_history_value"

    def _recompute_wick(df):
        o = df["open"].astype(float)
        c = df["close"].astype(float)
        lo = df["low"].astype(float)
        hi = df["high"].astype(float)
        shadow = np.minimum(o, c) - lo
        mean_range = (hi - lo).rolling(20, min_periods=20).mean()
        with np.errstate(divide="ignore", invalid="ignore"):
            val = shadow / mean_range.replace(0, np.nan)
        return val

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            recomputed = _recompute_wick(df)
            if COL_RAW in df.columns:
                raw = pd.to_numeric(df[COL_RAW], errors="coerce")
                wick = raw.where(raw.notna(), recomputed)
            else:
                wick = recomputed
            active = fc != 0
            n_active += int(active.sum())
            situ = (wick >= WICK_MIN) & (fc > 0)
            n_agree += int((active & situ).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean excess 3-bar return of the cases (return minus coin's normal 3-bar drift)"
    threshold = "confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2"
    sup_name = "least-squares slope of excess 3-bar return on signal-bar forecast"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None,
                             "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on long side": int(n_agree)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars whose lower shadow "
                           "is at least 0.5 of the 20-bar mean range (or there are no active bars): the config "
                           "does not do what the plan's Fidelity states."),
            "reading": "none",
        }

    # ---------- 2. criterion ----------
    cases = []  # (day, excess, forecast)
    for coin, wins in bars.items():
        # coin's normal 3-bar drift over all windows, non-overlapping grid
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for p in range(0, len(c) - H, H):
                a, b = c[p], c[p + H]
                if np.isfinite(a) and np.isfinite(b) and a > 0:
                    grid_rets.append(b / a - 1.0)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            # bet detection on the long side
            ref = 0.0
            bets = []
            for i in range(len(fc)):
                f = fc[i]
                if f <= 0:
                    ref = 0.0
                    continue
                if f - ref >= BAND:
                    bets.append(i)
                    ref = f
                else:
                    ref = min(ref, f)
            used_cells = set()
            for i in bets:
                cell = i // H
                if cell in used_cells:
                    continue
                used_cells.add(cell)
                if i + H >= len(c):
                    continue
                a, b = c[i], c[i + H]
                if not (np.isfinite(a) and np.isfinite(b) and a > 0):
                    continue
                ex = (b / a - 1.0) - drift
                cases.append((ts.iloc[i].normalize(), ex, float(fc[i])))

    n_cases = len(cases)
    days = sorted(set(d for d, _, _ in cases))
    n_days = len(days)
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    mean = None
    tval = None
    slope = None
    if n_cases > 0:
        x = np.array([e for _, e, _ in cases])
        mean = float(x.mean())
        dev = pd.Series(x - mean, index=[d for d, _, _ in cases]).groupby(level=0).sum()
        D = len(dev)
        if D > 1:
            var = float((dev ** 2).sum()) / (n_cases ** 2) * D / (D - 1)
            if var > 0:
                tval = float(mean / np.sqrt(var))
        fv = np.array([f for _, _, f in cases])
        if n_cases >= 2 and np.var(fv) > 0:
            slope = float(np.polyfit(fv, x, 1)[0])

    slope_pass = None if slope is None else bool(slope > 0)

    reading = ("Cases are the long-side bets (forecast rising >= 2 points from its lowest level since the last bet, "
               "from 0 after a flat), the first per 3-bar grid cell counted from each window's first row, dropped "
               "when the window lacks 3 later bars; the drift is the coin's mean non-overlapping 3-bar return over "
               "all its windows; the day-clustered t uses a D/(D-1) correction; an unmet minimum count gives "
               "'not observable' as the workflow requires.")

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided = (f"The plan's minimum of 30 cases on 30 distinct days is not reached "
                   f"({n_cases} cases on {n_days} days).")
    elif tval is None or mean is None:
        status = "inconclusive"
        decided = "The t of the mean excess return cannot be computed, so neither confirm nor reject rule is met."
    elif mean > 0 and tval >= 2 and slope_pass:
        status = "confirmed"
        decided = "The mean excess 3-bar return is above 0 with t >= 2 and the supporting slope is positive."
    elif mean < 0 and tval <= -2:
        status = "rejected"
        decided = "The mean excess 3-bar return is below 0 with t <= -2."
    elif mean > 0 and tval >= 2:
        status = "inconclusive"
        decided = "The mean excess 3-bar return confirms (t >= 2) but the supporting slope is not positive."
    else:
        status = "inconclusive"
        decided = "The t of the mean excess 3-bar return lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": {"name": main_name, "value": mean,
                         "statistic": ({"name": "t of the mean, cases on the same day summed", "value": tval}
                                       if tval is not None else None),
                         "threshold": threshold},
        "supporting_check": {"name": sup_name, "value": slope, "passed": slope_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
