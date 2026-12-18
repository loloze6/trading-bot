import numpy as np
import pandas as pd

H = 20
YCOL = "debug_info.components.yield_fall.last_history_value"
CCOL = "debug_info.components.coin_shortfall.last_history_value"


def _clustered_mean_t(x, groups):
    x = np.asarray(x, float)
    n = len(x)
    if n < 2:
        return None
    m = x.mean()
    dev = pd.Series(x - m).groupby(np.asarray(groups)).sum().values
    G = len(dev)
    if G < 2:
        return None
    var = (dev ** 2).sum() / n ** 2 * G / (G - 1)
    if not np.isfinite(var) or var <= 0:
        return None
    return float(m / np.sqrt(var))


def _clustered_slope(y, f, groups):
    y = np.asarray(y, float)
    f = np.asarray(f, float)
    n = len(y)
    if n < 3 or np.nanstd(f) == 0:
        return None, None
    X = np.column_stack([np.ones(n), f])
    XtX_inv = np.linalg.inv(X.T @ X)
    beta = XtX_inv @ X.T @ y
    u = y - X @ beta
    g = np.asarray(groups)
    meat = np.zeros((2, 2))
    G = 0
    for key in pd.unique(g):
        idx = g == key
        s = X[idx].T @ u[idx]
        meat += np.outer(s, s)
        G += 1
    if G < 2:
        return float(beta[1]), None
    V = XtX_inv @ meat @ XtX_inv * G / (G - 1)
    se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
    if not np.isfinite(se) or se == 0:
        return float(beta[1]), None
    return float(beta[1]), float(beta[1] / se)


def measure(bars):
    # ---------- pooled history of the 2-year yield's 20-bar change (same feed for every coin) ----------
    ych = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if "us_2y_yield" not in df.columns:
                continue
            d = df.reset_index(drop=True)
            ts = pd.to_datetime(d["timestamp"], utc=True)
            ch = pd.to_numeric(d["us_2y_yield"], errors="coerce").diff(H)
            ych.append(pd.DataFrame({"ts": ts, "ch": ch}))
    if ych:
        hist = pd.concat(ych).dropna().drop_duplicates("ts").sort_values("ts").reset_index(drop=True)
    else:
        hist = pd.DataFrame({"ts": pd.Series([], dtype="datetime64[ns, UTC]"), "ch": []})
    hist_ts = hist["ts"].values
    hist_ch = hist["ch"].values.astype(float)

    def pct_rank(ts, val):
        if not np.isfinite(val) or len(hist_ch) == 0:
            return np.nan
        k = np.searchsorted(hist_ts, np.datetime64(ts.tz_convert(None) if ts.tzinfo else ts), side="right") \
            if False else np.searchsorted(hist["ts"].values, pd.Timestamp(ts).to_datetime64(), side="right")
        past = hist_ch[:k]
        if len(past) < H:
            past = hist_ch  # too little history before the bar: use the record's whole history
        return float((past <= val).mean())

    # ---------- situation check and case collection ----------
    n_active = 0
    n_agree = 0
    coin_grid = {}
    for coin, wins in bars.items():
        rows = []
        for w, df in wins.items():
            d = df.reset_index(drop=True)
            ts = pd.to_datetime(d["timestamp"], utc=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            # raw yield change
            y_re = pd.to_numeric(d["us_2y_yield"], errors="coerce").diff(H) if "us_2y_yield" in d.columns \
                else pd.Series(np.nan, index=d.index)
            yraw = pd.to_numeric(d[YCOL], errors="coerce") if YCOL in d.columns else pd.Series(np.nan, index=d.index)
            yraw = yraw.where(yraw.notna(), y_re)
            c_re = close / close.shift(H) - 1
            craw = pd.to_numeric(d[CCOL], errors="coerce") if CCOL in d.columns else pd.Series(np.nan, index=d.index)
            craw = craw.where(craw.notna(), c_re)

            active = fc != 0
            for i in np.where(active.values)[0]:
                n_active += 1
                p = pct_rank(ts.iloc[i], yraw.iloc[i])
                ok = (np.isfinite(p) and p <= 0.1 and np.isfinite(craw.iloc[i]) and craw.iloc[i] <= 0
                      and fc.iloc[i] > 0)
                n_agree += int(bool(ok))

            # grid: positions 0, H, 2H ... with forward return inside the window
            for i in range(0, len(d), H):
                if i + H >= len(d):
                    break
                c0, c1 = close.iloc[i], close.iloc[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                rows.append({"day": ts.iloc[i].strftime("%Y-%m-%d"), "fwd": c1 / c0 - 1, "fc": float(fc.iloc[i])})
        coin_grid[coin] = pd.DataFrame(rows, columns=["day", "fwd", "fc"])

    agreement = float(n_agree / n_active) if n_active else None
    passed = bool(agreement is not None and agreement >= 0.9)
    main_name = "mean 20-bar excess return of forecast>0 grid cases over the coin's mean 20-bar return"
    thr = "confirm: mean > 0 with day-clustered t >= 2 and check passes; reject: mean < 0 with t <= -2"
    reading = ("The yield's 'own history' percentile is the expanding rank of the 20-bar change of the record's "
               "us_2y_yield (pooled across coins by timestamp, each change inside one window, whole record when under "
               "20 past values), the coin's mean 20-bar return is taken over all its non-overlapping grid cells, "
               "day-clustered t's use a G/(G-1) correction, and the plan's 'fewer cases is inconclusive' is reported "
               "as not observable per the workflow.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"cases": None, "distinct grid days": None},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are long bars where the 2-year yield's "
                           "20-day change is at or below its 10th percentile and the coin's 20-day return is <= 0"
                           if n_active else "The forecast is never non-zero, so the book never takes the plan's position."),
            "reading": reading,
        }

    # ---------- criterion ----------
    cases = []
    for coin, g in coin_grid.items():
        if g.empty:
            continue
        mu = g["fwd"].mean()
        c = g[g["fc"] > 0].copy()
        c["ex"] = c["fwd"] - mu
        c["coin"] = coin
        cases.append(c)
    cases = pd.concat(cases) if cases else pd.DataFrame(columns=["day", "fwd", "fc", "ex", "coin"])
    cases = cases.dropna(subset=["ex", "fc"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    mean_ex = float(cases["ex"].mean()) if n_cases else None
    t = _clustered_mean_t(cases["ex"].values, cases["day"].values) if n_cases else None
    slope, slope_t = (_clustered_slope(cases["ex"].values, cases["fc"].values, cases["day"].values)
                      if n_cases else (None, None))
    if slope is None:
        check_pass = None
    else:
        check_pass = not (slope < 0 and slope_t is not None and slope_t <= -2)

    counts = {"cases": n_cases, "distinct grid days": n_days}

    if n_cases < 30 or n_days < 15:
        status = "not observable"
        decided = (f"The plan's minimum of 30 cases over 15 distinct grid days is not reached "
                   f"({n_cases} cases, {n_days} days).")
    elif t is None:
        status = "inconclusive"
        decided = "The day-clustered t cannot be computed, so neither the confirm nor the reject rule is met."
    elif mean_ex < 0 and t <= -2:
        status = "rejected"
        decided = "The mean excess return is < 0 with t <= -2 (reject rule)."
    elif mean_ex > 0 and t >= 2:
        if check_pass is True:
            status = "confirmed"
            decided = "The mean excess return is > 0 with t >= 2 and the slope check passes (confirm rule)."
        else:
            status = "inconclusive"
            decided = "The mean excess return is confirm-level but the slope check fails (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (or the mean's sign disagrees with it): inconclusive rule."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": mean_ex,
                         "statistic": ({"name": "day-clustered t of the mean", "value": t} if t is not None else None),
                         "threshold": thr},
        "supporting_check": {"name": "slope of excess return on forecast not negative with day-clustered t <= -2",
                             "value": slope, "passed": check_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
