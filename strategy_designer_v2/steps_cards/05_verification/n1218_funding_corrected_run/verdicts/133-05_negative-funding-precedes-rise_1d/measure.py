import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    RAW = "debug_info.components.neg_funding.last_history_value"
    MIN_DAYS = 30

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            if "funding_rate" in df.columns:
                fr = pd.to_numeric(df["funding_rate"], errors="coerce")
                raw = raw.where(raw.notna(), -fr)
            active = fc.notna() & (fc != 0)
            situation = raw.notna() & (raw > 0)
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "forecast-weighted mean excess 5-bar return over cases with forecast > 0"
    threshold = "confirm: positive with t >= 2 and slope > 0; reject: negative with t <= -2"
    reading = ("Cases are grid bars at positions 0, 5, 10, ... of each window with forecast > 0 and a 5-bar forward "
               "close inside the window; the coin's mean 5-bar return pools the same grid over all its windows; the t "
               "of the weighted mean uses a day-clustered standard error (per-day sums of w*(x - mean), "
               "scaled by K/(K-1)); the situation is the raw component value > 0 (funding_rate < 0 where the raw "
               "value is missing); the plan's 'fewer than 30 distinct days' rule is treated as a minimum count, "
               "so it gives 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on the long side": n_agree},
            "decided_by": ("Fewer than 90% of bars with a nonzero forecast are bars of negative funding with a "
                           "long forecast, so the config does not do what the plan's Fidelity says."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                coin_grid_rets.append(r)
                f = fc[i]
                if np.isfinite(f) and f > 0 and not pd.isna(ts.iloc[i]):
                    coin_cases.append((ts.iloc[i].normalize(), float(f), float(r)))
        if len(coin_grid_rets) == 0:
            continue
        drift = float(np.mean(coin_grid_rets))
        for day, f, r in coin_cases:
            rows.append({"coin": coin, "day": day, "f": f, "x": r - drift})

    cases = pd.DataFrame(rows, columns=["coin", "day", "f", "x"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases > 0 else 0
    counts = {"cases": n_cases, "distinct days with cases": n_days}

    value = None
    t = None
    slope = None
    if n_cases > 0 and cases["f"].sum() > 0:
        wsum = float(cases["f"].sum())
        value = float((cases["f"] * cases["x"]).sum() / wsum)
        dev = cases["f"] * (cases["x"] - value)
        per_day = dev.groupby(cases["day"]).sum().values
        K = len(per_day)
        if K > 1:
            var = float(np.sum(per_day ** 2)) / wsum ** 2 * K / (K - 1)
            se = np.sqrt(var)
            t = float(value / se) if se > 0 else None
        if n_cases >= 2 and cases["f"].nunique() > 1:
            slope = float(stats.linregress(cases["f"].values, cases["x"].values).slope)

    slope_passed = None if slope is None else bool(slope > 0)
    main = {
        "name": main_name,
        "value": value,
        "statistic": None if t is None else {"name": "t of the weighted mean, cases of one day summed", "value": t},
        "threshold": threshold,
    }
    support = {"name": "OLS slope of excess 5-bar return on forecast", "value": slope, "passed": slope_passed}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} distinct days with cases, below the plan's minimum of 30."
    elif value is None or t is None:
        status = "inconclusive"
        decided = "The weighted mean or its t could not be computed, so neither the confirm nor the reject rule is met."
    elif value > 0 and t >= 2 and slope_passed:
        status = "confirmed"
        decided = "The forecast-weighted mean excess return is positive with t >= 2 and the slope is above 0."
    elif value < 0 and t <= -2:
        status = "rejected"
        decided = "The forecast-weighted mean excess return is negative with t <= -2."
    elif value > 0 and t >= 2:
        status = "inconclusive"
        decided = "A confirming t with a slope at or below 0 is inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which is inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
