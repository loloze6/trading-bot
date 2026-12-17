import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    RAW = "debug_info.components.gap.last_history_value"

    # ---------- 1. Situation check ----------
    # Situation: the coin's one-day return is below the market's (raw gap < 0); expected side: long (forecast > 0).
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
            # Fallback for bars where the component is not recorded: recompute from prices
            close = pd.to_numeric(d["close"], errors="coerce")
            coin_lr = np.log(close / close.shift(1))
            if "market_return" in d.columns:
                mr = pd.to_numeric(d["market_return"], errors="coerce")
                recomputed = coin_lr - np.log1p(mr)
            else:
                recomputed = pd.Series(np.nan, index=d.index)
            raw = raw.where(raw.notna(), recomputed)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw < 0) & (fc > 0)
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.90)

    main_name = "OLS slope of excess 3-day return on forecast, over forecast>0 grid cases"
    threshold = "confirm: slope t >= 2 with mean excess > 0; reject: slope t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active_bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are bars where the coin's one-day "
                           "log move lagged the market's with a positive (long) forecast."),
            "reading": "none",
        }

    # ---------- 2. Criterion ----------
    # Coin's mean 3-day return over all its windows (non-overlapping grid), then the cases.
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] > 0:
                    coin_cases.append((ts.iloc[i].floor("D"), float(fc[i]), r))
        if len(coin_rets) == 0:
            continue
        drift = float(np.mean(coin_rets))
        for day, f, r in coin_cases:
            rows.append({"coin": coin, "day": day, "x": f, "y": r - drift})

    cases = pd.DataFrame(rows, columns=["coin", "day", "x", "y"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases > 0 else 0
    counts = {"grid cases with forecast > 0": n_cases, "distinct days": n_days}

    reading = ("Cases are forecast>0 bars at positions 0,3,6,... of each window with a 3-bar return inside the window; "
               "the coin's mean 3-day return is taken on the same non-overlapping grid over all its windows; "
               "'cases of one day summed together' is read as a day-clustered standard error of the OLS slope "
               "(residual x centred-forecast scores summed per UTC day, CR1 correction).")

    if n_cases < 100 or n_days < 100:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "mean excess 3-day return over cases > 0",
                                 "value": float(cases["y"].mean()) if n_cases > 0 else None,
                                 "passed": None},
            "counts": counts,
            "decided_by": ("The plan's minimum of 100 grid cases with forecast > 0 on at least 100 distinct days "
                           "is not reached."),
            "reading": reading,
        }

    x = cases["x"].values.astype(float)
    y = cases["y"].values.astype(float)
    xm = x.mean()
    xc = x - xm
    sxx = float(np.sum(xc ** 2))
    slope = None
    t_slope = float("nan")
    if sxx > 0:
        b = float(np.sum(xc * (y - y.mean())) / sxx)
        a = y.mean() - b * xm
        resid = y - a - b * x
        score = pd.Series(xc * resid).groupby(cases["day"].values).sum().values
        G = len(score)
        N = len(y)
        K = 2
        corr = (G / (G - 1)) * ((N - 1) / (N - K)) if G > 1 and N > K else 1.0
        var_b = corr * float(np.sum(score ** 2)) / (sxx ** 2)
        slope = b
        if var_b > 0:
            t_slope = b / np.sqrt(var_b)

    mean_ex = float(np.mean(y))
    sup_pass = bool(mean_ex > 0)

    if np.isfinite(t_slope) and t_slope >= 2 and sup_pass:
        status = "confirmed"
        decided = "Confirm: the slope's t is 2 or more and the mean excess return over the cases is above 0."
    elif np.isfinite(t_slope) and t_slope <= -2:
        status = "rejected"
        decided = "Reject: the slope's t is -2 or less."
    elif np.isfinite(t_slope) and t_slope >= 2:
        status = "inconclusive"
        decided = "Inconclusive: the slope's t is 2 or more but the mean excess return is at or below 0."
    else:
        status = "inconclusive"
        decided = "Inconclusive: the slope's t is between -2 and 2 (or undefined)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name,
                         "value": float(slope) if slope is not None else None,
                         "statistic": {"name": "slope t (day-clustered)",
                                       "value": float(t_slope) if np.isfinite(t_slope) else None},
                         "threshold": threshold},
        "supporting_check": {"name": "mean excess 3-day return over cases > 0",
                             "value": mean_ex, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
