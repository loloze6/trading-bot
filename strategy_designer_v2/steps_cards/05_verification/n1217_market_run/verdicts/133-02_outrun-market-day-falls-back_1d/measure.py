import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    RAW = "debug_info.components.gap.last_history_value"

    # ---------- 1. Situation check: raw gap > 0 and short (forecast < 0) ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            # Fallback when the raw value is not recorded: the coin's 1-bar log move minus the market's.
            if raw.isna().any() and "market_return" in df.columns:
                close = pd.to_numeric(df["close"], errors="coerce")
                lr = np.log(close / close.shift(1))
                mr = pd.to_numeric(df["market_return"], errors="coerce")
                raw = raw.fillna(lr - mr)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & (raw > 0) & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "forecast-weighted mean short-side 3-bar return minus the coin's mean 3-bar return"
    threshold = "confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None, "active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are bars with a positive "
                           "coin-minus-market gap and a short forecast, as the Fidelity's situation and side require."
                           if n_active > 0 else "The record has no bar with a non-zero forecast."),
            "reading": "Situation = raw gap (last_history_value) > 0, expected side = short (forecast < 0).",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        grid_all = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for t in range(0, n - H, H):
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_all.append(r)
                f = fc[t]
                if np.isfinite(f) and f < 0:
                    coin_cases.append((r, f, ts.iloc[t].floor("D")))
        if not grid_all:
            continue
        drift = float(np.mean(grid_all))
        for r, f, d in coin_cases:
            rows.append({"coin": coin, "ex": r - drift, "f": f, "day": d})

    cases = pd.DataFrame(rows, columns=["coin", "ex", "f", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    mean = None
    t_stat = None
    slope = None
    if n_cases > 0:
        x = -cases["ex"].values  # short direction
        wgt = np.abs(cases["f"].values)
        W = wgt.sum()
        if W > 0:
            mean = float((wgt * x).sum() / W)
            dev = pd.Series(wgt * (x - mean)).groupby(cases["day"].values).sum().values
            G = len(dev)
            if G > 1:
                var = (dev ** 2).sum() * G / (G - 1) / W ** 2
                se = np.sqrt(var)
                t_stat = float(mean / se) if se > 0 else None
        if n_cases > 1 and np.var(cases["f"].values) > 0:
            slope = float(np.polyfit(cases["f"].values, cases["ex"].values, 1)[0])

    slope_pass = None if slope is None else bool(slope > 0)
    reading = ("Cases are grid bars (positions 0,3,6,... of each window) with forecast < 0 and a close 3 bars later "
               "in the same window, drift is the coin's mean 3-bar return on that grid over all its windows, the t is "
               "the weighted mean over a day-clustered standard error (weighted deviations summed per UTC day), the slope "
               "regresses the unsigned drift-removed return on the forecast, and a shortfall of the minimum counts is "
               "reported as 'not observable'.")

    main = {"name": main_name, "value": mean,
            "statistic": {"name": "day-clustered t of the weighted mean", "value": t_stat} if t_stat is not None else None,
            "threshold": threshold}
    support = {"name": "OLS slope of drift-removed 3-bar return on forecast (> 0)", "value": slope, "passed": slope_pass}

    if n_cases < 300 or n_days < 100:
        status = "not observable"
        decided = (f"The plan's minimum of 300 cases on 100 distinct days is not reached "
                   f"({n_cases} cases on {n_days} days).")
    elif mean is None or t_stat is None:
        status = "inconclusive"
        decided = "The weighted mean or its t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean > 0 and t_stat >= 2:
        if slope_pass:
            status = "confirmed"
            decided = "The weighted mean short-side excess return is above 0 with t >= 2 and the slope is above 0."
        else:
            status = "inconclusive"
            decided = "The main measure confirms (mean > 0, t >= 2) but the slope is at or below 0, which the plan calls inconclusive."
    elif mean < 0 and t_stat <= -2:
        status = "rejected"
        decided = "The weighted mean short-side excess return is below 0 with t <= -2: the gap continues instead of reversing."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
