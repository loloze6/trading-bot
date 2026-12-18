import numpy as np
import pandas as pd


def measure(bars):
    H = 20
    BAND = 2.0
    MIN_CASES = 30

    def _days(ts):
        s = pd.Series(ts)
        if pd.api.types.is_numeric_dtype(s):
            unit = "ms" if s.abs().max() > 1e11 else "s"
            d = pd.to_datetime(s, unit=unit, utc=True)
        else:
            d = pd.to_datetime(s, utc=True)
        return d.dt.strftime("%Y-%m-%d").values

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    n_unknown = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            r = close.pct_change()
            vol = r.rolling(20, min_periods=20).std()
            z = r / vol.replace(0, np.nan)
            fall_2ago = z.shift(2)
            active = fc != 0
            for i in np.where(active.values)[0]:
                v = fall_2ago.iloc[i]
                if not np.isfinite(v):
                    n_unknown += 1
                    continue
                n_active += 1
                if v <= -2.0 + 1e-9 and fc.iloc[i] < 0:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    reading = (
        "Situation computed per window as the simple close-to-close return two bars back over the std (ddof 1) of the "
        "20 one-day returns ending that day, at or below -2, active bars whose value cannot be computed from the "
        "window's bars being left out of the check; a case is a short bet (forecast falling below 0 by at least 2 "
        "points from its least-short level since the last bet, reset at flat or side change), kept once per 20-bar "
        "grid cell of its window (the first one) and only when its 20-bar return lies inside the window; the drift is "
        "the coin's mean non-overlapping 20-bar return over all its windows; t is the day-clustered t (deviations "
        "summed per day, G/(G-1) correction); the smaller-short half is the cases with |forecast| at or below the median; "
        "the plan's 'fewer than 30 cases' is treated as the minimum count (not observable)."
    )

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active), "active bars not computable": int(n_unknown)},
            "decided_by": (
                "Fewer than 90% of the bars with a non-zero forecast are short bars two days after a one-day fall "
                "of at least 2 usual daily moves (or no active bar could be checked)."
            ),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    cases = []  # (coin, day, fc, ret)
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            days = _days(df["timestamp"])
            n = len(df)
            # drift grid
            for p in range(0, n - H, H):
                c0, c1 = close[p], close[p + H]
                if np.isfinite(c0) and np.isfinite(c1) and c0 > 0:
                    grid_rets.append(c1 / c0 - 1.0)
            # bets
            ref = 0.0
            used_cells = set()
            for i in range(n):
                f = fc[i]
                if f >= 0:
                    ref = 0.0
                    continue
                mag = -f
                if mag - ref >= BAND - 1e-12:
                    ref = mag
                    cell = i // H
                    if cell in used_cells:
                        continue
                    if i + H < n and np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0:
                        used_cells.add(cell)
                        coin_cases.append((coin, days[i], f, close[i + H] / close[i] - 1.0))
                else:
                    ref = min(ref, mag)
        if coin_cases and grid_rets:
            drift = float(np.mean(grid_rets))
            for (c, d, f, ret) in coin_cases:
                cases.append((c, d, f, -(ret - drift)))

    n_cases = len(cases)
    n_days = len(set(c[1] for c in cases))
    counts = {"cases": int(n_cases), "days": int(n_days)}

    main_name = "mean signed excess 20-bar return after short bets"
    threshold = "confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2; at least 30 cases"

    if n_cases < MIN_CASES:
        mean_v = float(np.mean([c[3] for c in cases])) if n_cases else None
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": mean_v, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "Fewer than 30 cases: the plan's minimum count is not reached.",
            "reading": reading,
        }

    vals = np.array([c[3] for c in cases], dtype=float)
    fcs = np.array([abs(c[2]) for c in cases], dtype=float)
    dayarr = np.array([c[1] for c in cases])
    mean_v = float(vals.mean())
    dev = pd.Series(vals - mean_v).groupby(dayarr).sum().values
    G = len(dev)
    if G > 1:
        var = (G / (G - 1.0)) * np.sum(dev ** 2) / (len(vals) ** 2)
        se = np.sqrt(var)
        t = float(mean_v / se) if se > 0 else None
    else:
        t = None

    med = np.median(fcs)
    big = vals[fcs > med]
    small = vals[fcs <= med]
    if len(big) > 0 and len(small) > 0:
        diff = float(big.mean() - small.mean())
        sup_pass = bool(diff >= 0)
    else:
        diff = None
        sup_pass = None

    if t is None:
        status = "inconclusive"
        decided = "The day-pooled t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_v > 0 and t >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "Mean signed excess return above 0 with t >= 2 and the larger-short half at least as good as the smaller half."
        else:
            status = "inconclusive"
            decided = "A confirming t with a failed supporting check is inconclusive."
    elif mean_v < 0 and t <= -2:
        status = "rejected"
        decided = "Mean signed excess return below 0 with t <= -2: the coin rose more than its drift after the cases."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (or its sign disagrees with the mean's), meeting neither rule."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_v,
            "statistic": {"name": "t of the mean, cases of one day pooled", "value": t},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "larger-short half minus smaller-short half mean signed excess return",
            "value": diff,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
