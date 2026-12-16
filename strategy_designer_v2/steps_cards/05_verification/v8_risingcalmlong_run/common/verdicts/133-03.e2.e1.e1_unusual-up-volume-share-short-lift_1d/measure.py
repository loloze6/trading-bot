import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    RAW = "debug_info.components.upvol_shift.last_history_value"

    # ---------- 1. Situation check ----------
    # Situation: the raw value (recent up-day share minus the 60-day norm) is above 0. Side: long.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce")
            raw = pd.to_numeric(df[RAW], errors="coerce") if RAW in df.columns else pd.Series(np.nan, index=df.index)
            active = f.notna() & (f != 0)
            n_active += int(active.sum())
            # A missing raw value on an active bar counts as not agreeing.
            agree = active & (f > 0) & raw.notna() & (raw > 0)
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "slope of 3-day excess return (return minus coin drift) on forecast, rising-calm grid points"
    threshold = "confirm: slope t >= 2 with supporting check passed; reject: slope t <= -2; else inconclusive"
    support_name = "mean 3-day excess return on grid points with forecast > 0"
    reading = ("Situation bars are bars whose raw upvol_shift value is above 0 with a positive forecast, and a missing raw "
               "value on an active bar counts as disagreement; the drift is each coin's mean 3-bar return over the grid "
               "points of all its windows, regardless of regime; the regression uses every rising-calm grid point "
               "(forecast 0 included) with an intercept, and its t is clustered by calendar day; the plan's 'fewer than "
               "100 positive-forecast grid points' rule is reported as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on the long side": n_agree},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars where the up-day volume "
                           "share is above its 60-day norm (raw upvol_shift > 0)."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) <= H:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            rt = d["regime_trend"].astype(str).values
            ra = d["regime_agitation"].astype(str).values
            for i in range(0, len(d) - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                coin_rows.append({
                    "coin": coin,
                    "ret": c1 / c0 - 1.0,
                    "f": fc[i],
                    "day": ts.iloc[i].floor("D") if pd.notna(ts.iloc[i]) else pd.NaT,
                    "reg": (rt[i] == "rising") and (ra[i] == "calm"),
                })
        if coin_rows:
            cdf = pd.DataFrame(coin_rows)
            cdf["drift"] = cdf["ret"].mean()
            rows.append(cdf)

    if rows:
        g = pd.concat(rows, ignore_index=True)
    else:
        g = pd.DataFrame(columns=["coin", "ret", "f", "day", "reg", "drift"])
    g = g[g["reg"].astype(bool)].copy()
    g = g.dropna(subset=["ret", "f", "drift", "day"])
    g["ex"] = g["ret"] - g["drift"]

    n_grid = int(len(g))
    pos = g[g["f"] > 0]
    n_pos = int(len(pos))
    n_days = int(g["day"].nunique()) if n_grid else 0

    sup_val = float(pos["ex"].mean()) if n_pos > 0 else None
    sup_pass = bool(sup_val is not None and sup_val > 0)

    slope, tval = None, None
    if n_grid >= 3 and g["f"].nunique() > 1:
        X = np.column_stack([np.ones(n_grid), g["f"].values.astype(float)])
        y = g["ex"].values.astype(float)
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ (X.T @ y)
        u = y - X @ beta
        meat = np.zeros((2, 2))
        groups = g["day"].values
        codes, uniq = pd.factorize(groups)
        G = len(uniq)
        for k in range(G):
            m = codes == k
            s = X[m].T @ u[m]
            meat += np.outer(s, s)
        if G > 1:
            corr = (G / (G - 1)) * ((n_grid - 1) / (n_grid - 2))
            V = corr * XtX_inv @ meat @ XtX_inv
            se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
            slope = float(beta[1])
            tval = float(beta[1] / se) if np.isfinite(se) and se > 0 else None
        else:
            slope = float(beta[1])

    counts = {
        "grid points with forecast > 0 inside the regime": n_pos,
        "grid points inside the regime": n_grid,
        "days the grid points fall on": n_days,
    }

    if n_pos < 100:
        status = "not observable"
        decided = f"Only {n_pos} rising-calm grid points have forecast > 0, below the plan's minimum of 100."
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the mean excess return on forecast > 0 grid points is above 0."
    elif tval <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif tval >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check fails (mean excess on forecast > 0 not above 0)."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "OLS slope t, clustered by day", "value": tval} if tval is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {"name": support_name, "value": sup_val, "passed": (sup_pass if sup_val is not None else None)},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
