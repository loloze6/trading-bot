import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.scaled_fall.last_history_value"
    MIN_CASES = 100
    MIN_DAYS = 60
    T_BAR = 2.0

    # ---------- 1. Situation check (regime excluded: checked by code from the regime columns) ----------
    n_active = 0
    n_agree = 0
    per_coin = {}  # coin -> list of DataFrames (one per window) with needed fields

    for coin, wins in bars.items():
        frames = []
        for wname, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy()
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            prev_close = close.shift(1)  # inside the window only
            # The situation: a one-day fall (raw value > 0). Raw value from the record,
            # recomputed from prices (close below previous close) where not recorded.
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)
            fall_from_price = (close < prev_close)
            fall = np.where(raw.notna(), raw > 0, fall_from_price.fillna(False))
            fall = pd.Series(fall, index=d.index).astype(bool)

            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & fall & (fc > 0)).sum())

            nxt = close.shift(-1) / close - 1.0  # next-day return inside the window
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            frames.append(pd.DataFrame({
                "day": ts.dt.floor("D"),
                "fc": fc.values,
                "ret": nxt.values,
                "trend": d["regime_trend"].astype(str).values,
                "agit": d["regime_agitation"].astype(str).values,
            }))
        if frames:
            per_coin[coin] = frames

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "forecast-weighted mean next-day excess return (in-regime, forecast > 0)"
    threshold = "confirm: > 0 with t >= 2 and slope > 0; reject: < 0 with t <= -2; else inconclusive"
    sup_name = "OLS slope of next-day excess return on forecast"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"in-regime fall days (cases)": None, "distinct days": None, "active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are one-day fall bars held long, "
                           "so the config does not do what the plan's situation and side say."
                           if n_active > 0 else "The forecast is never non-zero, so the config never takes the plan's situation."),
            "reading": "The situation check compares active bars with fall bars (raw value > 0, or close below the previous close where the raw value is not recorded) on the long side, leaving the regime to the code's check.",
        }

    # ---------- 2. Criterion ----------
    cases = []
    for coin, frames in per_coin.items():
        allc = pd.concat(frames, ignore_index=True)
        coin_mean = allc["ret"].dropna().mean()  # coin's mean daily return over all its windows
        sel = allc[(allc["trend"] == "rising") & (allc["agit"] == "agitated") & (allc["fc"] > 0)
                   & allc["ret"].notna() & allc["day"].notna()].copy()
        if len(sel) == 0:
            continue
        sel["ex"] = sel["ret"] - coin_mean
        sel["coin"] = coin
        cases.append(sel[["coin", "day", "fc", "ex"]])

    if cases:
        C = pd.concat(cases, ignore_index=True)
    else:
        C = pd.DataFrame(columns=["coin", "day", "fc", "ex"])

    n_cases = int(len(C))
    n_days = int(C["day"].nunique()) if n_cases else 0
    counts = {"in-regime fall days (cases)": n_cases, "distinct days": n_days}

    wmean = None
    t = None
    slope = None
    if n_cases > 0:
        f = C["fc"].to_numpy(float)
        x = C["ex"].to_numpy(float)
        sf = f.sum()
        wmean = float((f * x).sum() / sf)
        # day-clustered standard error: weighted deviations summed per day
        C = C.assign(dev=f * (x - wmean))
        D = C.groupby("day")["dev"].sum().to_numpy(float)
        K = len(D)
        if K > 1:
            var = (D ** 2).sum() / sf ** 2 * K / (K - 1)
            se = np.sqrt(var)
            t = float(wmean / se) if se > 0 else None
        if n_cases > 1 and np.ptp(f) > 0:
            fm = f.mean()
            slope = float(((f - fm) * (x - x.mean())).sum() / ((f - fm) ** 2).sum())

    slope_ok = None if slope is None else bool(slope > 0)

    reading = ("Cases are in-regime bars (regime_trend rising, regime_agitation agitated) with forecast > 0 and a next-day "
               "return inside the window, the coin's mean is the mean of all its next-day returns across all windows, and the "
               "weighted mean's t uses a day-clustered standard error (forecast-weighted deviations summed per day, K/(K-1) correction).")

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"Minimum counts not reached: {n_cases} cases (need 100) and {n_days} distinct days (need 60).")
    elif wmean is None or t is None:
        status = "inconclusive"
        decided = "The t-statistic could not be computed, so neither the confirm nor the reject rule is met."
    elif wmean > 0 and t >= T_BAR and slope_ok:
        status = "confirmed"
        decided = "The weighted mean excess return is above 0 with t >= 2 and the slope is positive."
    elif wmean < 0 and t <= -T_BAR:
        status = "rejected"
        decided = "The weighted mean excess return is below 0 with t <= -2."
    elif wmean > 0 and t >= T_BAR:
        status = "inconclusive"
        decided = "t >= 2 but the slope is at or below 0, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": wmean,
            "statistic": None if t is None else {"name": "t of the weighted mean, cases summed per day", "value": t},
            "threshold": threshold,
        },
        "supporting_check": {"name": sup_name, "value": slope, "passed": slope_ok},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
