import numpy as np
import pandas as pd


def measure(bars):
    H = 20
    BAND = 2.0
    RAW = "debug_info.components.peak_clear.last_history_value"
    POST = "debug_info.components.peak_clear.post_pipeline_value"

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            raw = (pd.to_numeric(df[RAW], errors="coerce").values
                   if RAW in df.columns else np.full(len(df), np.nan))
            active = f != 0
            n_active += int(active.sum())
            situ = np.where(np.isnan(raw), False, raw > 0)  # clearance bar of a prior swing-high close
            n_agree += int((active & situ & (f > 0)).sum())  # expected side: long
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "mean 20-bar unusual move (return minus coin's normal 20-bar drift) per case"
    thr = "confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on long side": int(n_agree)},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are clearance bars "
                           "(peak_clear raw value > 0) with a positive (long) forecast."
                           if n_active > 0 else "No bar has a non-zero forecast."),
            "reading": "Situation bars are those where peak_clear's raw value is positive; the regime is not part of this check.",
        }

    # ---------- 2. Criterion ----------
    cases = []  # (coin, day, unusual, entry post_pipeline_value)
    for coin, wins in bars.items():
        # normal drift: mean of non-overlapping 20-bar returns over all windows of the coin
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    grid_rets.append(c[p + H] / c[p] - 1.0)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").values
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            post = (pd.to_numeric(df[POST], errors="coerce").values
                    if POST in df.columns else np.full(len(df), np.nan))
            in_reg = ((df["regime_trend"].astype(str) == "rising") &
                      (df["regime_agitation"].astype(str) == "calm")).values
            fe = np.where(in_reg, f, 0.0)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            days = ts.dt.strftime("%Y-%m-%d").values

            # bets: rise of the long forecast of >= band from its lowest level since last bet
            low = 0.0
            prev_pos = False
            bet = np.zeros(len(df), dtype=bool)
            for i in range(len(df)):
                v = fe[i]
                if v > 0:
                    if not prev_pos:
                        low = 0.0
                    if v - low >= BAND:
                        bet[i] = True
                        low = v
                    else:
                        low = min(low, v)
                    prev_pos = True
                else:
                    prev_pos = False
                    low = 0.0

            # once per 20-bar grid cell: first bet in the cell
            seen = set()
            for i in np.where(bet)[0]:
                cell = i // H
                if cell in seen:
                    continue
                seen.add(cell)
                if i + H >= len(c):
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                r = c[i + H] / c[i] - 1.0
                cases.append((coin, days[i], r - drift, post[i]))

    n_cases = len(cases)
    u = np.array([x[2] for x in cases], dtype=float)
    dset = [x[1] for x in cases]
    n_days = len(set(dset))
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    mean_u = float(np.mean(u)) if n_cases > 0 else None
    t = None
    if n_cases > 1:
        dev = pd.Series(u - mean_u).groupby(pd.Series(dset)).sum().values
        G = len(dev)
        if G > 1:
            var = (G / (G - 1)) * np.sum(dev ** 2) / (n_cases ** 2)
            if var > 0:
                t = float(mean_u / np.sqrt(var))

    slope = None
    xs = np.array([x[3] for x in cases], dtype=float)
    ok = np.isfinite(xs) & np.isfinite(u) if n_cases > 0 else np.array([], dtype=bool)
    if ok.sum() >= 2 and np.unique(xs[ok]).size >= 2:
        slope = float(np.polyfit(xs[ok], u[ok], 1)[0])
    slope_pass = None if slope is None else bool(slope > 0)

    reading = ("Cases are bets (a long forecast rise of at least 2 points from its low since the last bet) computed on the "
               "forecast set to 0 outside rising-calm bars (from regime_trend/regime_agitation), the first per 20-bar grid "
               "cell of each window, dropping cases whose 20-bar return would leave the window; drift is the mean of the "
               "coin's non-overlapping 20-bar grid returns over all its windows; t clusters deviations by UTC day; "
               "fewer than 30 cases or 30 days is reported as not observable.")

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided = f"Minimum not reached: {n_cases} cases on {n_days} distinct days (at least 30 of each needed)."
    elif t is None:
        status = "inconclusive"
        decided = "The t of the mean unusual move could not be computed, so neither confirm nor reject is met."
    elif mean_u > 0 and t >= 2 and slope_pass:
        status = "confirmed"
        decided = "Mean unusual move above 0 with t >= 2 and a positive slope on the entry forecast."
    elif mean_u < 0 and t <= -2:
        status = "rejected"
        decided = "Mean unusual move below 0 with t <= -2."
    elif mean_u > 0 and t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the slope on the entry forecast is at or below 0 (or not computable): inconclusive."
    else:
        status = "inconclusive"
        decided = "|t| < 2: neither the confirm nor the reject rule is met."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {"name": main_name, "value": mean_u,
                         "statistic": None if t is None else {"name": "t of the mean, cases of one day taken together", "value": t},
                         "threshold": thr},
        "supporting_check": {"name": "slope of unusual move on entry post_pipeline_value of peak_clear",
                             "value": slope, "passed": slope_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
