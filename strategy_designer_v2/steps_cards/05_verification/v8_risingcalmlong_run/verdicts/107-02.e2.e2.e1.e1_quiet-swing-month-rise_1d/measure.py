import numpy as np
import pandas as pd


def measure(bars):
    H = 20
    RAW = "debug_info.components.swing_ratio.last_history_value"

    # ---------- 1. Situation check (Fidelity: swing over 20 days low vs its own past-year mean; side long) ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            active = fc.notna() & (fc != 0)
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            # situation: the 20-day swing divided by its mean over the last 365 days is below 1 (below its usual size)
            situation = raw.notna() & (raw < 1.0)
            agree = active & situation & (fc > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = (agreement >= 0.9) if agreement is not None else None

    main_name = "slope t of next-20-bar excess return on forecast, in-regime grid bars, clustered by date"
    threshold = "confirm: t >= 2 and mean excess return of forecast>0 cases > 0; reject: t <= -2; else inconclusive"
    reading_base = ("Situation taken as the raw swing ratio (20-day swing / its 365-day mean) below 1 with a positive "
                    "forecast; coin mean 20-bar return taken over all grid bars of all its windows; slope t uses "
                    "OLS with standard errors clustered by calendar date (UTC), with the usual small-sample correction.")

    if passed is False:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are long bars where the 20-day swing "
                           "is below its past-year mean: the forecast does not follow the plan's low-swing situation."),
            "reading": reading_base,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                ts = pd.to_datetime(d.loc[i, "timestamp"], utc=True)
                rows.append({
                    "coin": coin,
                    "ret": c1 / c0 - 1.0,
                    "forecast": pd.to_numeric(pd.Series([d.loc[i, "forecast"]]), errors="coerce").iloc[0],
                    "trend": d.loc[i, "regime_trend"],
                    "agit": d.loc[i, "regime_agitation"],
                    "date": ts.normalize(),
                })
    g = pd.DataFrame(rows)
    if len(g) == 0:
        n_reg = 0
        n_pos = 0
        sub = pd.DataFrame(columns=["excess", "forecast", "date"])
    else:
        coin_mean = g.groupby("coin")["ret"].mean()
        g["excess"] = g["ret"] - g["coin"].map(coin_mean)
        sub = g[(g["trend"] == "rising") & (g["agit"] == "calm")]
        sub = sub[sub["forecast"].notna() & sub["excess"].notna()].copy()
        n_reg = int(len(sub))
        n_pos = int((sub["forecast"] > 0).sum())

    pos = sub[sub["forecast"] > 0] if n_reg > 0 else sub
    sup_val = float(pos["excess"].mean()) if len(pos) > 0 else None
    sup_pass = (sup_val > 0) if sup_val is not None else None

    slope = None
    tval = None
    n_dates = int(sub["date"].nunique()) if n_reg > 0 else 0
    if n_reg >= 3:
        x = sub["forecast"].values.astype(float)
        y = sub["excess"].values.astype(float)
        if np.var(x) > 0 and n_dates >= 2:
            X = np.column_stack([np.ones_like(x), x])
            XtX_inv = np.linalg.inv(X.T @ X)
            beta = XtX_inv @ X.T @ y
            e = y - X @ beta
            meat = np.zeros((2, 2))
            codes = pd.factorize(sub["date"])[0]
            for c in np.unique(codes):
                m = codes == c
                s = X[m].T @ e[m]
                meat += np.outer(s, s)
            G = n_dates
            k = 2
            corr = (G / (G - 1.0)) * ((n_reg - 1.0) / (n_reg - k)) if n_reg > k else 1.0
            V = corr * XtX_inv @ meat @ XtX_inv
            se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
            slope = float(beta[1])
            if np.isfinite(se) and se > 0:
                tval = float(beta[1] / se)

    counts = {"in-regime grid cases": n_reg, "cases with forecast > 0": n_pos,
              "dates of in-regime cases": n_dates, "active bars": n_active}

    if n_reg < 60 or n_pos < 30:
        status = "not observable"
        decided = (f"Minimum counts not reached: {n_reg} in-regime grid cases (need 60) and "
                   f"{n_pos} cases with forecast > 0 (need 30).")
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t cannot be computed (the forecast does not vary on the cases), so neither confirm nor reject is met."
    elif tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the mean excess return of the positive-forecast cases is above 0."
    elif tval <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif tval >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the mean excess return of the positive-forecast cases is 0 or less."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None),
                            "passed": passed},
        "main_measure": {"name": main_name,
                         "value": slope,
                         "statistic": ({"name": "date-clustered OLS slope t", "value": tval}
                                       if tval is not None else None),
                         "threshold": threshold},
        "supporting_check": {"name": "mean excess 20-bar return of in-regime grid cases with forecast > 0",
                             "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading_base + (" No bar had a non-zero forecast, so the situation check could not be measured."
                                   if agreement is None else ""),
    }
