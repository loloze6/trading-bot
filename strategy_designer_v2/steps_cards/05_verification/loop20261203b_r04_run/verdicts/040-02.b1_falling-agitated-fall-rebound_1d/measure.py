import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "day_fall"

    def _raw_from_components(cell):
        if cell is None:
            return np.nan
        if isinstance(cell, float) and np.isnan(cell):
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
        if isinstance(c, str):
            try:
                c = json.loads(c)
            except Exception:
                return np.nan
        if not isinstance(c, dict):
            return np.nan
        v = c.get("last_history_value")
        try:
            return float(v)
        except Exception:
            return np.nan

    def _raw_series(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            raw = pd.to_numeric(df[flat], errors="coerce")
        elif "debug_info.components" in df.columns:
            raw = df["debug_info.components"].apply(_raw_from_components).astype(float)
        else:
            raw = pd.Series(np.nan, index=df.index)
        # Where the component is not recorded, recompute it from the prices (1-bar percent change, inside the window).
        close = pd.to_numeric(df["close"], errors="coerce")
        pc = close / close.shift(1) - 1.0
        return raw.where(raw.notna(), pc)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    rows = []
    for coin, wins in bars.items():
        coin_next = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _raw_series(df)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & (raw < 0) & (fc > 0)).sum())

            close = pd.to_numeric(df["close"], errors="coerce")
            r_next = close.shift(-1) / close - 1.0
            coin_next.append(r_next.dropna())
            trend = df["regime_trend"].astype(str).str.lower()
            agit = df["regime_agitation"].astype(str).str.lower()
            in_reg = (trend == "falling") & (agit == "agitated")
            day = pd.to_datetime(df["timestamp"], utc=True).dt.floor("D")
            sel = in_reg & (fc > 0) & r_next.notna()
            if sel.any():
                coin_rows.append(pd.DataFrame({
                    "coin": coin, "day": day[sel].values,
                    "f": fc[sel].values, "r": r_next[sel].values}))
        if coin_next:
            allr = pd.concat(coin_next)
            mu = float(allr.mean()) if len(allr) else np.nan
        else:
            mu = np.nan
        for cr in coin_rows:
            cr["x"] = cr["r"] - mu
            rows.append(cr)

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": "slope of next-day excess return on forecast", "value": None,
                             "statistic": None, "threshold": "t >= 2 confirms (with top-third mean > 0); t <= -2 rejects"},
            "supporting_check": None,
            "counts": {"bars with forecast > 0": 0, "distinct days": 0},
            "decided_by": "The record has no active bar, so the minimum of 100 bars with forecast > 0 on 60 days is not reached.",
            "reading": "none",
        }

    agreement = n_agree / n_active
    passed = agreement >= 0.9
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {},
            "decided_by": "Fewer than 90 % of the bars with a non-zero forecast are long bars after a one-day fall "
                          "(raw 1-bar percent change below 0), as the Fidelity's situation and side require.",
            "reading": "none",
        }

    # ---------- 2. criterion ----------
    data = pd.concat(rows, ignore_index=True) if rows else pd.DataFrame(columns=["coin", "day", "f", "r", "x"])
    data = data.dropna(subset=["f", "x"])
    n = int(len(data))
    n_days = int(data["day"].nunique()) if n else 0
    counts = {"bars with forecast > 0": n, "distinct days": n_days}
    threshold = "confirm: slope t >= 2 and top-third mean excess > 0; reject: slope t <= -2; else inconclusive"
    reading = ("The coin's mean daily return is the mean of all its in-window next-day returns over all its windows; "
               "the slope is pooled OLS with intercept over all coins, t with day-clustered standard errors "
               "(CR1 small-sample factor); the top third is the n//3 sample bars with the largest forecast.")

    slope = None
    t = None
    if n >= 3 and data["f"].nunique() > 1:
        X = np.column_stack([np.ones(n), data["f"].values.astype(float)])
        y = data["x"].values.astype(float)
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ (X.T @ y)
        u = y - X @ beta
        meat = np.zeros((2, 2))
        for _, idx in data.groupby("day").indices.items():
            s = X[idx].T @ u[idx]
            meat += np.outer(s, s)
        G = n_days
        k = 2
        corr = (G / (G - 1.0)) * ((n - 1.0) / (n - k)) if G > 1 and n > k else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        t = float(slope / se) if se and np.isfinite(se) and se > 0 else None

    top_mean = None
    if n >= 3:
        k3 = n // 3
        top = data.sort_values("f", ascending=False, kind="mergesort").head(k3)
        top_mean = float(top["x"].mean()) if k3 > 0 else None
    top_pass = (top_mean is not None) and (top_mean > 0)

    main = {"name": "slope of next-day excess return on forecast (in-regime, forecast > 0)",
            "value": slope,
            "statistic": {"name": "slope t, day-clustered SE", "value": t} if t is not None else None,
            "threshold": threshold}
    supp = {"name": "mean next-day excess return, top third by forecast",
            "value": top_mean, "passed": top_pass if top_mean is not None else None}

    if n < 100 or n_days < 60:
        status = "not observable"
        decided_by = ("The plan's minimum of 100 bars with forecast > 0 on at least 60 distinct days is not reached "
                      "(%d bars, %d days)." % (n, n_days))
    elif t is None:
        status = "inconclusive"
        decided_by = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t >= 2 and top_pass:
        status = "confirmed"
        decided_by = "The slope's t is 2 or more and the top-third mean excess return is above 0."
    elif t <= -2:
        status = "rejected"
        decided_by = "The slope's t is -2 or less."
    elif t >= 2:
        status = "inconclusive"
        decided_by = "The slope's t is 2 or more but the top-third mean excess return is not above 0."
    else:
        status = "inconclusive"
        decided_by = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
