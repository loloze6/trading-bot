import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    BAND = 2.0
    RAW = "debug_info.components.jump.last_history_value"

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            reg = d["regime"].astype(str).values
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce").values
            else:
                raw = np.full(len(d), np.nan)
            ret1 = d["close"].astype(float).pct_change().values
            # up day: the component's raw value (day's return / 30-day std) > 0, or the day's return if not recorded
            up = np.where(np.isfinite(raw), raw > 0, np.where(np.isfinite(ret1), ret1 > 0, False))
            active = fc != 0
            situ = (reg == "mean_reversion") & up & (fc < 0)
            n_active += int(active.sum())
            n_agree += int((active & situ).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "mean short-direction 3-day excess return (return minus normal 3-day drift, signed short)"
    thr = "confirm: mean > 0 with t >= 2 (and slope > 0); reject: mean < 0 with t <= -2"
    sup_name = "OLS slope of short-direction excess return on abs forecast"

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": {"name": sup_name, "value": None, "passed": None},
            "counts": {"distinct case days": 0, "cases": 0},
            "decided_by": "No bar has a non-zero forecast, so fewer than 30 distinct case days exist.",
            "reading": "Situation taken as regime == mean_reversion (30-day fall and agitated profile, as the detector decided) on an up day (jump raw value > 0) with a short forecast.",
        }

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "agreeing bars": int(n_agree)},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are short bets on up days in the mean_reversion regime (falling month, agitated profile), as the Fidelity requires.",
            "reading": "Situation taken as regime == mean_reversion (30-day fall and agitated profile, as the detector decided) on an up day (jump raw value > 0) with a short forecast.",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        # coin's normal 3-day drift: mean of non-overlapping 3-bar returns over all its windows
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = d["close"].astype(float).values
            n = len(d)
            for p in range(0, n - H, H):
                if close[p] > 0 and np.isfinite(close[p]) and np.isfinite(close[p + H]):
                    grid_rets.append(close[p + H] / close[p] - 1.0)
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            # short bets: rise of |forecast| on the short side of at least the band from its lowest level since the last bet
            ref = 0.0
            seen_cells = set()
            for t in range(n):
                f = fc[t]
                if f >= 0:
                    ref = 0.0
                    continue
                m = -f
                if m - ref >= BAND:
                    ref = m
                    cell = t // H
                    if cell in seen_cells:
                        continue
                    seen_cells.add(cell)
                    if t + H < n and close[t] > 0 and np.isfinite(close[t + H]):
                        r = close[t + H] / close[t] - 1.0
                        coin_cases.append((ts.iloc[t].floor("D"), r, m))
                else:
                    ref = min(ref, m)
        if len(coin_cases) == 0:
            continue
        drift = float(np.mean(grid_rets)) if grid_rets else 0.0
        for day, r, m in coin_cases:
            rows.append({"day": day, "x": -(r - drift), "size": m})

    cases = pd.DataFrame(rows, columns=["day", "x", "size"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    mean = float(cases["x"].mean()) if n_cases else None
    tval = None
    if n_cases >= 2 and n_days >= 2:
        dev = cases["x"] - mean
        per_day = dev.groupby(cases["day"]).sum()
        G = len(per_day)
        var = float((per_day ** 2).sum()) * G / (G - 1) / (n_cases ** 2)
        se = np.sqrt(var)
        tval = float(mean / se) if se > 0 else None

    slope = None
    if n_cases >= 2 and cases["size"].var() > 0:
        xs = cases["size"].values.astype(float)
        ys = cases["x"].values.astype(float)
        slope = float(np.polyfit(xs, ys, 1)[0])
    slope_pass = None if slope is None else bool(slope > 0)

    if n_days < 30:
        status = "not observable"
        decided = f"Only {n_days} distinct case days, below the plan's minimum of 30."
    elif tval is None:
        status = "inconclusive"
        decided = "The t of the mean could not be computed, so neither the confirm nor the reject rule is met."
    elif mean > 0 and tval >= 2:
        if slope_pass:
            status = "confirmed"
            decided = "Mean short-direction excess return above 0 with t >= 2 and slope above 0 (confirm rule)."
        else:
            status = "inconclusive"
            decided = "Confirming mean (t >= 2) but slope at or below 0, which the plan calls inconclusive."
    elif mean < 0 and tval <= -2:
        status = "rejected"
        decided = "Mean short-direction excess return below 0 with t <= -2: the rises carry on (reject rule)."
    else:
        status = "inconclusive"
        decided = "t between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean,
            "statistic": None if tval is None else {"name": "t of the mean, cases of one day taken together", "value": tval},
            "threshold": thr,
        },
        "supporting_check": {"name": sup_name, "value": slope, "passed": slope_pass},
        "counts": {"distinct case days": n_days, "cases": n_cases},
        "decided_by": decided,
        "reading": "Situation taken as regime == mean_reversion (the detector's 30-day fall plus agitated profile) on an up day (jump raw > 0) with a short forecast; a case is the first short bet (|forecast| rise >= 2 points from its low since the last bet) in each 3-bar grid cell of a window, its return taken over 3 bars inside the window, the drift the mean of the coin's non-overlapping 3-bar grid returns over all its windows, and the slope the OLS slope on abs forecast.",
    }
