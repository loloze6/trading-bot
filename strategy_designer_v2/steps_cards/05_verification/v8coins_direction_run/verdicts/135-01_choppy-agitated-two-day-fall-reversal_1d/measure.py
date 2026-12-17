import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    RAW = "debug_info.components.two_day_fall.last_history_value"

    # ---------- 1. Situation check: a two-day fall, expected side long ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            if "forecast" not in df.columns or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            # two-day return within the window (fallback when the raw value is not recorded)
            ret2 = close / close.shift(2) - 1.0
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            sit_val = raw.where(raw.notna(), ret2)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (sit_val < 0) & (fc > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "forecast-weighted mean excess 10-day return (over holding)"
    threshold_txt = "confirm: t >= 2 with slope > 0; reject: t <= -2; otherwise inconclusive"
    reading = ("Cases are grid bars (positions 0,10,20,... of each window) with forecast > 0 and a close 10 bars later "
               "in the same window; holding is the coin's mean 10-day return on the same grid over all its windows; "
               "the t uses per-day sums of forecast-weighted deviations from the weighted mean (clustered by day); "
               "the plan's 'fewer than 30 cases or 20 days' minimums give 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None, "active bars": n_active},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are long bars after a two-day fall "
                           "(the plan's situation and side)" if n_active > 0 else
                           "The record has no bar with a non-zero forecast, so the plan's situation is never traded"),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    # holding: coin mean 10-day return on the non-overlapping grid of all its windows
    coin_mean = {}
    case_rows = []
    for coin, wins in bars.items():
        all_r = []
        per_win = []
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            if len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values if "forecast" in df.columns \
                else np.full(len(df), np.nan)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_r.append(r)
                f = fc[i]
                if np.isfinite(f) and f > 0 and pd.notna(ts.iloc[i]):
                    per_win.append((ts.iloc[i].floor("D"), float(f), float(r)))
        if len(all_r) == 0:
            continue
        m = float(np.mean(all_r))
        coin_mean[coin] = m
        for d, f, r in per_win:
            case_rows.append({"coin": coin, "day": d, "f": f, "x": r - m})

    cases = pd.DataFrame(case_rows, columns=["coin", "day", "f", "x"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    value = None
    t = None
    slope = None
    if n_cases > 0 and cases["f"].sum() > 0:
        sf = cases["f"].sum()
        value = float((cases["f"] * cases["x"]).sum() / sf)
        dev = cases["f"] * (cases["x"] - value)
        D = dev.groupby(cases["day"]).sum().values
        G = len(D)
        if G >= 2:
            var = (G / (G - 1)) * float(np.sum(D ** 2)) / (sf ** 2)
            if var > 0:
                t = float(value / np.sqrt(var))
        if n_cases >= 2 and cases["f"].nunique() > 1:
            slope = float(np.polyfit(cases["f"].values, cases["x"].values, 1)[0])

    slope_pass = None if slope is None else bool(slope > 0)

    if n_cases < 30 or n_days < 20:
        status = "not observable"
        decided = (f"The plan's minimum counts are not reached ({n_cases} cases against 30, "
                   f"{n_days} distinct days against 20).")
    elif t is None:
        status = "inconclusive"
        decided = "The t of the weighted mean excess return could not be computed, so neither rule is met."
    elif t >= 2 and slope_pass:
        status = "confirmed"
        decided = "The forecast-weighted mean excess 10-day return has t >= 2 and the supporting slope is above 0."
    elif t <= -2:
        status = "rejected"
        decided = "The forecast-weighted mean excess 10-day return has t <= -2."
    elif t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the slope of excess return on forecast is at or below 0, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": value,
            "statistic": None if t is None else {"name": "t of the weighted mean, cases of a day summed", "value": t},
            "threshold": threshold_txt,
        },
        "supporting_check": {
            "name": "least-squares slope of excess 10-day return on forecast > 0",
            "value": slope,
            "passed": slope_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
