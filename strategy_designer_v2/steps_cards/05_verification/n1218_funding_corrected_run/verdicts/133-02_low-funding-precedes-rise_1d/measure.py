import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.funding_shortfall.last_history_value"
    POST = "debug_info.components.funding_shortfall.post_pipeline_value"

    # ---------- 1. Situation check ----------
    # Situation: the day's funding is below its prior 90-day mean. The raw component is
    # -(funding - mean), so raw > 0 marks it. Expected side: long (forecast > 0).
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = (pd.to_numeric(df[RAW], errors="coerce") if RAW in df.columns
                   else pd.Series(np.nan, index=df.index))
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & (raw > 0) & (fc > 0)).sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of 5-day excess return on post_pipeline_value"
    thr = "confirm if t >= 2 with supporting check passing; reject if t <= -2"
    reading = ("Excess return uses the coin's mean 5-day return over the same non-overlapping grid of all its windows; "
               "'cases of one day summed together' is read as a day-clustered (sandwich, G/(G-1)) standard error of the slope; "
               "'forecast' for the supporting check and the minimum counts is post_pipeline_value; the plan's minimum counts "
               "map to 'not observable' as the workflow requires.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the active bars (forecast != 0) are bars where funding is below its "
                           "prior 90-day mean (raw component > 0) with a long forecast."),
            "reading": reading,
        }

    # ---------- 2. Cases ----------
    rows = []
    for coin, wins in bars.items():
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) <= H:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            post = (pd.to_numeric(df[POST], errors="coerce").to_numpy(dtype=float) if POST in df.columns
                    else np.full(len(df), np.nan))
            ts = pd.to_datetime(df["timestamp"], utc=True)
            days = ts.dt.strftime("%Y-%m-%d").to_numpy()
            for i in range(0, len(df) - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                coin_rows.append({"coin": coin, "day": days[i], "ret": c1 / c0 - 1.0, "f": post[i]})
        if coin_rows:
            cdf = pd.DataFrame(coin_rows)
            cdf["ex"] = cdf["ret"] - cdf["ret"].mean()
            rows.append(cdf)

    if rows:
        cases = pd.concat(rows, ignore_index=True)
        cases = cases[np.isfinite(cases["f"]) & np.isfinite(cases["ex"])].reset_index(drop=True)
    else:
        cases = pd.DataFrame(columns=["coin", "day", "ret", "f", "ex"])

    pos = cases[cases["f"] > 0]
    n_pos = int(len(pos))
    n_pos_days = int(pos["day"].nunique()) if n_pos else 0
    counts = {
        "cases": int(len(cases)),
        "cases with a forecast above 0": n_pos,
        "distinct days among cases with a forecast above 0": n_pos_days,
    }

    # Supporting check: forecast-weighted mean excess on cases with forecast > 0
    if n_pos > 0 and pos["f"].sum() > 0:
        wmean = float((pos["ex"] * pos["f"]).sum() / pos["f"].sum())
        sup_pass = bool(wmean > 0)
    else:
        wmean, sup_pass = None, None
    supporting = {"name": "forecast-weighted mean 5-day excess return on cases with forecast > 0",
                  "value": wmean, "passed": sup_pass}

    # Main measure: slope with day-clustered SE
    slope, tval = None, None
    if len(cases) >= 3 and cases["f"].var() > 0:
        x = cases["f"].to_numpy(float)
        y = cases["ex"].to_numpy(float)
        X = np.column_stack([np.ones_like(x), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        e = y - X @ beta
        score = pd.DataFrame(X * e[:, None], columns=["a", "b"])
        score["day"] = cases["day"].to_numpy()
        S = score.groupby("day")[["a", "b"]].sum().to_numpy()
        G = S.shape[0]
        meat = S.T @ S
        V = XtX_inv @ meat @ XtX_inv
        if G > 1:
            V = V * G / (G - 1)
        slope = float(beta[1])
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        tval = float(slope / se) if np.isfinite(se) and se > 0 else None

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "slope t, day-clustered", "value": tval} if tval is not None else None),
            "threshold": thr}

    # ---------- 3. Decision ----------
    if n_pos < 200 or n_pos_days < 100:
        status = "not observable"
        decided = (f"Minimum counts not reached: {n_pos} cases with a forecast above 0 (need 200) "
                   f"on {n_pos_days} distinct days (need 100).")
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the forecast-weighted mean excess return is above 0."
    elif tval <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: a larger funding shortfall is followed by worse-than-usual 5-day moves."
    elif tval >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2, neither a confirm nor a reject."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
