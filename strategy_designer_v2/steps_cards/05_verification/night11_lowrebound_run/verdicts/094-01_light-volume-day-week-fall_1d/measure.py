import numpy as np
import pandas as pd

RAW = "debug_info.components.light_volume.last_history_value"
H = 7


def _raw_values(df):
    """Raw log volume ratio: the recorded value, or recomputed from volume inside the window where missing."""
    vol = df["volume"].astype(float)
    prior = vol.shift(1).rolling(30, min_periods=30).mean()
    with np.errstate(divide="ignore", invalid="ignore"):
        recomputed = np.log(vol / prior)
    recomputed = recomputed.replace([np.inf, -np.inf], np.nan)
    if RAW in df.columns:
        raw = pd.to_numeric(df[RAW], errors="coerce")
        return raw.where(raw.notna(), recomputed)
    return recomputed


def _cluster_slope(x, y, groups):
    """Pooled OLS y = a + b x, with standard errors clustered by day."""
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    X = np.column_stack([np.ones_like(x), x])
    n, k = X.shape
    XtX_inv = np.linalg.pinv(X.T @ X)
    beta = XtX_inv @ X.T @ y
    u = y - X @ beta
    meat = np.zeros((k, k))
    g_codes, g_idx = np.unique(groups, return_inverse=True)
    G = len(g_codes)
    for g in range(G):
        m = g_idx == g
        s = X[m].T @ u[m]
        meat += np.outer(s, s)
    corr = (G / (G - 1.0)) * ((n - 1.0) / (n - k)) if G > 1 and n > k else 1.0
    V = corr * XtX_inv @ meat @ XtX_inv
    se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
    b = float(beta[1])
    t = b / se if se and np.isfinite(se) and se > 0 else np.nan
    return b, t


def _cluster_mean_t(vals, groups):
    """Mean, and its t with the deviations summed per day."""
    vals = np.asarray(vals, float)
    n = len(vals)
    mean = float(vals.mean())
    dev = pd.Series(vals - mean).groupby(np.asarray(groups)).sum().values
    G = len(dev)
    if G < 2:
        return mean, np.nan
    var = (G / (G - 1.0)) * np.sum(dev ** 2) / n ** 2
    se = float(np.sqrt(var))
    t = mean / se if se > 0 else np.nan
    return mean, t


def _f(v):
    if v is None:
        return None
    v = float(v)
    return v if np.isfinite(v) else None


def measure(bars):
    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin in sorted(bars):
        for w in sorted(bars[coin]):
            df = bars[coin][w].reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _raw_values(df)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & (raw < 0) & (fc < 0)).sum())

    agreement = n_agree / n_active if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90
    main_name = "pooled slope of 7-bar excess return over holding on the forecast, grid cases with forecast < 0"
    main_thr = ("confirm: slope > 0 with t >= 2 (day-clustered); "
                "reject: slope < 0 with t <= -2, or mean excess > 0 with t >= 2")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": _f(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"grid cases": 0, "distinct days": 0, "active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a nonzero forecast are short bars on days lighter "
                           "than their prior 30-day mean volume (raw log ratio < 0), as the Fidelity's "
                           "situation and short side require."),
            "reading": ("Situation = raw log volume ratio (last_history_value, recomputed from volume where "
                        "missing) below 0, expected side short."),
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin in sorted(bars):
        all_rets = []
        coin_cases = []
        for w in sorted(bars[coin]):
            df = bars[coin][w].reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] < 0:
                    coin_cases.append((r, float(fc[i]), ts.iloc[i].floor("D")))
        if not all_rets:
            continue
        drift = float(np.mean(all_rets))
        for r, f, d in coin_cases:
            rows.append({"coin": coin, "excess": r - drift, "forecast": f, "day": d})

    cases = pd.DataFrame(rows, columns=["coin", "excess", "forecast", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"grid cases": n_cases, "distinct days": n_days}
    reading = ("Grid cells are the bars at positions 0, 7, 14, ... of each window with a full 7-bar forward "
               "return inside it; the holding mean is each coin's mean over all such cells in all windows; "
               "the slope's t uses a day-clustered sandwich error (CR1), the mean's t the deviations summed "
               "per day; the plan's minimum of 100 cases on 60 days gives 'not observable' when not reached, "
               "as the workflow requires.")

    if n_cases < 100 or n_days < 60:
        return {
            "status": "not observable",
            "situation_check": {"agreement": _f(agreement), "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": {"name": "mean 7-bar excess return of the cases, t <= -2",
                                 "value": None, "passed": None},
            "counts": counts,
            "decided_by": (f"The minimum of 100 grid cases on at least 60 distinct days is not reached "
                           f"({n_cases} cases on {n_days} days)."),
            "reading": reading,
        }

    groups = cases["day"].astype("int64").values
    slope, slope_t = _cluster_slope(cases["forecast"].values, cases["excess"].values, groups)
    mean_ex, mean_t = _cluster_mean_t(cases["excess"].values, groups)

    support_pass = bool(np.isfinite(mean_t) and mean_ex < 0 and mean_t <= -2)
    slope_conf = bool(np.isfinite(slope_t) and slope > 0 and slope_t >= 2)
    slope_rej = bool(np.isfinite(slope_t) and slope < 0 and slope_t <= -2)
    mean_rej = bool(np.isfinite(mean_t) and mean_ex > 0 and mean_t >= 2)

    if slope_rej or mean_rej:
        status = "rejected"
        if slope_rej:
            decided = f"Reject: the slope is negative with t = {slope_t:.2f} <= -2."
        else:
            decided = f"Reject: the mean excess return of the cases is positive with t = {mean_t:.2f} >= 2."
    elif slope_conf and support_pass:
        status = "confirmed"
        decided = (f"Confirm: the slope is positive with t = {slope_t:.2f} >= 2 and the mean excess return "
                   f"is negative with t = {mean_t:.2f} <= -2.")
    else:
        status = "inconclusive"
        if slope_conf:
            decided = (f"Inconclusive: the slope is significant (t = {slope_t:.2f}) but the mean excess return "
                       f"is not a significant fall (t = {mean_t:.2f}).")
        else:
            decided = (f"Inconclusive: neither the confirm nor the reject rule is met "
                       f"(slope t = {slope_t:.2f}, mean t = {mean_t:.2f}).")

    return {
        "status": status,
        "situation_check": {"agreement": _f(agreement), "passed": True},
        "main_measure": {"name": main_name, "value": _f(slope),
                         "statistic": {"name": "day-clustered OLS slope t", "value": _f(slope_t)},
                         "threshold": main_thr},
        "supporting_check": {"name": "mean 7-bar excess return of the cases, t <= -2 (day-clustered)",
                             "value": _f(mean_ex), "passed": support_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
