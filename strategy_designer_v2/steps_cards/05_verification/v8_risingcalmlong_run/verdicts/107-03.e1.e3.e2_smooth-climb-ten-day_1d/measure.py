import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    RAW = "debug_info.components.scaled_rise.last_history_value"

    # ---------- 1. Situation check: is the forecast long on bars where the scaled 20-day rise is positive? ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            close = pd.to_numeric(d["close"], errors="coerce")
            raw = pd.to_numeric(d[RAW], errors="coerce") if RAW in d.columns else pd.Series(np.nan, index=d.index)
            # The ratio's sign is the sign of the 20-day return (its denominator is positive).
            # Where the raw value is not recorded, use that 20-day return, inside the window only.
            ret20 = close / close.shift(20) - 1.0
            sig = raw.where(raw.notna(), ret20)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (fc > 0) & sig.notna() & (sig > 0)
            n_agree += int(agree.sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    main_name = "OLS slope of excess 10-day forward return on forecast, rising-calm grid bars"
    threshold = "confirm: slope > 0 with t >= 2 and supporting check passes; reject: slope < 0 with t <= -2"
    sup_name = "mean excess 10-day return on grid bars with forecast > 0 is above 0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a nonzero forecast are long bars with a positive "
                           "scaled 20-day rise, as the Fidelity's situation and outcome require."),
            "reading": "The situation is the scaled 20-day rise above 0 and the side long; the regime is left out of this check.",
        }

    # ---------- 2. Criterion ----------
    # Non-overlapping 10-bar grid per window; forward 10-bar return inside the window.
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                rows.append({
                    "coin": coin,
                    "fwd": c1 / c0 - 1.0,
                    "forecast": fc[i],
                    "trend": d["regime_trend"].iloc[i],
                    "agit": d["regime_agitation"].iloc[i],
                    "day": ts.iloc[i].normalize() if pd.notna(ts.iloc[i]) else pd.NaT,
                })
    g = pd.DataFrame(rows, columns=["coin", "fwd", "forecast", "trend", "agit", "day"])

    # Holding: the coin's mean 10-day return over the grid of all its windows.
    if len(g):
        coin_mean = g.groupby("coin")["fwd"].mean()
        g["excess"] = g["fwd"] - g["coin"].map(coin_mean)
    else:
        g["excess"] = pd.Series(dtype=float)

    s = g[(g["trend"] == "rising") & (g["agit"] == "calm")].copy()
    s = s[s["forecast"].notna() & s["excess"].notna() & s["day"].notna()]

    pos = s[s["forecast"] > 0]
    n_pos = int(len(pos))
    n_cases = int(len(s))
    n_days = int(s["day"].nunique()) if n_cases else 0

    sup_val = float(pos["excess"].mean()) if n_pos > 0 else None
    sup_pass = (sup_val is not None) and (sup_val > 0)

    slope = None
    tval = None
    if n_cases >= 3:
        x = s["forecast"].values.astype(float)
        y = s["excess"].values.astype(float)
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        if sxx > 0:
            slope = float(np.sum(xc * (y - y.mean())) / sxx)
            intercept = y.mean() - slope * x.mean()
            e = y - intercept - slope * x
            score = pd.Series(xc * e).groupby(s["day"].values).sum().values
            G = len(score)
            if G > 1:
                var = (G / (G - 1)) * float(np.sum(score ** 2)) / sxx ** 2
                if var > 0:
                    tval = float(slope / np.sqrt(var))

    counts = {
        "grid cases with forecast above 0": n_pos,
        "grid cases in rising calm regime": n_cases,
        "days": n_days,
    }
    reading = ("Holding is each coin's mean 10-day return on the non-overlapping grid of all its windows; "
               "'cases summed per day' is read as a day-clustered (CR1, G/(G-1)) standard error of the OLS slope; "
               "the plan's 30-case minimum is applied as 'not observable'.")

    statistic = {"name": "OLS slope t, day-clustered", "value": tval} if tval is not None else None
    main = {"name": main_name, "value": slope, "statistic": statistic, "threshold": threshold}
    supp = {"name": sup_name, "value": sup_val, "passed": sup_pass if n_pos > 0 else None}

    if n_pos < 30:
        status = "not observable"
        decided = f"Only {n_pos} grid cases with forecast above 0, fewer than the plan's minimum of 30."
    elif slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in the forecast or too few days), so neither rule is met."
    elif slope > 0 and tval >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope is positive with t >= 2 and the mean excess return on forecast > 0 bars is above 0."
        else:
            status = "inconclusive"
            decided = "The slope is positive with t >= 2 but the supporting check fails, which the plan calls inconclusive."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
