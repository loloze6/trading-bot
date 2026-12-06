import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "range_in_std"
    H = 10
    MIN_CASES = 60
    MIN_DOWN = 20

    def _comp_series(df, comp, field):
        flat = f"debug_info.components.{comp}.{field}"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").reset_index(drop=True)
        out = []
        col = df["debug_info.components"] if "debug_info.components" in df.columns else pd.Series([None] * len(df))
        for v in col:
            val = np.nan
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(comp)
                if isinstance(c, str):
                    try:
                        c = json.loads(c)
                    except Exception:
                        c = None
                if isinstance(c, dict) and c.get(field) is not None:
                    try:
                        val = float(c.get(field))
                    except Exception:
                        val = np.nan
            out.append(val)
        return pd.Series(out, dtype=float)

    def _ols_slope(x, y):
        x = np.asarray(x, float)
        y = np.asarray(y, float)
        if len(x) < 3 or np.nanstd(x) == 0:
            return None
        xm = x - x.mean()
        return float(np.sum(xm * (y - y.mean())) / np.sum(xm ** 2))

    def _cluster_t(x, y, g):
        x = np.asarray(x, float)
        y = np.asarray(y, float)
        n = len(x)
        if n < 3 or np.std(x) == 0:
            return None, None
        X = np.column_stack([np.ones(n), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        e = y - X @ beta
        groups = pd.Series(np.arange(n)).groupby(pd.Series(g).values).indices
        G = len(groups)
        if G < 2:
            return float(beta[1]), None
        meat = np.zeros((2, 2))
        for idx in groups.values():
            s = X[idx].T @ e[idx]
            meat += np.outer(s, s)
        k = 2
        corr = (G / (G - 1.0)) * ((n - 1.0) / (n - k))
        V = corr * XtX_inv @ meat @ XtX_inv
        se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
        if not np.isfinite(se) or se == 0:
            return float(beta[1]), None
        return float(beta[1]), float(beta[1] / se)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        prepared[coin] = {}
        for w, df0 in wins.items():
            df = df0.sort_values("timestamp").reset_index(drop=True).copy()
            df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            raw = _comp_series(df, COMP, "last_history_value")
            post = _comp_series(df, COMP, "post_pipeline_value")
            cmap = pd.Series(close.values, index=df["timestamp"])
            cmap = cmap[~cmap.index.duplicated()]
            prior20 = cmap.reindex(df["timestamp"] - pd.Timedelta(days=20)).values
            prepared[coin][w] = (df, close, fc, raw, post)
            for i in range(len(df)):
                if fc.iloc[i] == 0:
                    continue
                p = prior20[i]
                if not np.isfinite(p):
                    continue  # close 20 days earlier not in this window: cannot be checked
                n_active += 1
                rv = raw.iloc[i]
                in_sit = (close.iloc[i] > p) and (np.isfinite(rv) and rv > 0)
                if in_sit and fc.iloc[i] > 0:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else agreement >= 0.9

    reading = ("Situation checked as close above the close 20 days earlier (same window, by timestamp; bars without it "
               "left out) with a positive raw range_in_std and a positive forecast; the 10-bar grid starts at each "
               "window's first row; the coin's mean 10-bar return is taken on that grid over all its windows; the slope "
               "t is OLS with intercept and standard errors clustered by UTC day (CR1 correction); a down day is a close "
               "below the previous row's close in the same window; every stated minimum count (60 cases, 20 down-day "
               "cases) gates the status to 'not observable' when not reached.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active)},
            "decided_by": ("Fewer than 90% of the active bars are long bars with the close above the close 20 days "
                           "earlier and a positive range-to-std value, as the Fidelity's situation requires."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in prepared.items():
        all_rets = []
        cand = []
        for w, (df, close, fc, raw, post) in wins.items():
            n = len(df)
            c = close.values
            for t in range(0, n, H):
                if t + H >= n:
                    continue
                if not (np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0):
                    continue
                r = c[t + H] / c[t] - 1.0
                all_rets.append(r)
                if fc.iloc[t] > 0:
                    down = None
                    if t >= 1 and np.isfinite(c[t - 1]):
                        down = bool(c[t] < c[t - 1])
                    cand.append((r, post.iloc[t], df["timestamp"].iloc[t].strftime("%Y-%m-%d"), down))
        if not all_rets:
            continue
        mu = float(np.mean(all_rets))
        for r, x, day, down in cand:
            if np.isfinite(x):
                rows.append({"ex": r - mu, "x": float(x), "day": day, "down": down})

    data = pd.DataFrame(rows, columns=["ex", "x", "day", "down"])
    n_cases = int(len(data))
    n_days = int(data["day"].nunique()) if n_cases else 0
    dd = data[data["down"] == True] if n_cases else data
    n_down = int(len(dd))

    slope, t = (None, None)
    if n_cases >= 3:
        slope, t = _cluster_t(data["x"].values, data["ex"].values, data["day"].values)
    down_slope = _ols_slope(dd["x"].values, dd["ex"].values) if n_down >= 3 else None
    sup_pass = (down_slope is not None and down_slope > 0)

    counts = {"cases": n_cases, "down-day cases": n_down, "days": n_days}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Fewer than 60 cases ({n_cases}): the plan's minimum count of cases is not reached."
    elif n_down < MIN_DOWN:
        status = "not observable"
        decided = f"Fewer than 20 down-day cases ({n_down}): the plan's minimum down-day count is not reached."
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "Slope t >= 2 with at least 60 cases, and the down-day slope above 0 with at least 20 down-day cases."
    elif t >= 2:
        status = "inconclusive"
        decided = "Slope t >= 2 but the down-day slope is at or below 0: inconclusive by the plan."
    elif t <= -2:
        status = "rejected"
        decided = "Slope t <= -2 with at least 60 cases."
    else:
        status = "inconclusive"
        decided = "Slope t between -2 and 2 with enough cases: inconclusive by the plan."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": {
            "name": "slope of 10-bar excess return on range_in_std forecast, day-clustered",
            "value": None if slope is None else float(slope),
            "statistic": None if t is None else {"name": "slope t (clustered by day)", "value": float(t)},
            "threshold": "confirm if t >= 2 (>= 60 cases, down-day slope > 0 with >= 20 down-day cases); reject if t <= -2",
        },
        "supporting_check": {
            "name": "down-day slope positive",
            "value": None if down_slope is None else float(down_slope),
            "passed": bool(sup_pass) if down_slope is not None else (False if n_down >= MIN_DOWN else None),
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
