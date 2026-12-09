import numpy as np
import pandas as pd


def _to_utc(ts):
    s = pd.Series(ts)
    if pd.api.types.is_numeric_dtype(s):
        v = s.astype("float64")
        unit = "ms" if np.nanmax(np.abs(v.values)) > 1e11 else "s"
        return pd.to_datetime(v, unit=unit, utc=True)
    return pd.to_datetime(s, utc=True)


def measure(bars):
    H = 4
    RAW = "debug_info.components.wkday_vol.last_history_value"

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True).copy()
            ts = _to_utc(d["timestamp"]).reset_index(drop=True)
            day = ts.dt.tz_convert("UTC").dt.normalize()
            d["_day"] = day.dt.strftime("%Y-%m-%d")
            # last day of a calendar month: the coming bar (next day) is the 1st
            d["_month_end"] = ((day + pd.Timedelta(days=1)).dt.day == 1).values
            d["_close"] = pd.to_numeric(d["close"], errors="coerce")
            d["_fc"] = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            if RAW in d.columns:
                d["_raw"] = pd.to_numeric(d[RAW], errors="coerce")
            else:
                d["_raw"] = np.nan
            prepared.setdefault(coin, {})[w] = d

            active = d["_fc"] != 0
            # expected side: long; the raw volume ratio, where recorded, must be positive
            raw_ok = d["_raw"].isna() | (d["_raw"] > 0)
            agree = active & d["_month_end"] & (d["_fc"] > 0) & raw_ok
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.90)

    main_name = "slope t of excess 4-bar return on forecast, month-end cases, clustered by day"
    thr = "confirm: slope t >= 2 and forecast-weighted mean excess > 0; reject: slope t <= -2"
    reading_mm = ("Situation = bars whose UTC date is the last day of its calendar month (next day is the 1st), "
                  "expected side long; a bar agrees if forecast > 0 there and the raw volume ratio, where recorded, is positive.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on long side": int(n_agree)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long forecasts on a calendar "
                           "month's last day, as the Fidelity's situation and side require"
                           if n_active > 0 else "The record has no bar with a non-zero forecast."),
            "reading": reading_mm,
        }

    # ---------- 2. criterion ----------
    xs, ys, days = [], [], []
    for coin, wins in prepared.items():
        # coin's mean 4-bar return over all its windows, non-overlapping grid
        grid_rets = []
        for w, d in wins.items():
            c = d["_close"].values
            n = len(c)
            for i in range(0, n - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    grid_rets.append(c[i + H] / c[i] - 1.0)
        if len(grid_rets) == 0:
            continue
        mu = float(np.mean(grid_rets))
        for w, d in wins.items():
            c = d["_close"].values
            f = d["_fc"].values
            me = d["_month_end"].values
            dy = d["_day"].values
            n = len(c)
            for t in range(n):
                if not me[t] or not (f[t] > 0):
                    continue
                if t + H >= n:
                    continue
                if not (np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0):
                    continue
                xs.append(float(f[t]))
                ys.append(c[t + H] / c[t] - 1.0 - mu)
                days.append(dy[t])

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    days = np.asarray(days)
    n_cases = int(len(x))
    n_days = int(len(np.unique(days))) if n_cases else 0
    counts = {"distinct month-end days": n_days, "coin-cases": n_cases}

    reading = (reading_mm + " Cases are month-end bars with forecast > 0 and t+4 inside the window; the coin's mean "
               "4-bar return uses grid positions 0,4,8,... of each window pooled over all its windows; the slope is "
               "from OLS with an intercept and cluster-robust (CR1) standard errors by calendar day.")

    slope = None
    t_slope = None
    wmean = None
    if n_cases >= 3 and np.sum(x) > 0:
        wmean = float(np.sum(x * y) / np.sum(x))
        X = np.column_stack([np.ones(n_cases), x])
        XtX = X.T @ X
        if np.linalg.matrix_rank(XtX) == 2:
            XtX_inv = np.linalg.inv(XtX)
            beta = XtX_inv @ X.T @ y
            u = y - X @ beta
            meat = np.zeros((2, 2))
            ug = np.unique(days)
            for g in ug:
                m = days == g
                s = X[m].T @ u[m]
                meat += np.outer(s, s)
            G = len(ug)
            K = 2
            adj = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - K)) if G > 1 else 1.0
            V = adj * XtX_inv @ meat @ XtX_inv
            se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
            slope = float(beta[1])
            t_slope = float(slope / se) if np.isfinite(se) and se > 0 else None
    elif n_cases > 0 and np.sum(x) > 0:
        wmean = float(np.sum(x * y) / np.sum(x))

    sup_pass = None if wmean is None else bool(wmean > 0)
    main = {
        "name": main_name,
        "value": slope,
        "statistic": None if t_slope is None else {"name": "slope t (day-clustered)", "value": t_slope},
        "threshold": thr,
    }
    sup = {"name": "forecast-weighted mean excess 4-bar return", "value": wmean, "passed": sup_pass}

    if n_days < 60 or n_cases < 300:
        miss = []
        if n_days < 60:
            miss.append(f"{n_days} distinct month-end days (< 60)")
        if n_cases < 300:
            miss.append(f"{n_cases} coin-cases (< 300)")
        status = "not observable"
        decided = "The plan's minimum count is not reached: " + " and ".join(miss) + "."
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_slope >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the forecast-weighted mean excess return is above 0."
    elif t_slope <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the forecast-weighted mean excess return is 0 or below."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
