import numpy as np
import pandas as pd


def measure(bars):
    H = 2
    FC_COL = "forecast"

    # ---------- 1. Situation check ----------
    # Fidelity: situation = a bar stamped on the 1st of a calendar month; outcome = rise -> long.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            ts = pd.to_datetime(df["timestamp"], utc=True)
            fc = pd.to_numeric(df[FC_COL], errors="coerce").fillna(0.0).values
            is_first = (ts.dt.day == 1).values
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & is_first & (fc > 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "OLS slope of the excess 2-bar forward return on the forecast, first-of-month bars"
    threshold = "confirm: slope t >= +2 and top-minus-bottom third > 0; reject: slope t <= -2"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"first-of-month cases": None, "distinct dates": None},
            "decided_by": ("No active forecast bars in the record." if n_active == 0 else
                           "Fewer than 90% of the bars with a non-zero forecast are long bars stamped on the 1st "
                           "of a month, as the plan's situation and side require."),
            "reading": "none",
        }

    # ---------- 2. Criterion ----------
    xs, ys, dates = [], [], []
    for coin, wins in bars.items():
        # coin's mean 2-bar return over all windows (non-overlapping grid 0, 2, 4, ... per window)
        grid_rets = []
        cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            n = len(close)
            if n > H:
                fwd = np.full(n, np.nan)
                fwd[: n - H] = close[H:] / close[: n - H] - 1.0
            else:
                fwd = np.full(n, np.nan)
            for i in range(0, n, H):
                if np.isfinite(fwd[i]):
                    grid_rets.append(fwd[i])
            ts = pd.to_datetime(df["timestamp"], utc=True)
            fc = pd.to_numeric(df[FC_COL], errors="coerce").values.astype(float)
            first = (ts.dt.day == 1).values
            for i in np.where(first)[0]:
                if np.isfinite(fwd[i]) and np.isfinite(fc[i]):
                    cases.append((fc[i], fwd[i], ts.iloc[i].normalize()))
        if len(grid_rets) == 0:
            continue
        mu = float(np.mean(grid_rets))
        for f, r, d in cases:
            xs.append(f)
            ys.append(r - mu)
            dates.append(d)

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n_cases = int(len(x))
    n_dates = int(len(set(dates)))
    counts = {"first-of-month cases": n_cases, "distinct dates": n_dates}
    reading = ("All first-of-month bars with a full 2-bar forward return inside their window are cases "
               "(including bars whose forecast is 0; they are a month apart so none overlap); the coin's mean "
               "2-bar return comes from the non-overlapping grid of all its windows; the slope's t is "
               "date-clustered (each case's score x-deviation times residual summed per date, with a G/(G-1) "
               "correction); thirds are the lowest and highest floor(n/3) cases ranked by forecast.")

    if n_cases < 300 or n_dates < 60:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "The plan's minimum of 300 first-of-month cases over at least 60 distinct dates is not reached.",
            "reading": reading,
        }

    xbar = x.mean()
    dx = x - xbar
    sxx = float(np.sum(dx * dx))
    slope, t = None, None
    if sxx > 0:
        slope = float(np.sum(dx * (y - y.mean())) / sxx)
        a = y.mean() - slope * xbar
        e = y - a - slope * x
        score = pd.Series(dx * e).groupby(pd.Index(dates)).sum().values
        G = len(score)
        var = float(np.sum(score ** 2)) / (sxx ** 2)
        if G > 1:
            var *= G / (G - 1)
        se = np.sqrt(var)
        t = float(slope / se) if se > 0 else None

    order = np.lexsort((y, x))  # sorted by forecast, ties by return: deterministic
    k = n_cases // 3
    diff = None
    if k > 0:
        diff = float(y[order[-k:]].mean() - y[order[:k]].mean())
    sup_pass = None if diff is None else bool(diff > 0)

    if t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in the forecast), so neither rule is met."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is at least +2 and the top-minus-bottom-third difference is above 0."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is at most -2."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope's t is at least +2 but the top-minus-bottom-third difference is at or below 0."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and +2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": None if t is None else {"name": "slope t, cases summed per date", "value": t},
                         "threshold": threshold},
        "supporting_check": {"name": "mean excess 2-bar return, top third minus bottom third of forecasts",
                             "value": diff, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
