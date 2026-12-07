import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    FC = "forecast"

    def _ols(y, X):
        # X includes the intercept column; returns (coefficients, t-statistics)
        y = np.asarray(y, dtype=float)
        X = np.asarray(X, dtype=float)
        n, k = X.shape
        if n <= k:
            return None, None
        XtX = X.T @ X
        try:
            XtX_inv = np.linalg.inv(XtX)
        except np.linalg.LinAlgError:
            return None, None
        beta = XtX_inv @ (X.T @ y)
        resid = y - X @ beta
        s2 = float(resid @ resid) / (n - k)
        se = np.sqrt(np.clip(np.diag(XtX_inv) * s2, 0, None))
        with np.errstate(divide="ignore", invalid="ignore"):
            t = np.where(se > 0, beta / se, np.nan)
        return beta, t

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    n_unverifiable = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d[FC], errors="coerce")
            ret10 = close / close.shift(H) - 1.0
            active = fc.notna() & (fc != 0)
            verifiable = active & ret10.notna()
            n_unverifiable += int((active & ret10.isna()).sum())
            n_active += int(verifiable.sum())
            # situation: a climb over the last 10 days (10-day return > 0); expected side: long
            agree = verifiable & (ret10 > 0) & (fc > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "OLS slope of 10-bar forward return minus coin's mean 10-bar return (holding) on forecast, day-summed grid cases with forecast > 0"
    threshold_txt = "confirm: t >= 2 with partial coefficient > 0; reject: t <= -2; inconclusive otherwise; at least 100 distinct grid days with forecast > 0"
    reading = ("The 10-day return is recomputed from closes inside each window and active bars whose first 10 rows lack it "
               "are left out of the agreement; cases on the same day are combined by summing the excess forward return, "
               "the forecast and the past 10-day return per day before an OLS with intercept; holding is the coin's mean "
               "10-bar return over its non-overlapping grid in all windows; grid cases lacking a past 10-day return are "
               "left out of the supporting regression only.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars checked": n_active, "active bars on situation and side": n_agree,
                       "active bars without a 10-day history": n_unverifiable},
            "decided_by": ("Fewer than 90% of the active bars (forecast != 0) are long bars with a positive 10-day return, "
                           "the climb the Fidelity's situation requires."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d[FC], errors="coerce")
            fwd = close.shift(-H) / close - 1.0
            past = close / close.shift(H) - 1.0
            idx = np.arange(0, len(d), H)
            g = pd.DataFrame({
                "coin": coin,
                "ts": pd.to_datetime(d["timestamp"].iloc[idx].values, utc=True),
                "fc": fc.iloc[idx].values,
                "fwd": fwd.iloc[idx].values,
                "past": past.iloc[idx].values,
            })
            coin_rows.append(g)
        if not coin_rows:
            continue
        cg = pd.concat(coin_rows, ignore_index=True)
        hold = cg["fwd"].dropna().mean()
        cg["y"] = cg["fwd"] - hold
        rows.append(cg)

    if rows:
        allg = pd.concat(rows, ignore_index=True)
    else:
        allg = pd.DataFrame(columns=["coin", "ts", "fc", "fwd", "past", "y"])

    cases = allg[(allg["fc"] > 0) & allg["y"].notna()].copy()
    n_cases = int(len(cases))
    day = cases.groupby("ts").agg(y=("y", "sum"), fc=("fc", "sum")).reset_index()
    n_days = int(len(day))

    sup_cases = cases[cases["past"].notna()]
    sday = sup_cases.groupby("ts").agg(y=("y", "sum"), fc=("fc", "sum"), past=("past", "sum")).reset_index()

    counts = {"independent grid cases (distinct days) with forecast > 0": n_days,
              "grid cases with forecast > 0 (coin-days)": n_cases,
              "distinct days in supporting regression": int(len(sday))}

    slope, tval = None, None
    if n_days >= 3:
        b, t = _ols(day["y"].values, np.column_stack([np.ones(n_days), day["fc"].values]))
        if b is not None:
            slope, tval = float(b[1]), (float(t[1]) if np.isfinite(t[1]) else None)

    partial = None
    if len(sday) >= 4:
        b2, _ = _ols(sday["y"].values,
                     np.column_stack([np.ones(len(sday)), sday["fc"].values, sday["past"].values]))
        if b2 is not None:
            partial = float(b2[1])
    sup_pass = None if partial is None else bool(partial > 0)

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "OLS slope t", "value": tval} if tval is not None else None),
            "threshold": threshold_txt}
    supp = {"name": "forecast's partial coefficient with past 10-day return added", "value": partial,
            "passed": sup_pass}

    if n_days < 100:
        status = "not observable"
        decided = f"Only {n_days} distinct grid days with forecast > 0, below the plan's minimum of 100."
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tval >= 2 and sup_pass is True:
        status = "confirmed"
        decided = "The main slope's t is >= 2 and the forecast's partial coefficient is > 0."
    elif tval <= -2:
        status = "rejected"
        decided = "The main slope's t is <= -2."
    elif tval >= 2:
        status = "inconclusive"
        decided = "The main slope's t is >= 2 but the partial coefficient is <= 0 (or not computable), so the supporting check fails."
    else:
        status = "inconclusive"
        decided = "The main slope's t lies strictly between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
