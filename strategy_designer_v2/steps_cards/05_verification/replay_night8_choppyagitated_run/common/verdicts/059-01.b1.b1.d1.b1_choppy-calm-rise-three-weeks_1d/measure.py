import json
import numpy as np
import pandas as pd

COMP_ID = "scaled_rise"
HORIZON = 21
PERIOD = 7
WINDOW = 30


def _parse_components(val):
    if isinstance(val, dict):
        return val
    if isinstance(val, str):
        try:
            d = json.loads(val)
            return d if isinstance(d, dict) else None
        except Exception:
            return None
    return None


def _raw_series(df):
    """Raw value of the config's component (last_history_value); NaN where not recorded."""
    flat = "debug_info.components.%s.last_history_value" % COMP_ID
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").reset_index(drop=True)
    out = np.full(len(df), np.nan)
    if "debug_info.components" in df.columns:
        for i, v in enumerate(df["debug_info.components"].values):
            d = _parse_components(v)
            if not d:
                continue
            c = d.get(COMP_ID)
            if isinstance(c, dict) and "last_history_value" in c:
                try:
                    out[i] = float(c["last_history_value"])
                except Exception:
                    pass
    return pd.Series(out)


def _recompute_raw(close):
    """7-bar return over the mean absolute overlapping 7-bar return of the last 30 bars, inside one window."""
    r7 = close / close.shift(PERIOD) - 1.0
    base = r7.abs().rolling(WINDOW, min_periods=WINDOW).mean()
    val = r7 / base
    val[base == 0] = np.nan
    return val


def _cluster_ols(y, x, groups):
    n = len(y)
    X = np.column_stack([np.ones(n), x])
    XtX_inv = np.linalg.inv(X.T @ X)
    beta = XtX_inv @ X.T @ y
    resid = y - X @ beta
    G = len(np.unique(groups))
    meat = np.zeros((2, 2))
    for g in np.unique(groups):
        m = groups == g
        s = X[m].T @ resid[m]
        meat += np.outer(s, s)
    k = 2
    corr = (G / (G - 1.0)) * ((n - 1.0) / (n - k)) if G > 1 and n > k else 1.0
    V = corr * XtX_inv @ meat @ XtX_inv
    se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
    t = beta[1] / se if se and np.isfinite(se) and se > 0 else np.nan
    return float(beta[1]), float(t)


def _cluster_mean_t(y, groups):
    n = len(y)
    m = y.mean()
    dev = y - m
    G = len(np.unique(groups))
    sums = pd.Series(dev).groupby(groups).sum().values
    var = (sums ** 2).sum() / (n ** 2)
    if G > 1:
        var *= G / (G - 1.0)
    se = np.sqrt(var)
    t = m / se if se > 0 else np.nan
    return float(m), float(t)


def measure(bars):
    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            d = df.reset_index(drop=True).copy()
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            raw = _raw_series(d)
            rec = _recompute_raw(close)
            raw = raw.where(raw.notna(), rec)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & (raw > 0) & (fc > 0)).sum())
            prepared[(coin, w)] = (d, close, fc)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "day-clustered t of the slope of 21-bar excess return (over normal drift) on forecast, grid cases with forecast > 0"
    threshold = "confirm: slope t >= 2 and mean excess > 0; reject: slope t <= -2 or mean excess t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": "Fewer than 90% of bars with a non-zero forecast are bars with a positive 7-day scaled rise and a long forecast, as the Fidelity's situation and side require.",
            "reading": "Situation taken as a positive raw scaled_rise value (recomputed from closes where not recorded) with a positive forecast; regime not checked.",
        }

    # ---------- 2. Criterion ----------
    # normal drift per coin: mean of non-overlapping 21-bar returns over all its windows
    drift_samples = {}
    grid_rows = []
    for (coin, w), (d, close, fc) in prepared.items():
        n = len(d)
        ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
        for p in range(0, n, HORIZON):
            if p + HORIZON >= n:
                continue
            c0, c1 = close.iloc[p], close.iloc[p + HORIZON]
            if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                continue
            r = c1 / c0 - 1.0
            drift_samples.setdefault(coin, []).append(r)
            f = fc.iloc[p]
            if np.isfinite(f) and f > 0 and pd.notna(ts.iloc[p]):
                grid_rows.append((coin, ts.iloc[p].strftime("%Y-%m-%d"), float(f), r))

    drift = {c: float(np.mean(v)) for c, v in drift_samples.items()}
    cases = pd.DataFrame(grid_rows, columns=["coin", "day", "forecast", "ret"])
    if len(cases):
        cases["excess"] = cases["ret"] - cases["coin"].map(drift)
        cases = cases.dropna(subset=["excess", "forecast"])

    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}
    reading = ("Cases are grid bars (positions 0, 21, 42, ... of each window) with forecast > 0 and a full 21-bar forward return in the window; "
               "normal drift is the coin's mean non-overlapping 21-bar return over all its windows; slope and mean t use day-clustered standard errors "
               "(cluster sums per calendar day, with the G/(G-1) correction); the plan's minimum of 30 cases over 20 days, if not reached, gives 'not observable'.")

    sit = {"agreement": None if agreement is None else float(agreement), "passed": True}

    if n_cases < 30 or n_days < 20:
        slope = slope_t = mean_ex = mean_t = None
        if n_cases >= 3 and n_days >= 2:
            groups = cases["day"].values
            slope, slope_t = _cluster_ols(cases["excess"].values.astype(float), cases["forecast"].values.astype(float), groups)
            mean_ex, mean_t = _cluster_mean_t(cases["excess"].values.astype(float), groups)
        return {
            "status": "not observable",
            "situation_check": sit,
            "main_measure": {"name": main_name, "value": slope_t,
                             "statistic": None if slope_t is None else {"name": "slope t (day-clustered)", "value": slope_t},
                             "threshold": threshold},
            "supporting_check": {"name": "mean 21-bar excess return of cases > 0", "value": mean_ex,
                                 "passed": None if mean_ex is None else bool(mean_ex > 0)},
            "counts": counts,
            "decided_by": "The plan's minimum of at least 30 cases over at least 20 distinct days is not reached (%d cases, %d days)." % (n_cases, n_days),
            "reading": reading,
        }

    groups = cases["day"].values
    y = cases["excess"].values.astype(float)
    x = cases["forecast"].values.astype(float)
    if np.nanstd(x) == 0:
        slope, slope_t = float("nan"), float("nan")
    else:
        slope, slope_t = _cluster_ols(y, x, groups)
    mean_ex, mean_t = _cluster_mean_t(y, groups)
    support_pass = bool(mean_ex > 0)

    if np.isfinite(slope_t) and slope_t <= -2:
        status = "rejected"
        decided = "Reject: the slope's t is -2 or less (%.2f)." % slope_t
    elif np.isfinite(mean_t) and mean_t <= -2:
        status = "rejected"
        decided = "Reject: the mean excess return of the cases has a t of -2 or less (%.2f), a giveback." % mean_t
    elif np.isfinite(slope_t) and slope_t >= 2 and support_pass:
        status = "confirmed"
        decided = "Confirm: the slope's t is 2 or more (%.2f) and the mean excess return of the cases is above 0." % slope_t
    else:
        status = "inconclusive"
        if np.isfinite(slope_t) and slope_t >= 2:
            decided = "Inconclusive: positive slope t (%.2f) but the mean excess return of the cases is 0 or below." % slope_t
        else:
            decided = "Inconclusive: the slope's t (%s) is between -2 and 2 and no giveback." % (
                "nan" if not np.isfinite(slope_t) else "%.2f" % slope_t)

    def _num(v):
        return None if v is None or not np.isfinite(v) else float(v)

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": {"name": main_name, "value": _num(slope_t),
                         "statistic": {"name": "slope t (day-clustered)", "value": _num(slope_t)},
                         "threshold": threshold},
        "supporting_check": {"name": "mean 21-bar excess return of cases > 0", "value": _num(mean_ex),
                             "passed": support_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
