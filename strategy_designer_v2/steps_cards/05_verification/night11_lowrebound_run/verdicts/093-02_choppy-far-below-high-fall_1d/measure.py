import numpy as np
import pandas as pd
from scipy import stats

COMP = "debug_info.components.dist_high"
RAW = COMP + ".last_history_value"
POST = COMP + ".post_pipeline_value"
H = 5
STRATEGY_REGIME = "unknown"   # the config's only regime with a strategy: the choppy profile


def _cluster_slope_t(x, y, groups):
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    n = len(x)
    X = np.column_stack([np.ones(n), x])
    XtX_inv = np.linalg.inv(X.T @ X)
    beta = XtX_inv @ X.T @ y
    resid = y - X @ beta
    g = pd.Series(range(n)).groupby(pd.Series(groups).values).apply(list)
    meat = np.zeros((2, 2))
    for idx in g:
        s = (X[idx] * resid[idx][:, None]).sum(axis=0)
        meat += np.outer(s, s)
    G = len(g)
    k = 2
    corr = (G / (G - 1.0)) * ((n - 1.0) / (n - k)) if G > 1 and n > k else 1.0
    V = corr * XtX_inv @ meat @ XtX_inv
    se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
    slope = float(beta[1])
    t = slope / se if se and np.isfinite(se) and se > 0 else np.nan
    return slope, t


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = df["close"].astype(float)
            if RAW in df.columns:
                dist = pd.to_numeric(df[RAW], errors="coerce")
            else:
                dist = pd.Series(np.nan, index=df.index)
            # where the raw value is not recorded, recompute it from the prices (30 closes, today included)
            roll = close.rolling(30, min_periods=30).max()
            dist_px = (close / roll - 1.0) * 100.0
            dist = dist.where(dist.notna(), dist_px)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            active = fc != 0
            regime = df["regime"].astype(str) if "regime" in df.columns else pd.Series("", index=df.index)
            situ = (dist < 0) & (regime == STRATEGY_REGIME)
            agree = active & situ & (fc < 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "slope of drift-removed 5-day forward return on the dist_high forecast"
    threshold = "confirm: slope > 0 with t >= 2 and supporting difference negative; reject: slope < 0 with t <= -2"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"grid cases": 0, "distinct days": 0, "active bars": n_active},
            "decided_by": ("fewer than 90% of the bars with a non-zero forecast are short bars with the close below "
                           "its 30-day closing high in the choppy (strategy) regime"
                           if n_active > 0 else "no bar carries a non-zero forecast"),
            "reading": "the choppy profile is read as the config's strategy regime 'unknown' in the regime column.",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_all = []
        coin_rows = []
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            post = pd.to_numeric(df[POST], errors="coerce") if POST in df.columns else pd.Series(np.nan, index=df.index)
            for i in range(0, len(df), H):
                if i + H >= len(df):
                    break
                r = close[i + H] / close[i] - 1.0
                if not np.isfinite(r):
                    continue
                coin_all.append(r)
                f = post.iloc[i]
                if pd.notna(f):
                    coin_rows.append((coin, ts.iloc[i].floor("D"), float(f), r))
        drift = float(np.mean(coin_all)) if coin_all else np.nan
        for (c, d, f, r) in coin_rows:
            rows.append({"coin": c, "day": d, "f": f, "y": r - drift})

    cases = pd.DataFrame(rows, columns=["coin", "day", "f", "y"]).dropna()
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"grid cases": n_cases, "distinct days": n_days}
    reading = ("choppy profile read as the config's strategy regime 'unknown'; drift is the coin's mean 5-bar return over "
               "all grid cells of all its windows; the slope t uses day-clustered (CR1) standard errors; the thirds are "
               "the n//3 cases with the lowest forecast and the n//3 with the highest (nearest 0), ties kept in record order.")

    if n_cases < 200 or n_days < 100:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "the plan's minimum of 200 grid cases on at least 100 distinct days is not reached",
            "reading": reading,
        }

    slope, t = _cluster_slope_t(cases["f"].values, cases["y"].values, cases["day"].values)

    order = cases.sort_values("f", kind="mergesort").reset_index(drop=True)
    k = n_cases // 3
    low = order["y"].iloc[:k].values      # most negative forecast
    near0 = order["y"].iloc[n_cases - k:].values  # nearest 0
    diff = float(np.mean(low) - np.mean(near0)) if k > 0 else np.nan
    if k >= 2:
        wt = stats.ttest_ind(low, near0, equal_var=False).statistic
        wt = float(wt) if np.isfinite(wt) else np.nan
    else:
        wt = np.nan
    sup_pass = bool(np.isfinite(wt) and wt < 0 and diff < 0)

    if np.isfinite(t) and slope > 0 and t >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "the slope is positive with t >= 2 and the deepest third's drift-removed return is below the nearest-0 third's"
        else:
            status = "inconclusive"
            decided = "the slope is positive with t >= 2 but the supporting check's difference is not negative"
    elif np.isfinite(t) and slope < 0 and t <= -2:
        status = "rejected"
        decided = "the slope is negative with t <= -2: a deeper distance is followed by a rebound beyond drift"
    else:
        status = "inconclusive"
        decided = "the slope's t lies between -2 and 2"

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name,
                         "value": float(slope) if np.isfinite(slope) else None,
                         "statistic": {"name": "slope t, day-clustered", "value": float(t) if np.isfinite(t) else None},
                         "threshold": threshold},
        "supporting_check": {"name": "most-negative third minus nearest-0 third, drift-removed 5-day return (Welch t)",
                             "value": float(wt) if np.isfinite(wt) else None,
                             "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
