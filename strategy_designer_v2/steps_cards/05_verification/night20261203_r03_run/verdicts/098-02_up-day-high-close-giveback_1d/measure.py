import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 2
    RAW = "debug_info.components.close_loc.last_history_value"

    # ---------- 1. Situation check: up day (1-bar return > 0) with close above the day's low, short side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            high = pd.to_numeric(d["high"], errors="coerce")
            low = pd.to_numeric(d["low"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            ret1 = close / close.shift(1) - 1.0  # inside the window only
            rng = (high - low)
            loc_px = pd.Series(np.where(rng > 0, (close - low) / rng.replace(0, np.nan), np.nan))
            if RAW in d.columns:
                loc = pd.to_numeric(d[RAW], errors="coerce")
                loc = loc.where(loc.notna(), loc_px)
            else:
                loc = loc_px
            active = fc != 0
            # bars whose 1-bar return cannot be computed (first bar of a window) are left out of the check
            checkable = active & ret1.notna()
            situ = (ret1 > 0) & (loc > 0)
            on_side = fc < 0
            n_active += int(checkable.sum())
            n_agree += int((checkable & situ & on_side).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "slope of drift-adjusted 2-bar return on abs(forecast), short cases on the 2-bar grid"
    threshold = "confirm: slope < 0 with t <= -2 and top-third mean < 0; reject: slope > 0 with t >= +2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars checked": n_active},
            "decided_by": ("Fewer than 90% of the active bars are up days (one-day return > 0, close above the low) "
                           "with a short forecast, so the backtest does not hold the plan's situation on its side."
                           if n_active > 0 else "No active bar: the forecast is never non-zero."),
            "reading": "The first bar of each window, whose one-day return cannot be computed inside the window, is left out of the situation check.",
        }

    # ---------- 2. Criterion ----------
    # coin drift: mean 2-bar return over all windows, non-overlapping grid from each window's first row
    rows = []
    for coin, wins in bars.items():
        all_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for t in range(0, n - H, H):
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                if np.isfinite(fc[t]) and fc[t] < 0:
                    coin_cases.append((r, abs(fc[t]), ts.iloc[t].strftime("%Y-%m-%d")))
        if len(all_rets) == 0:
            continue
        drift = float(np.mean(all_rets))
        for r, a, day in coin_cases:
            rows.append({"coin": coin, "adj": r - drift, "absf": a, "day": day})

    cases = pd.DataFrame(rows, columns=["coin", "adj", "absf", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    slope = None
    t_slope = None
    if n_cases >= 3 and cases["absf"].nunique() > 1:
        lr = stats.linregress(cases["absf"].values, cases["adj"].values)
        slope = float(lr.slope)
        t_slope = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    top_mean = None
    if n_cases > 0:
        k = int(np.ceil(n_cases / 3.0))
        top = cases.sort_values("absf", ascending=False, kind="mergesort").head(k)
        top_mean = float(top["adj"].mean())
    sup_passed = (top_mean < 0) if top_mean is not None else None

    reading = ("The first bar of each window is left out of the situation check; the top third is the ceil(n/3) cases "
               "with the largest abs(forecast) (stable sort), the drift is the coin's mean 2-bar return on the same "
               "non-overlapping grid over all its windows, distinct days are UTC calendar dates of the case bars, "
               "and the plan's minimum counts lead to 'not observable'.")

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "OLS slope t", "value": t_slope} if t_slope is not None else None),
            "threshold": threshold}
    sup = {"name": "mean drift-adjusted 2-bar return of top third by abs(forecast)",
           "value": top_mean, "passed": sup_passed}

    if n_cases < 100 or n_days < 60:
        status = "not observable"
        decided = (f"The plan needs at least 100 cases over at least 60 distinct days; the record gives "
                   f"{n_cases} cases over {n_days} days.")
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t cannot be computed, so neither the confirm nor the reject rule is met."
    elif slope < 0 and t_slope <= -2 and sup_passed:
        status = "confirmed"
        decided = "The slope is negative with t <= -2 and the top third's mean drift-adjusted return is below 0."
    elif slope > 0 and t_slope >= 2:
        status = "rejected"
        decided = "The slope is positive with t >= +2: strong closes are followed by higher returns."
    elif slope < 0 and t_slope <= -2:
        status = "inconclusive"
        decided = "The slope is negative with t <= -2 but the top third's mean is not below 0."
    else:
        status = "inconclusive"
        decided = "The slope's |t| is below 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
