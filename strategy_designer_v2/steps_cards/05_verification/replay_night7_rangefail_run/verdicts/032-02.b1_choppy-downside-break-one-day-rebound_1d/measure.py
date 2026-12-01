import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.depth.last_history_value"

    # ---------- 1. Situation check ----------
    # Situation: close below the lowest low of the prior 20 bars.
    # Expected side: long, because the plan's outcome is a rise.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            low = pd.to_numeric(df["low"], errors="coerce")
            prior_low = low.shift(1).rolling(20, min_periods=20).min()
            price_sit = close < prior_low
            price_known = prior_low.notna() & close.notna()
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            active = fc.notna() & (fc != 0)
            for i in np.where(active.values)[0]:
                n_active += 1
                if not np.isnan(raw.iloc[i]):
                    sit = raw.iloc[i] < 0
                elif price_known.iloc[i]:
                    sit = bool(price_sit.iloc[i])
                else:
                    sit = False
                if sit and fc.iloc[i] > 0:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = (agreement is not None) and (agreement >= 0.90)

    main_name = "mean next-day unusual move (return minus coin mean daily return) over cases with forecast > 0"
    threshold = "confirm: mean > 0 with t >= 2.0 and slope > 0; reject: mean < 0 with t <= -2.0; at least 30 distinct case days"
    reading = ("The situation is read from the raw depth value (< 0), or from prices when it is not recorded; "
               "the cases are the bars with forecast > 0 and regime_trend == 'choppy', as the plan's Regime line holds no position outside choppy; "
               "the window's last bar is left out, having no next close; "
               "the t is day-clustered: the deviations are summed per UTC day, SE = sqrt(G/(G-1) * sum of squared day sums) / n.")

    if not passed:
        if n_active == 0:
            decided = "The record has no active bar, so the forecast never takes the plan's situation."
        else:
            decided = (f"Only {agreement:.3f} of the active bars are closes under the prior 20-day low with a long forecast; "
                       "the plan expects at least 0.90.")
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": decided,
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    xs, fs, days = [], [], []
    for coin, wins in bars.items():
        # The coin's mean daily return, over all its windows together.
        all_r = []
        per_win = []
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            r = close.shift(-1) / close - 1.0
            all_r.append(r.dropna().values)
            per_win.append((df, r))
        allv = np.concatenate(all_r) if all_r else np.array([])
        if allv.size == 0:
            continue
        mu = float(np.mean(allv))
        for df, r in per_win:
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            choppy = df["regime_trend"].astype(str) == "choppy"
            mask = (fc > 0) & choppy & r.notna()
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for i in np.where(mask.values)[0]:
                xs.append(float(r.iloc[i]) - mu)
                fs.append(float(fc.iloc[i]))
                days.append(ts.iloc[i].strftime("%Y-%m-%d"))

    n = len(xs)
    xs_a = np.array(xs, dtype=float)
    fs_a = np.array(fs, dtype=float)
    n_days = len(set(days))

    mean = float(xs_a.mean()) if n > 0 else None
    tval = None
    if n > 0 and n_days >= 2:
        dev = pd.Series(xs_a - mean).groupby(pd.Series(days)).sum().values
        G = len(dev)
        var = (G / (G - 1)) * np.sum(dev ** 2) / n ** 2
        if var > 0:
            tval = float(mean / np.sqrt(var))

    slope = None
    if n >= 2 and np.var(fs_a) > 0:
        fc_c = fs_a - fs_a.mean()
        slope = float(np.sum(fc_c * (xs_a - xs_a.mean())) / np.sum(fc_c ** 2))
    slope_pass = None if slope is None else bool(slope > 0)

    counts = {"cases (distinct days)": int(n_days), "cases (coin-bars)": int(n)}

    if n_days < 30:
        status = "not observable"
        decided = f"The cases fall on {n_days} distinct days, under the plan's minimum of 30."
    elif tval is not None and mean > 0 and tval >= 2.0 and slope_pass:
        status = "confirmed"
        decided = "The mean unusual move is > 0 with t >= 2.0, and the supporting slope is > 0."
    elif tval is not None and mean < 0 and tval <= -2.0:
        status = "rejected"
        decided = "The mean unusual move is < 0 with t <= -2.0."
    else:
        status = "inconclusive"
        if tval is not None and tval >= 2.0:
            decided = "The t is >= 2.0 but the slope is not > 0, which the plan rules inconclusive."
        else:
            decided = "The t lies between -2.0 and 2.0, which the plan rules inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean,
            "statistic": None if tval is None else {"name": "t of the mean, cases of one day together", "value": tval},
            "threshold": threshold,
        },
        "supporting_check": {"name": "OLS slope of the next-day unusual move on the forecast", "value": slope, "passed": slope_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
