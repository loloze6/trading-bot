import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.high_close_wide_day.last_history_value"
    H = 1
    MIN_BARS = 100
    MIN_DAYS = 50

    # ---------- 1. Situation check (fidelity): short where the close sits above the day's low ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            hi = df["high"].astype(float)
            lo = df["low"].astype(float)
            cl = df["close"].astype(float)
            rng = hi - lo
            base = rng.shift(1).rolling(30, min_periods=30).mean()  # prior 30 days, current excluded
            recomputed = (cl - lo) / base.replace(0, np.nan)
            if RAW in df.columns:
                raw = df[RAW].astype(float).where(df[RAW].notna(), recomputed)
            else:
                raw = recomputed
            fc = df["forecast"].astype(float)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            # situation: close above the day's low (graded product > 0), expected side short
            agree = active & (raw > 0) & (fc < 0)
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "slope of next-day excess return on abs(forecast), pooled"
    threshold = "confirm if slope t <= -2 (and supporting mean > 0); reject if slope t >= +2; else inconclusive"
    reading = ("Situation for the check is a positive raw value (close above the day's low, graded by the prior "
               "30-day mean range; recomputed from prices where not recorded) with a negative forecast; the coin's "
               "mean daily return is over all bars of all its windows; bars without a next close in their window are "
               "left out and the minimum counts are taken on the bars used; the day-clustered t uses a cluster-robust "
               "(sandwich) standard error with the G/(G-1) correction; returns never cross windows but the regression "
               "pools all windows; days are UTC calendar dates of the bar's timestamp.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the active bars are shorts on bars where the close sits above the "
                           "day's low (the plan's graded situation): the config's forecast does not do what the "
                           "Fidelity says."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    xs, ys, days = [], [], []
    for coin, wins in bars.items():
        # coin's mean daily return over all its windows
        all_r = []
        per_win = {}
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            cl = df["close"].astype(float)
            r = cl.shift(-H) / cl - 1.0
            per_win[w] = (df, r)
            all_r.append(r.dropna().values)
        all_r = np.concatenate(all_r) if all_r else np.array([])
        if all_r.size == 0:
            continue
        mu = float(np.mean(all_r))
        for w, (df, r) in per_win.items():
            fc = df["forecast"].astype(float)
            sel = ((df["regime_trend"] == "falling") & (df["regime_agitation"] == "agitated")
                   & fc.notna() & (fc != 0) & r.notna())
            if not sel.any():
                continue
            ts = pd.to_datetime(df.loc[sel, "timestamp"], utc=True)
            xs.extend(np.abs(fc[sel].values).tolist())
            ys.extend((r[sel].values - mu).tolist())
            days.extend(ts.dt.strftime("%Y-%m-%d").tolist())

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n = int(x.size)
    n_days = int(len(set(days)))
    counts = {"bars in the regime with a nonzero forecast": n, "distinct days": n_days}

    slope = None
    t = None
    sup = None
    if n >= 3:
        xm = x.mean()
        dx = x - xm
        sxx = float(np.sum(dx * dx))
        if sxx > 0:
            slope = float(np.sum(dx * (y - y.mean())) / sxx)
            a = y.mean() - slope * xm
            e = y - a - slope * x
            s = pd.Series(dx * e).groupby(pd.Series(days)).sum().values
            G = len(s)
            if G > 1:
                var_b = (G / (G - 1)) * float(np.sum(s ** 2)) / (sxx ** 2)
                if var_b > 0:
                    t = float(slope / np.sqrt(var_b))
    if n > 0:
        sup = float(np.mean(-y))  # short direction
    sup_pass = None if sup is None else bool(sup > 0)

    main = {"name": main_name, "value": slope,
            "statistic": None if t is None else {"name": "slope t, same-day cases summed (clustered by day)", "value": t},
            "threshold": threshold}
    support = {"name": "mean next-day excess return, short direction", "value": sup, "passed": sup_pass}
    sc = {"agreement": agreement, "passed": True}

    if n < MIN_BARS or n_days < MIN_DAYS:
        return {"status": "not observable", "situation_check": sc, "main_measure": main,
                "supporting_check": support, "counts": counts,
                "decided_by": (f"The plan's minimum of {MIN_BARS} bars in the regime with a nonzero forecast over at "
                               f"least {MIN_DAYS} distinct days is not reached ({n} bars, {n_days} days)."),
                "reading": reading}

    if t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t <= -2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is <= -2 and the supporting short-direction mean is above 0 (confirm rule)."
    elif t >= 2:
        status = "rejected"
        decided = "The slope's t is >= +2: larger shorts are followed by rises beyond the drift (reject rule)."
    elif t <= -2:
        status = "inconclusive"
        decided = "The slope's t is <= -2 but the supporting mean is at or below 0 (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and +2 (inconclusive rule)."

    return {"status": status, "situation_check": sc, "main_measure": main,
            "supporting_check": support, "counts": counts,
            "decided_by": decided, "reading": reading}
