import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.fall_vs_year_swing.last_history_value"
    H = 1
    MIN_BARS = 100
    MIN_DAYS = 60

    # ---------- 1. Situation check ----------
    # Situation (Fidelity): a one-day fall measured in 365-day swings. The graded "large" makes any fall count.
    # Expected side: long, because the outcome is a rise.
    # Raw value < 0 means a fall. If the raw value is missing, fall back to the sign of close[t]/close[t-1]-1 inside the window.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)
            close = pd.to_numeric(d["close"], errors="coerce")
            day_ret = close / close.shift(1) - 1.0
            fall = np.where(raw.notna(), raw < 0, np.where(day_ret.notna(), day_ret < 0, False))
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & (fc > 0) & pd.Series(fall, index=d.index)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "slope of next-day excess return on forecast, over bars with forecast > 0"
    threshold = "confirm if slope t >= 2 with mean excess > 0; reject if slope t <= -2; otherwise inconclusive"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"bars with forecast > 0": None, "distinct days": None},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are long bars on a one-day fall "
                           "(raw fall_vs_year_swing < 0), so the config's forecast does not follow the plan's "
                           "situation and side." if n_active > 0 else
                           "No bar has a non-zero forecast, so the config never takes the plan's position."),
            "reading": "The situation is any one-day fall (raw value < 0), because 'large' is graded; the expected side is long.",
        }

    # ---------- 2. Criterion ----------
    xs, ys, days = [], [], []
    for coin, wins in bars.items():
        # The coin's mean daily return over all its windows, never across two windows.
        all_r = []
        per_win = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fwd = close.shift(-H) / close - 1.0
            all_r.append(fwd.dropna().values)
            per_win.append((d, fwd))
        if not all_r:
            continue
        cat = np.concatenate(all_r) if len(all_r) else np.array([])
        if cat.size == 0:
            continue
        coin_mean = float(np.mean(cat))
        for d, fwd in per_win:
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            mask = (fc > 0) & fwd.notna() & ts.notna()
            if not mask.any():
                continue
            xs.append(fc[mask].values.astype(float))
            ys.append((fwd[mask].values - coin_mean).astype(float))
            days.append(ts[mask].dt.strftime("%Y-%m-%d").values)

    if xs:
        x = np.concatenate(xs)
        y = np.concatenate(ys)
        dd = np.concatenate(days)
    else:
        x = np.array([])
        y = np.array([])
        dd = np.array([])

    n = int(x.size)
    n_days = int(len(np.unique(dd))) if n > 0 else 0
    counts = {"bars with forecast > 0": n, "distinct days": n_days}

    slope = None
    t_slope = None
    mean_ex = float(np.mean(y)) if n > 0 else None
    if n >= 3:
        xm = x.mean()
        xd = x - xm
        sxx = float(np.sum(xd * xd))
        if sxx > 0:
            slope = float(np.sum(xd * (y - y.mean())) / sxx)
            intercept = y.mean() - slope * xm
            e = y - intercept - slope * x
            # Cluster-robust standard error: the cases of one day are pooled.
            scores = pd.Series(xd * e).groupby(dd).sum().values
            G = len(scores)
            var = float(np.sum(scores ** 2)) / (sxx ** 2)
            if G > 1:
                var *= G / (G - 1.0)
            se = np.sqrt(var)
            t_slope = float(slope / se) if se > 0 else None

    support_pass = (mean_ex > 0) if mean_ex is not None else None

    reading = ("The situation is any one-day fall (raw value < 0), because 'large' is graded, and the side is long. "
               "The sample is every bar with forecast > 0 that has a next close in the same window (horizon 1, so every bar is on the grid). "
               "The coin's mean is the mean of all its in-window next-day returns. "
               "The slope comes from OLS with an intercept, and its t uses a standard error clustered by UTC calendar day, "
               "with the G/(G-1) correction.")

    if n < MIN_BARS or n_days < MIN_DAYS:
        status = "not observable"
        decided_by = (f"The plan's minimum counts are not reached: {n} bars with forecast > 0 (100 needed) "
                      f"and {n_days} distinct days (60 needed).")
    elif t_slope is None:
        status = "inconclusive"
        decided_by = "The slope's t could not be computed (the forecast does not vary, or the error is zero), so neither the confirm nor the reject rule is met."
    elif t_slope >= 2 and mean_ex > 0:
        status = "confirmed"
        decided_by = "The slope's t is 2 or more and the mean excess return is above 0."
    elif t_slope <= -2:
        status = "rejected"
        decided_by = "The slope's t is -2 or less."
    elif t_slope >= 2:
        status = "inconclusive"
        decided_by = "The slope is positive with t >= 2, but the mean excess return is at or below 0, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided_by = "The slope's t is between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "slope t, cases of one day pooled (clustered by day)", "value": t_slope}
                          if t_slope is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean next-day excess return over bars with forecast > 0 is above 0",
            "value": mean_ex,
            "passed": (bool(support_pass) if support_pass is not None else None),
        },
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
