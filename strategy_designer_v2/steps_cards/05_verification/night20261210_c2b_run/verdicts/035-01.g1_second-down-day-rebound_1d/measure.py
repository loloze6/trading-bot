import numpy as np
import pandas as pd


def measure(bars):
    THRESH_AGREE = 0.90
    MIN_BARS = 30
    MIN_DAYS = 20

    def _prep(df):
        d = df.copy()
        d["timestamp"] = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
        d = d.sort_values("timestamp").reset_index(drop=True)
        d["close"] = pd.to_numeric(d["close"], errors="coerce")
        d["forecast"] = pd.to_numeric(d["forecast"], errors="coerce")
        return d

    # Coin's mean daily return over all its windows (returns kept inside each window)
    coin_mean = {}
    prepared = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = _prep(df)
            prepared[(coin, w)] = d
            r = d["close"] / d["close"].shift(1) - 1.0
            rets.append(r.dropna())
        allr = pd.concat(rets) if rets else pd.Series(dtype=float)
        coin_mean[coin] = float(allr.mean()) if len(allr) else np.nan

    # ---- 1. Situation check: down-close streak >= 2, long side ----
    n_active = 0
    n_agree = 0
    rows = []
    for (coin, w), d in prepared.items():
        c = d["close"]
        down1 = c < c.shift(1)
        down2 = c.shift(1) < c.shift(2)
        determinable = c.notna() & c.shift(1).notna() & c.shift(2).notna()
        situation = down1 & down2
        f = d["forecast"]
        active = f.notna() & (f != 0) & determinable
        n_active += int(active.sum())
        n_agree += int((active & situation & (f > 0)).sum())

        nxt = c.shift(-1) / c - 1.0
        sel = f.notna() & (f > 0) & nxt.notna()
        if sel.any():
            sub = pd.DataFrame({
                "f": f[sel].astype(float).values,
                "y": (nxt[sel] - coin_mean[coin]).astype(float).values,
                "day": d.loc[sel, "timestamp"].dt.floor("D").values,
            })
            rows.append(sub)

    reading = ("The down-close streak (a regime-detector component, not recorded) is recomputed from closes as "
               "strictly lower closes on bar t and t-1 inside each window, with each window's first two bars left out "
               "of the agreement; the regression uses every forecast > 0 bar with a next close in its window, without "
               "filtering on the regime columns, with day-clustered errors (CR1 small-sample correction), and the "
               "minimum counts are taken on those bars.")

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": "t of slope of next-day excess return on forecast (forecast > 0)",
                             "value": None, "statistic": None,
                             "threshold": "t >= 2 confirms (with positive mean excess), t <= -2 rejects"},
            "supporting_check": {"name": "mean next-day excess return on forecast > 0 bars > 0",
                                 "value": None, "passed": None},
            "counts": {"forecast > 0 bars": 0, "distinct days": 0},
            "decided_by": "No active bars: fewer than 30 forecast > 0 bars and fewer than 20 distinct days.",
            "reading": reading,
        }

    agreement = n_agree / n_active
    passed = agreement >= THRESH_AGREE
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": (f"Only {agreement:.1%} of active bars are long bars after a down-close streak of at least 2 "
                           f"days, below the 90 % the plan's situation requires."),
            "reading": reading,
        }

    # ---- 2. Criterion ----
    data = pd.concat(rows, ignore_index=True) if rows else pd.DataFrame(columns=["f", "y", "day"])
    data = data.dropna()
    n = int(len(data))
    n_days = int(data["day"].nunique()) if n else 0
    counts = {"forecast > 0 bars": n, "distinct days": n_days}

    mean_ex = float(data["y"].mean()) if n else None
    slope = None
    tstat = None
    if n >= 3 and data["f"].nunique() > 1 and n_days >= 2:
        X = np.column_stack([np.ones(n), data["f"].values])
        y = data["y"].values
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ (X.T @ y)
        u = y - X @ beta
        meat = np.zeros((2, 2))
        for _, idx in data.groupby("day").indices.items():
            s = X[idx].T @ u[idx]
            meat += np.outer(s, s)
        G = n_days
        k = 2
        corr = (G / (G - 1.0)) * ((n - 1.0) / (n - k)) if n > k else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        tstat = float(slope / se) if se and np.isfinite(se) and se > 0 else None

    sup_pass = (mean_ex > 0) if mean_ex is not None else None

    main = {"name": "t of slope of next-day excess return on forecast (forecast > 0 bars, clustered by day)",
            "value": tstat,
            "statistic": {"name": "day-clustered OLS slope t", "value": tstat} if tstat is not None else None,
            "threshold": "slope t >= 2 with positive mean excess confirms; slope t <= -2 rejects; otherwise inconclusive"}
    supporting = {"name": "mean next-day excess return over coin mean on forecast > 0 bars",
                  "value": mean_ex, "passed": sup_pass}

    if n < MIN_BARS or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"Minimum counts not reached: {n} forecast > 0 bars (need 30) and {n_days} distinct days (need 20).")
    elif tstat is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in the forecast), so no rule is met."
    elif tstat >= 2 and sup_pass:
        status = "confirmed"
        decided = "Confirm: the slope's t is 2 or more and the mean excess return on forecast > 0 bars is positive."
    elif tstat >= 2:
        status = "inconclusive"
        decided = "Inconclusive: the slope's t is 2 or more but the mean excess return is 0 or below."
    elif tstat <= -2:
        status = "rejected"
        decided = "Reject: the slope's t is -2 or less."
    else:
        status = "inconclusive"
        decided = "Inconclusive: the slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
