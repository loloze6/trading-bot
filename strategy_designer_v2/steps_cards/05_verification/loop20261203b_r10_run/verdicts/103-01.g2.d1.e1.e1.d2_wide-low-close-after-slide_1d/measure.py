import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.wide_low_day.last_history_value"
    H = 2

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    case_rows = []  # (coin, day, forecast, ret)
    coin_grid_rets = {}

    for coin, wins in bars.items():
        grid_all = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy(float)
            high = pd.to_numeric(d["high"], errors="coerce").to_numpy(float)
            low = pd.to_numeric(d["low"], errors="coerce").to_numpy(float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").to_numpy(float)
            n = len(d)
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce").to_numpy(float)
            else:
                raw = np.full(n, np.nan)
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            days = ts.dt.strftime("%Y-%m-%d").to_numpy()

            # 10-day return, inside the window only
            fall10 = np.full(n, np.nan)
            if n > 10:
                fall10[10:] = close[10:] / close[:-10] - 1.0
            # fallback recomputation of the component where it is not recorded
            rng = high - low
            mean_rng = pd.Series(rng).shift(1).rolling(20, min_periods=20).mean().to_numpy()
            with np.errstate(divide="ignore", invalid="ignore"):
                raw_re = (high - close) / mean_rng
            raw_use = np.where(np.isnan(raw), raw_re, raw)

            for i in range(n):
                if np.isnan(fc[i]) or fc[i] == 0:
                    continue
                if np.isnan(fall10[i]):
                    continue  # 10-day return not computable inside the window: left out
                n_active += 1
                ok = (fall10[i] < 0) and (not np.isnan(raw_use[i])) and (raw_use[i] > 0) and (fc[i] > 0)
                if ok:
                    n_agree += 1

            # ---------- grid for the criterion ----------
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                r = close[i + H] / close[i] - 1.0
                if not np.isfinite(r):
                    continue
                grid_all.append(r)
                if np.isfinite(fc[i]) and fc[i] > 0:
                    coin_cases.append((days[i], fc[i], r))
        coin_grid_rets[coin] = grid_all
        mu = float(np.mean(grid_all)) if len(grid_all) else np.nan
        for (day, f, r) in coin_cases:
            if np.isfinite(mu):
                case_rows.append((coin, day, f, r - mu))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    reading = ("Situation bars are those with a 10-day close return below 0 (bars whose t-10 lies outside the window are left out) "
               "and a positive recorded wide_low_day raw value (recomputed from prices where not recorded), on the long side; "
               "the coin's mean 2-day return is taken over all its non-overlapping grid bars of all windows; the slope's t uses "
               "OLS with an intercept and day-clustered (cases of one day summed, CR1) standard errors; and the plan's "
               "'fewer than 30 cases / 20 days' rule is reported as 'not observable' per the workflow.")

    main_name = "t of the slope of 2-day excess return on forecast (day-clustered)"
    thr = "confirm if t >= 2 with forecast-weighted mean excess > 0; reject if t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "situation bars on the long side": int(n_agree)},
            "decided_by": ("Fewer than 90 % of the active bars (forecast not 0) are bars with a 10-day fall and a close below "
                           "the day's high on the long side, as the Fidelity's situation requires."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    cdf = pd.DataFrame(case_rows, columns=["coin", "day", "f", "ex"]).dropna()
    n_cases = int(len(cdf))
    n_days = int(cdf["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    slope = None
    tval = None
    wmean = None
    if n_cases >= 3 and n_days >= 2:
        f = cdf["f"].to_numpy(float)
        y = cdf["ex"].to_numpy(float)
        X = np.column_stack([np.ones(n_cases), f])
        XtX = X.T @ X
        try:
            XtX_inv = np.linalg.inv(XtX)
            beta = XtX_inv @ X.T @ y
            e = y - X @ beta
            meat = np.zeros((2, 2))
            for _, idx in cdf.groupby("day").indices.items():
                s = X[idx].T @ e[idx]
                meat += np.outer(s, s)
            G = n_days
            k = 2
            corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - k)) if n_cases > k else 1.0
            V = corr * XtX_inv @ meat @ XtX_inv
            se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
            slope = float(beta[1])
            tval = float(slope / se) if np.isfinite(se) and se > 0 else None
        except np.linalg.LinAlgError:
            slope, tval = None, None
    if n_cases > 0 and cdf["f"].sum() > 0:
        wmean = float((cdf["f"] * cdf["ex"]).sum() / cdf["f"].sum())

    sup_pass = None if wmean is None else bool(wmean > 0)

    if n_cases < 30 or n_days < 20:
        status = "not observable"
        decided_by = (f"The plan's minimum of 30 cases on 20 distinct days is not reached "
                      f"({n_cases} cases on {n_days} days).")
    elif tval is None:
        status = "inconclusive"
        decided_by = "The slope's t could not be computed (no variation in the forecast), so neither rule is met."
    elif tval >= 2 and sup_pass:
        status = "confirmed"
        decided_by = "The slope's t is 2 or more and the forecast-weighted mean excess return is above 0."
    elif tval <= -2:
        status = "rejected"
        decided_by = "The slope's t is -2 or less."
    elif tval >= 2:
        status = "inconclusive"
        decided_by = "The slope's t is 2 or more but the forecast-weighted mean excess return is at or below 0."
    else:
        status = "inconclusive"
        decided_by = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": passed},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if tval is None else {"name": "slope t, day-clustered", "value": tval},
            "threshold": thr,
        },
        "supporting_check": {
            "name": "forecast-weighted mean 2-day excess return > 0",
            "value": wmean,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
