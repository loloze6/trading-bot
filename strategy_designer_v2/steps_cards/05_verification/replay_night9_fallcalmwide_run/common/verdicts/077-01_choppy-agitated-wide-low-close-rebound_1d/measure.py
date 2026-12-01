import numpy as np
import pandas as pd


def measure(bars):
    # ---------- helpers ----------
    def _day_key(ts):
        t = pd.to_datetime(ts, utc=True, errors="coerce")
        return t.dt.floor("D")

    # ---------- 1. situation check (from prices) ----------
    # Situation (Fidelity): wide day (range >= its 30-day mean bar range) closing in the bottom quarter
    # of its range; outcome is a rise, so expected side is long (forecast > 0).
    n_active_checkable = 0
    n_agree = 0
    n_active_total = 0

    # ---------- 2. criterion data ----------
    case_rows = []  # (coin, day, excess, forecast)

    for coin, windows in bars.items():
        # coin's mean daily return over all its windows (inside each window only)
        all_rets = []
        prepared = []
        for wname, df in windows.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy()
            if "timestamp" in d.columns:
                d = d.sort_values("timestamp").reset_index(drop=True)
            for c in ("open", "high", "low", "close", "forecast"):
                if c in d.columns:
                    d[c] = pd.to_numeric(d[c], errors="coerce")
            close = d["close"]
            r1 = close.shift(-1) / close - 1.0
            all_rets.append(r1.dropna().values)
            prepared.append((d, r1))

        if len(all_rets) == 0:
            continue
        cat = np.concatenate(all_rets) if len(all_rets) else np.array([])
        if cat.size == 0:
            continue
        coin_mean = float(np.mean(cat))

        for d, r1 in prepared:
            high, low, close = d["high"], d["low"], d["close"]
            fc = d["forecast"].fillna(0.0) if "forecast" in d.columns else pd.Series(0.0, index=d.index)
            rng = high - low
            mean_rng = rng.rolling(30, min_periods=30).mean()
            wide = rng / mean_rng.replace(0, np.nan)
            loc = (close - low) / rng.replace(0, np.nan)
            checkable = wide.notna() & loc.notna()
            situation = (wide >= 1.0) & (loc <= 0.25)

            active = fc != 0
            n_active_total += int(active.sum())
            chk = active & checkable
            n_active_checkable += int(chk.sum())
            n_agree += int((chk & situation & (fc > 0)).sum())

            days = _day_key(d["timestamp"])
            is_case = (fc > 0) & r1.notna() & days.notna()
            for i in np.where(is_case.values)[0]:
                case_rows.append((coin, days.iloc[i], float(r1.iloc[i]) - coin_mean, float(fc.iloc[i])))

    agreement = (n_agree / n_active_checkable) if n_active_checkable > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    reading = ("Wide is recomputed as (high-low) over the mean (high-low) of the last 30 bars including the current one "
               "and close location as (close-low)/(high-low), and active bars of a window's first 29 bars (where the "
               "30-bar mean cannot be formed inside the window) are left out of the agreement; cases are all bars with "
               "forecast > 0 (horizon 1 bar, so every bar is on the grid), the coin's mean is over all its 1-bar returns "
               "in all windows, the day-clustered t sums deviations per UTC day with a G/(G-1) correction, the slope is "
               "OLS of excess on the forecast value, and the plan's 'fewer than 30 distinct case days' minimum is "
               "reported as not observable.")

    main_name = "mean next-day excess return on case bars (forecast > 0)"
    threshold = "confirm: mean > 0 with day-clustered t >= 2 and slope > 0; reject: mean < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars checked": n_active_checkable, "active bars": n_active_total},
            "decided_by": ("Fewer than 90 % of the active bars are wide (range >= 30-day mean bar range) days closing in "
                           "the bottom quarter of their range with a long forecast, as the plan's situation requires."),
            "reading": reading,
        }

    if len(case_rows) == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": passed},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "slope of next-day excess on forecast size", "value": None, "passed": None},
            "counts": {"distinct case days": 0, "cases": 0},
            "decided_by": "The plan's minimum of 30 distinct case days is not reached (0 case days).",
            "reading": reading,
        }

    cases = pd.DataFrame(case_rows, columns=["coin", "day", "x", "f"])
    n = len(cases)
    x = cases["x"].values
    mean_x = float(np.mean(x))
    dev = x - mean_x
    day_sums = pd.Series(dev).groupby(cases["day"].values).sum().values
    G = len(day_sums)

    t_val = None
    if G > 1 and n > 0:
        var = (G / (G - 1.0)) * float(np.sum(day_sums ** 2)) / (n ** 2)
        if var > 0:
            t_val = float(mean_x / np.sqrt(var))

    slope = None
    f = cases["f"].values
    if n >= 2 and np.var(f) > 0:
        slope = float(np.sum((f - f.mean()) * (x - x.mean())) / np.sum((f - f.mean()) ** 2))
    slope_pass = None if slope is None else bool(slope > 0)

    counts = {"distinct case days": int(G), "cases": int(n)}

    if G < 30:
        status = "not observable"
        decided_by = f"The plan's minimum of 30 distinct case days is not reached ({G} case days)."
    elif t_val is None:
        status = "inconclusive"
        decided_by = "The day-clustered t cannot be computed, so neither the confirm nor the reject rule is met."
    elif mean_x > 0 and t_val >= 2:
        if slope_pass:
            status = "confirmed"
            decided_by = "Mean next-day excess return is above 0 with t >= 2 and the slope on forecast size is above 0."
        else:
            status = "inconclusive"
            decided_by = "Mean next-day excess return is above 0 with t >= 2 but the slope on forecast size is not above 0."
    elif mean_x < 0 and t_val <= -2:
        status = "rejected"
        decided_by = "Mean next-day excess return is below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided_by = "The day-clustered t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": {
            "name": main_name,
            "value": mean_x,
            "statistic": None if t_val is None else {"name": "t of the mean, clustered by day", "value": t_val},
            "threshold": threshold,
        },
        "supporting_check": {"name": "slope of next-day excess on forecast size", "value": slope, "passed": slope_pass},
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
