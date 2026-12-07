import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    RAW = "debug_info.components.smooth_rise.last_history_value"
    MIN_CASES = 100
    MIN_DAYS = 40

    def _to_dt(s):
        if pd.api.types.is_numeric_dtype(s):
            v = pd.to_numeric(s, errors="coerce")
            med = np.nanmedian(v.values) if len(v) else 0
            unit = "ms" if med > 1e11 else "s"
            return pd.to_datetime(v, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True, errors="coerce")

    # ---------------- 1. Situation check ----------------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(d["close"], errors="coerce").values
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce").values.astype(float)
            else:
                raw = np.full(len(d), np.nan)
            # fallback where the raw value is missing: the 20-day return from prices, inside the window
            ret20 = np.full(len(d), np.nan)
            if len(d) > 20:
                ret20[20:] = close[20:] / close[:-20] - 1.0
            sit_val = np.where(np.isnan(raw), ret20, raw)
            active = fc != 0
            situation = (sit_val > 0) & ~np.isnan(sit_val)
            agree = active & situation & (fc > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "pooled slope of excess 5-day return (vs holding) on forecast, rising calm grid cases with forecast > 0"
    threshold = "confirm: t >= 2 with top-fifth check passing; reject: t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active, "agreeing bars": n_agree},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are long bars with a positive "
                           "20-day return (the plan's situation and side)."),
            "reading": "The situation is a positive raw smooth_rise value (20-day return sign), with the 20-day price return used where the raw value is missing; the regime is not part of this check.",
        }

    # ---------------- 2. Criterion ----------------
    rows = []
    for coin, wins in bars.items():
        grid_all = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").values.astype(float)
            ts = _to_dt(d["timestamp"])
            tr = d["regime_trend"].astype(str).values
            ag = d["regime_agitation"].astype(str).values
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_all.append(r)
                if tr[i] == "rising" and ag[i] == "calm" and np.isfinite(fc[i]) and fc[i] > 0:
                    day = ts.iloc[i]
                    day = day.floor("D") if pd.notna(day) else None
                    if day is None:
                        continue
                    coin_rows.append((coin, day, fc[i], r))
        if len(grid_all) == 0:
            continue
        hold = float(np.mean(grid_all))
        for (c, day, f, r) in coin_rows:
            rows.append({"coin": c, "day": day, "forecast": f, "excess": r - hold})

    cases = pd.DataFrame(rows, columns=["coin", "day", "forecast", "excess"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"grid cases with forecast above 0": n_cases, "distinct days": n_days}
    reading = ("Slope is OLS of excess on forecast with intercept, its t from standard errors clustered by day "
               "(each day's score contributions summed into one); the top fifth is the cases with forecast at or "
               "above the 80th percentile of the cases' forecasts; holding is the coin's mean 5-day return over its "
               "whole non-overlapping grid in all windows.")

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": (f"The minimum of {MIN_CASES} grid cases with forecast above 0 on at least {MIN_DAYS} "
                           f"distinct days is not reached ({n_cases} cases, {n_days} days)."),
            "reading": reading,
        }

    x = cases["forecast"].values.astype(float)
    y = cases["excess"].values.astype(float)
    X = np.column_stack([np.ones(n_cases), x])
    XtX = X.T @ X
    try:
        XtX_inv = np.linalg.inv(XtX)
        beta = XtX_inv @ (X.T @ y)
        u = y - X @ beta
        scores = X * u[:, None]
        sdf = pd.DataFrame(scores, columns=["a", "b"])
        sdf["day"] = cases["day"].values
        g = sdf.groupby("day")[["a", "b"]].sum().values
        G = g.shape[0]
        meat = g.T @ g
        corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - 2.0)) if G > 1 and n_cases > 2 else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        t = float(slope / se) if np.isfinite(se) and se > 0 else np.nan
    except np.linalg.LinAlgError:
        slope, t = np.nan, np.nan

    q80 = float(np.quantile(x, 0.8))
    top = x >= q80
    if top.sum() > 0 and (~top).sum() > 0:
        diff = float(y[top].mean() - y[~top].mean())
        sup_pass = bool(diff > 0)
    else:
        diff = None
        sup_pass = False

    if np.isfinite(t) and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the top fifth's mean excess return is above the other cases' (confirm)."
    elif np.isfinite(t) and t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: smoother rises are followed by weaker 5-day returns than holding (reject)."
    elif np.isfinite(t) and t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the top-fifth check fails (inconclusive)."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2 (inconclusive)."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": None if not np.isfinite(slope) else slope,
            "statistic": {"name": "t of slope, clustered by day",
                          "value": None if not np.isfinite(t) else t},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "top-fifth forecast mean excess minus other positive-forecast cases",
            "value": diff,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
