import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    COMP_RAW = "debug_info.components.up_day.last_history_value"

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values.astype(float)
            n = len(d)

            # 20-day return, computed inside the window
            r20 = np.full(n, np.nan)
            if n > 20:
                r20[20:] = close[20:] / close[:-20] - 1.0
            regime_col = d["regime"].astype(str).values if "regime" in d.columns else np.array([""] * n)
            trend_ok = np.where(np.isnan(r20), regime_col == "trending", r20 > 0)

            # Up day: the raw component where recorded, else the day's return
            if COMP_RAW in d.columns:
                raw = pd.to_numeric(d[COMP_RAW], errors="coerce").values.astype(float)
            else:
                raw = np.full(n, np.nan)
            r1 = np.full(n, np.nan)
            if n > 1:
                r1[1:] = close[1:] / close[:-1] - 1.0
            up_val = np.where(np.isnan(raw), r1, raw)
            up_ok = np.nan_to_num(up_val, nan=0.0) > 0

            situation = trend_ok & up_ok
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "OLS slope of 5-day forward return minus the coin's mean 5-day return on the forecast"
    threshold = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2"
    reading = ("Situation = 20-day return inside the window > 0 (the regime column where the 20 bars "
               "before are not recorded) and an up day (raw component > 0, else the day's return); "
               "'active regime' = the detector's regime column equal to 'trending'; the coin's mean 5-day "
               "return is over all its non-overlapping grid cases in all windows; t is an OLS slope t with "
               "standard errors clustered by calendar day (CR1); the plan's minimum counts give "
               "'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars of an up day "
                           "with a positive 20-day return, as the plan's Fidelity requires."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").values.astype(float)
            reg = d["regime"].astype(str).values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                fwd = close[i + H] / close[i] - 1.0
                if not np.isfinite(fwd):
                    continue
                rows.append({
                    "coin": coin,
                    "fwd": fwd,
                    "fc": fc[i],
                    "trending": reg[i] == "trending",
                    "day": ts.iloc[i].floor("D"),
                })

    g = pd.DataFrame(rows)
    if len(g) == 0:
        g = pd.DataFrame(columns=["coin", "fwd", "fc", "trending", "day"])
    else:
        g["coin_mean"] = g.groupby("coin")["fwd"].transform("mean")
        g["y"] = g["fwd"] - g["coin_mean"]

    s = g[g["trending"] == True].dropna(subset=["fc", "fwd"]) if len(g) else g
    n_regime = int(len(s))
    n_pos = int((s["fc"] > 0).sum()) if n_regime else 0
    counts = {"grid cases in the regime": n_regime, "grid cases with a forecast above 0": n_pos}

    slope = None
    tval = None
    n_days = 0
    if n_regime >= 3 and np.nanvar(s["fc"].values) > 0:
        x = s["fc"].values.astype(float)
        y = s["y"].values.astype(float)
        X = np.column_stack([np.ones_like(x), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        resid = y - X @ beta
        days = s["day"].values
        uniq = pd.unique(days)
        n_days = len(uniq)
        meat = np.zeros((2, 2))
        dser = pd.Series(np.arange(len(days)), index=pd.Index(days))
        for dd in uniq:
            idx = np.where(days == dd)[0]
            sc = X[idx].T @ resid[idx]
            meat += np.outer(sc, sc)
        N, K, G = len(y), 2, n_days
        corr = (G / (G - 1.0)) * ((N - 1.0) / (N - K)) if G > 1 else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        tval = float(slope / se) if np.isfinite(se) and se > 0 else None
    counts["days with grid cases in the regime"] = int(n_days)

    if n_pos < 100 or n_regime < 300:
        status = "not observable"
        missing = []
        if n_pos < 100:
            missing.append(f"grid cases with a forecast above 0 = {n_pos} < 100")
        if n_regime < 300:
            missing.append(f"grid cases in the regime = {n_regime} < 300")
        decided_by = "Minimum count not reached: " + "; ".join(missing) + "."
    elif slope is None or tval is None:
        status = "inconclusive"
        decided_by = "The slope or its t could not be computed (no variation in the forecast)."
    elif slope > 0 and tval >= 2:
        status = "confirmed"
        decided_by = "Confirm rule: the slope is positive with t >= 2."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided_by = "Reject rule: the slope is negative with t <= -2."
    else:
        status = "inconclusive"
        decided_by = "Inconclusive rule: t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "OLS slope t, clustered by day", "value": tval} if tval is not None else None),
            "threshold": threshold,
        },
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
