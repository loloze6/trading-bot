import json
import math

import numpy as np
import pandas as pd


def measure(bars):
    H = 20          # horizon of the plan's grid
    START = 5       # outcome measured from day 5 ...
    END = 20        # ... to day 20
    BASE_H = END - START  # 15-bar return used for the coin's mean
    COMP = "slip"
    FLAT_COL = "debug_info.components.%s.last_history_value" % COMP

    def _component_raw(df):
        """Raw slip value (last_history_value) per bar, NaN where not recorded."""
        n = len(df)
        if FLAT_COL in df.columns:
            return pd.to_numeric(df[FLAT_COL], errors="coerce").to_numpy(dtype=float)
        out = np.full(n, np.nan)
        if "debug_info.components" in df.columns:
            col = df["debug_info.components"].tolist()
            for i, v in enumerate(col):
                d = v
                if isinstance(d, str):
                    try:
                        d = json.loads(d)
                    except Exception:
                        d = None
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, str):
                        try:
                            c = json.loads(c)
                        except Exception:
                            c = None
                    if isinstance(c, dict):
                        val = c.get("last_history_value")
                        try:
                            out[i] = float(val)
                        except (TypeError, ValueError):
                            pass
        return out

    def _cluster_t(y, x, groups):
        """OLS y = a + b x; t of b with residual scores summed per day (cluster-robust, CR1)."""
        n = len(y)
        X = np.column_stack([np.ones(n), x])
        XtX = X.T @ X
        if np.linalg.matrix_rank(XtX) < 2:
            return None, None
        XtX_inv = np.linalg.inv(XtX)
        beta = XtX_inv @ (X.T @ y)
        e = y - X @ beta
        uniq = pd.unique(groups)
        G = len(uniq)
        meat = np.zeros((2, 2))
        gser = pd.Series(np.arange(n)).groupby(groups)
        for _, idx in gser:
            ii = idx.to_numpy()
            s = X[ii].T @ e[ii]
            meat += np.outer(s, s)
        if G < 2 or n <= 2:
            return float(beta[1]), None
        corr = (G / (G - 1.0)) * ((n - 1.0) / (n - 2.0))
        V = corr * (XtX_inv @ meat @ XtX_inv)
        var_b = V[1, 1]
        if not np.isfinite(var_b) or var_b <= 0:
            return float(beta[1]), None
        return float(beta[1]), float(beta[1] / math.sqrt(var_b))

    # ---------------- 1. situation check ----------------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            close = pd.to_numeric(df["close"], errors="coerce")
            raw = _component_raw(df)
            # fallback where not recorded: close below its highest close of the past 20 bars (current included)
            hi20 = close.rolling(20, min_periods=1).max().to_numpy(dtype=float)
            cl = close.to_numpy(dtype=float)
            for i in range(len(df)):
                f = fc[i]
                if not np.isfinite(f) or f == 0:
                    continue
                n_active += 1
                r = raw[i]
                if np.isfinite(r):
                    in_sit = r < 0
                else:
                    in_sit = np.isfinite(cl[i]) and np.isfinite(hi20[i]) and cl[i] < hi20[i]
                if in_sit and f < 0:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "slope of the day-5-to-20 excess return on the forecast (20-bar grid, rising calm bars)"
    threshold_words = "slope > 0 with t >= 2 confirms (with the supporting check); slope < 0 with t <= -2 rejects"
    reading = ("Situation = raw slip value below 0 (close below its 20-day closing high, recomputed from closes "
               "where not recorded) with a negative forecast; the coin's mean 15-bar return is taken on a "
               "non-overlapping 15-bar grid of all its windows; the regression includes an intercept and every "
               "rising-calm grid bar (forecast 0 included), with a day-clustered (CR1) t; the 'third' is the "
               "floor(n/3) cases with the lowest forecast; the plan's minimum of 40 cases on 20 days gives "
               "'not observable' when not reached.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_words},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in the situation on the short side": int(n_agree)},
            "decided_by": ("No active bars in the record." if n_active == 0 else
                           "Fewer than 90 % of the bars with a non-zero forecast are short bars with the close "
                           "below its 20-day closing high, as the Fidelity's situation and short side require."),
            "reading": reading,
        }

    # ---------------- 2. criterion ----------------
    # coin's mean 15-bar return over all its windows (non-overlapping grid)
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            cl = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for t in range(0, len(cl) - BASE_H, BASE_H):
                a, b = cl[t], cl[t + BASE_H]
                if np.isfinite(a) and np.isfinite(b) and a > 0:
                    rets.append(b / a - 1.0)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    ys, xs, days = [], [], []
    for coin, wins in bars.items():
        m = coin_mean.get(coin, np.nan)
        if not np.isfinite(m):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            cl = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            trend = df["regime_trend"].astype(str).str.lower().to_numpy()
            agit = df["regime_agitation"].astype(str).str.lower().to_numpy()
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            for t in range(0, n, H):
                if t + END >= n:
                    continue
                if trend[t] != "rising" or agit[t] != "calm":
                    continue
                a, b, f = cl[t + START], cl[t + END], fc[t]
                if not (np.isfinite(a) and np.isfinite(b) and np.isfinite(f)) or a <= 0:
                    continue
                if pd.isna(ts.iloc[t]):
                    continue
                ys.append(b / a - 1.0 - m)
                xs.append(f)
                days.append(ts.iloc[t].strftime("%Y-%m-%d"))

    y = np.array(ys, dtype=float)
    x = np.array(xs, dtype=float)
    days = np.array(days)
    n_cases = int(len(y))
    n_days = int(len(pd.unique(days))) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    if n_cases < 40 or n_days < 20:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_words},
            "supporting_check": None,
            "counts": counts,
            "decided_by": ("The plan's minimum of 40 cases on at least 20 distinct days is not reached "
                           "(%d cases on %d days)." % (n_cases, n_days)),
            "reading": reading,
        }

    slope, tval = _cluster_t(y, x, days)

    order = np.argsort(x, kind="mergesort")
    k = max(1, n_cases // 3)
    low_third = y[order[:k]]
    sup_val = float(np.mean(low_third))
    sup_pass = bool(sup_val < 0)
    supporting = {"name": "mean excess return (days 5-20) on the third with the most negative forecast",
                  "value": sup_val, "passed": sup_pass}

    if slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope's t cannot be computed (no spread in the forecast), so it is not beyond +-2: inconclusive."
    elif slope > 0 and tval >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope is positive with t >= 2 and the deepest-slip third has a negative mean excess return: confirm."
        else:
            status = "inconclusive"
            decided = "A confirming slope (positive, t >= 2) whose supporting check fails: inconclusive."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2 (deeper slips followed by better days 5 to 20): reject."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2: inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if tval is None else {"name": "OLS slope t, cases of the same day summed (clustered)",
                                                    "value": tval},
            "threshold": threshold_words,
        },
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
