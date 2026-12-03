import numpy as np
import pandas as pd


def measure(bars):
    HORIZON = 5
    BAND = 2.0
    MIN_CASES = 30
    MIN_DAYS = 30
    W_COL = "debug_info.components.width.last_history_value"
    D_COL = "debug_info.components.drop.last_history_value"

    def prep(df):
        df = df.copy()
        df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
        df = df.sort_values("timestamp").reset_index(drop=True)
        for c in ["open", "high", "low", "close", "forecast"]:
            df[c] = pd.to_numeric(df[c], errors="coerce")
        return df

    data = {}
    for coin, wins in bars.items():
        data[coin] = {}
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            data[coin][w] = prep(df)

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in data.items():
        for w, df in wins.items():
            rng = df["high"] - df["low"]
            # fallback: today's range over the mean range of the last 20 bars (today included), minus 1
            wide_re = rng / rng.rolling(20, min_periods=20).mean() - 1.0
            red_re = (df["open"] - df["close"]) / df["open"] * 100.0
            wide = pd.to_numeric(df[W_COL], errors="coerce") if W_COL in df.columns else pd.Series(np.nan, index=df.index)
            red = pd.to_numeric(df[D_COL], errors="coerce") if D_COL in df.columns else pd.Series(np.nan, index=df.index)
            wide = wide.where(wide.notna(), wide_re)
            red = red.where(red.notna(), red_re)
            f = df["forecast"].fillna(0.0)
            active = f != 0
            situ = (wide > 0) & (red > 0)
            agree = active & situ & (f > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)

    main_name = "mean unusual 5-bar move of the cases (return minus normal drift), before costs"
    thr = "confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars where the day's range is "
                           "above its 20-day mean and the close is below the open (agreement %.3f)" % agreement
                           if n_active > 0 else "The forecast is never non-zero, so the config never takes the plan's situation."),
            "reading": "none",
        }

    # ---------- 2. Criterion ----------
    cases = []  # (unusual, forecast, day)
    for coin, wins in data.items():
        # normal drift: mean of non-overlapping 5-bar returns over all windows of the coin
        grid_rets = []
        for w, df in wins.items():
            c = df["close"].values
            for i in range(0, len(c) - HORIZON, HORIZON):
                if np.isfinite(c[i]) and np.isfinite(c[i + HORIZON]) and c[i] > 0:
                    grid_rets.append(c[i + HORIZON] / c[i] - 1.0)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w, df in wins.items():
            f = df["forecast"].fillna(0.0).values
            c = df["close"].values
            ts = df["timestamp"]
            n = len(df)
            ref = 0.0
            bets = []
            for i in range(n):
                fi = f[i]
                if fi <= 0:
                    ref = 0.0
                    continue
                if fi - ref >= BAND:
                    bets.append(i)
                    ref = fi
                else:
                    ref = min(ref, fi)
            seen = set()
            for i in bets:
                cell = i // HORIZON
                if cell in seen:
                    continue
                seen.add(cell)
                if i + HORIZON >= n:
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + HORIZON]) and c[i] > 0):
                    continue
                r = c[i + HORIZON] / c[i] - 1.0
                cases.append((r - drift, float(f[i]), ts.iloc[i].strftime("%Y-%m-%d")))

    n_cases = len(cases)
    days = sorted(set(x[2] for x in cases))
    n_days = len(days)

    mean_u = None
    t_val = None
    slope = None
    if n_cases > 0:
        u = np.array([x[0] for x in cases])
        fc = np.array([x[1] for x in cases])
        mean_u = float(u.mean())
        dev = pd.Series(u - mean_u).groupby([x[2] for x in cases]).sum().values
        G = len(dev)
        if G > 1:
            var_mean = (G / (G - 1.0)) * np.sum(dev ** 2) / (n_cases ** 2)
            if var_mean > 0:
                t_val = float(mean_u / np.sqrt(var_mean))
        if n_cases > 1 and np.var(fc) > 0:
            slope = float(np.sum((fc - fc.mean()) * (u - mean_u)) / np.sum((fc - fc.mean()) ** 2))

    slope_pass = None if slope is None else bool(slope > 0)

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = "Fewer than 30 cases spread over at least 30 distinct days (%d cases on %d days)." % (n_cases, n_days)
    elif t_val is None:
        status = "inconclusive"
        decided = "The t of the unusual move could not be computed, so neither confirm nor reject rule is met."
    elif mean_u > 0 and t_val >= 2 and slope_pass:
        status = "confirmed"
        decided = "The mean unusual move is above 0 with a t of 2 or more, and the supporting slope is above 0."
    elif mean_u < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean unusual move is below 0 with a t of -2 or less."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "A t of 2 or more with a slope at or below 0 is inconclusive."
    else:
        status = "inconclusive"
        decided = "The t is between -2 and 2, which is inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_u,
            "statistic": None if t_val is None else {"name": "t of the mean, deviations summed per day", "value": t_val},
            "threshold": thr,
        },
        "supporting_check": {"name": "slope of unusual move on signal-bar forecast", "value": slope, "passed": slope_pass},
        "counts": {"cases": n_cases, "distinct days": n_days},
        "decided_by": decided,
        "reading": ("Cases are taken from the recorded forecast as is (its regime veto already applied), the minimum is read "
                    "as at least 30 cases and at least 30 distinct days, the day-clustered t uses a G/(G-1) correction, "
                    "and the slope is the ordinary least-squares slope of the unusual move on the forecast."),
    }
