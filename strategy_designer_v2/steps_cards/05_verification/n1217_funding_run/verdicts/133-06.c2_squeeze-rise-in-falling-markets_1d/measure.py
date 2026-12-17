import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    FGAP_COL = "debug_info.components.funding_gap.last_history_value"

    # ---------- 1. Situation check ----------
    # Situation (Fidelity): the 1-day return > 0 and the funding gap
    # (prior 90-day mean minus today's funding) > 0. Side: long.
    # The falling regime is not part of this check.
    n_active = 0
    n_agree = 0
    n_unverifiable = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            ret1 = close / close.shift(1) - 1.0  # inside the window only
            if FGAP_COL in df.columns:
                fgap = pd.to_numeric(df[FGAP_COL], errors="coerce")
            else:
                fgap = pd.Series(np.nan, index=df.index)
            # Fallback where the component is not recorded: rebuild it from funding_rate
            if "funding_rate" in df.columns:
                fr = pd.to_numeric(df["funding_rate"], errors="coerce")
                rebuilt = fr.shift(1).rolling(90, min_periods=90).mean() - fr
                fgap = fgap.where(fgap.notna(), rebuilt)
            active = fc.notna() & (fc != 0)
            for i in np.where(active.values)[0]:
                r, g, f = ret1.iloc[i], fgap.iloc[i], fc.iloc[i]
                if pd.isna(r) or pd.isna(g):
                    n_unverifiable += 1
                    continue
                n_active += 1
                if (r > 0) and (g > 0) and (f > 0):
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = (agreement is not None) and (agreement >= 0.90)

    main_name = "mean 3-bar excess return of forecast>0 cases (non-overlapping grid), before costs"
    threshold = "confirm: t >= 2 with slope > 0; reject: t <= -2; else inconclusive; at least 30 cases on 30 distinct days"
    reading_base = ("Active bars whose 1-day return or funding gap cannot be computed (a window's first bar, "
                    "or no funding history) are left out of the agreement share; the coin's mean 3-bar return is "
                    "taken over every bar of its non-overlapping 3-bar grids in all its windows; the t grouped by "
                    "day is the cluster-by-day t (deviations summed per day, G/(G-1) correction); the plan's "
                    "'fewer than 30 cases or 30 days' is reported as 'not observable' per the workflow's rule; "
                    "the slope is an OLS slope of excess return on forecast.")

    if n_active > 0 and not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of the active bars are long bars with a positive 1-day return and "
                           "funding below its prior 90-day mean, as the Fidelity's situation requires."),
            "reading": reading_base,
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
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for t in range(0, n, H):
                if t + H >= n:
                    break
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_grid_rets.append(r)
                if np.isfinite(fc[t]) and fc[t] > 0:
                    coin_cases.append((r, float(fc[t]), ts.iloc[t].strftime("%Y-%m-%d")))
        if not coin_grid_rets:
            continue
        mu = float(np.mean(coin_grid_rets))
        for r, f, d in coin_cases:
            rows.append({"coin": coin, "excess": r - mu, "forecast": f, "day": d})

    cases = pd.DataFrame(rows, columns=["coin", "excess", "forecast", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}
    sit = {"agreement": (float(agreement) if agreement is not None else None), "passed": bool(passed)}

    if n_cases < 30 or n_days < 30:
        return {
            "status": "not observable",
            "situation_check": sit,
            "main_measure": {"name": main_name,
                             "value": float(cases["excess"].mean()) if n_cases else None,
                             "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": f"The plan needs at least 30 cases on at least 30 distinct days; there are {n_cases} cases on {n_days} days.",
            "reading": reading_base,
        }

    x = cases["excess"].values.astype(float)
    mean_ex = float(np.mean(x))
    dev = cases.assign(d=x - mean_ex).groupby("day")["d"].sum().values
    G = len(dev)
    var = (G / (G - 1)) * float(np.sum(dev ** 2)) / (n_cases ** 2)
    se = np.sqrt(var)
    t_stat = float(mean_ex / se) if se > 0 else float("nan")

    f = cases["forecast"].values.astype(float)
    if np.var(f) > 0:
        slope = float(np.sum((f - f.mean()) * (x - x.mean())) / np.sum((f - f.mean()) ** 2))
    else:
        slope = float("nan")
    slope_ok = bool(np.isfinite(slope) and slope > 0)

    if np.isfinite(t_stat) and t_stat >= 2 and slope_ok:
        status = "confirmed"
        decided = "The mean excess return has t >= 2 and the slope on the forecast is above 0 (confirm rule)."
    elif np.isfinite(t_stat) and t_stat <= -2:
        status = "rejected"
        decided = "The mean excess return has t <= -2 (reject rule)."
    elif np.isfinite(t_stat) and t_stat >= 2:
        status = "inconclusive"
        decided = "The mean excess return has t >= 2 but the slope is 0 or below (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "The t of the mean excess return lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": {"name": main_name, "value": mean_ex,
                         "statistic": {"name": "t of the mean, grouped by day",
                                       "value": t_stat if np.isfinite(t_stat) else None},
                         "threshold": threshold},
        "supporting_check": {"name": "OLS slope of excess return on forecast",
                             "value": slope if np.isfinite(slope) else None,
                             "passed": slope_ok},
        "counts": counts,
        "decided_by": decided,
        "reading": reading_base,
    }
