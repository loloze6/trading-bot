import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "scaled_fall"

    def _parse_comp(cell):
        if cell is None or (isinstance(cell, float) and np.isnan(cell)):
            return np.nan
        d = cell
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(COMP)
        if isinstance(c, dict):
            v = c.get("last_history_value")
            try:
                return float(v) if v is not None else np.nan
            except Exception:
                return np.nan
        return np.nan

    def _raw_values(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        if "debug_info.components" in df.columns:
            return np.array([_parse_comp(c) for c in df["debug_info.components"]], dtype=float)
        return np.full(len(df), np.nan)

    # ---------- pass 1: per coin mean daily return over all windows ----------
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) < 2:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            r = c[1:] / c[:-1] - 1.0
            rets.append(r[np.isfinite(r)])
        allr = np.concatenate(rets) if rets else np.array([])
        coin_mean[coin] = float(np.mean(allr)) if len(allr) else np.nan

    # ---------- pass 2: situation check and cases ----------
    n_active = 0
    n_agree = 0
    xs, ys, days = [], [], []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_values(df)
            # day's return inside the window (fallback when the raw value is not recorded)
            day_ret = np.full(len(df), np.nan)
            if len(df) > 1:
                day_ret[1:] = close[1:] / close[:-1] - 1.0
            fall_raw = np.where(np.isfinite(raw), raw < 0, np.where(np.isfinite(day_ret), day_ret < 0, False))
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & fall_raw & (fc > 0)).sum())

            # next-bar return within the window
            nxt = np.full(len(df), np.nan)
            if len(df) > 1:
                nxt[:-1] = close[1:] / close[:-1] - 1.0
            ts = pd.to_datetime(df["timestamp"], utc=True).dt.floor("D")
            mu = coin_mean.get(coin, np.nan)
            sel = np.isfinite(fc) & (fc > 0) & np.isfinite(nxt) & np.isfinite(mu)
            for i in np.where(sel)[0]:
                xs.append(float(fc[i]))
                ys.append(float(nxt[i] - mu))
                days.append(ts.iloc[i])

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.90)

    main_name = "slope of excess next-bar return on the forecast (forecast > 0 bars)"
    thr = "slope t >= 2 (with forecast-weighted mean excess > 0) confirms; t <= -2 rejects; at least 30 cases"
    reading = ("Situation check: an active bar agrees when it is long (forecast > 0) and the component's raw value "
               "(the day's scaled return) is below 0, using the day's close-to-close return where the raw value is "
               "missing; the slope is an OLS of the excess return on the forecast with an intercept, its t from "
               "standard errors clustered by UTC day (scores summed per day, G/(G-1) correction); cases are bars "
               "with forecast > 0 and a next close in the same window.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"cases (bars with a forecast above 0)": int(len(xs))},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are one-day falls taken long, "
                           "as the Fidelity's situation (a fall, long) requires."),
            "reading": reading,
        }

    n = len(xs)
    x = np.array(xs, dtype=float)
    y = np.array(ys, dtype=float)
    n_days = int(len(set(days))) if n else 0
    counts = {"cases (bars with a forecast above 0)": int(n), "days": n_days}

    slope = None
    t = None
    wmean = None
    if n >= 3 and np.var(x) > 0:
        X = np.column_stack([np.ones(n), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ (X.T @ y)
        e = y - X @ beta
        dser = pd.Series(days)
        codes, _ = pd.factorize(dser)
        G = int(codes.max()) + 1
        scores = X * e[:, None]
        S = np.zeros((G, 2))
        np.add.at(S, codes, scores)
        meat = S.T @ S
        V = XtX_inv @ meat @ XtX_inv
        if G > 1:
            V = V * (G / (G - 1.0))
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        t = float(slope / se) if np.isfinite(se) and se > 0 else None
    if n > 0 and x.sum() > 0:
        wmean = float(np.sum(y * x) / np.sum(x))

    sup_pass = None if wmean is None else bool(wmean > 0)
    supporting = {"name": "forecast-weighted mean excess next-bar return", "value": wmean, "passed": sup_pass}
    stat = {"name": "slope t (day-clustered)", "value": t} if t is not None else None

    if n < 30:
        status = "not observable"
        decided = "Fewer than 30 cases (bars with a forecast above 0): the plan's minimum count is not reached."
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the forecast-weighted mean excess return is above 0, with at least 30 cases."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less, with at least 30 cases."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the forecast-weighted mean excess return is 0 or less."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": {"name": main_name, "value": slope, "statistic": stat, "threshold": thr},
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
