import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    COMP = "debug_info.components.rise5_in_swings.last_history_value"

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            if COMP in df.columns:
                raw = pd.to_numeric(df[COMP], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            # rebuild the raw value where it is not recorded (within the window only)
            r1 = close.pct_change()
            ret5 = close / close.shift(5) - 1.0
            swing = r1.rolling(20, min_periods=20).std() * np.sqrt(5.0)
            rebuilt = ret5 / swing.replace(0, np.nan)
            raw = raw.where(raw.notna(), rebuilt)
            active = fc.notna() & (fc != 0)
            situation = raw > 0  # the 5 days rose
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "slope of next-10-bar unusual return on forecast, rising calm grid bars"
    main_thr = "slope t >= 2 confirms (with supporting check); slope t <= -2 rejects"
    sup_name = "mean unusual 10-bar move on grid bars with forecast > 0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on long side": int(n_agree)},
            "decided_by": "Fewer than 90% of bars with a non-zero forecast are long bars after a rising 5 days "
                          "(raw swing-scaled 5-day rise > 0), as the Fidelity's situation requires.",
            "reading": "Situation taken as raw rise5_in_swings > 0 with a positive forecast; regime not part of the check.",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        drift_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0):
                    continue
                ret = close[i + H] / close[i] - 1.0
                drift_rets.append(ret)
                if rt[i] == "rising" and ra[i] == "calm" and np.isfinite(fc[i]):
                    coin_rows.append((coin, ts.iloc[i].floor("D"), float(fc[i]), ret))
        if len(drift_rets) == 0:
            continue
        drift = float(np.mean(drift_rets))
        for c, d, f, r in coin_rows:
            rows.append({"coin": c, "day": d, "forecast": f, "unusual": r - drift})

    data = pd.DataFrame(rows, columns=["coin", "day", "forecast", "unusual"])
    pos = data[data["forecast"] > 0] if len(data) else data
    n_pos = int(len(pos))
    n_pos_days = int(pos["day"].nunique()) if n_pos else 0

    counts = {
        "rising calm grid cases": int(len(data)),
        "grid cases with forecast > 0": n_pos,
        "distinct days of forecast > 0 cases": n_pos_days,
    }
    reading = ("Grid = positions 0,10,20,... of each window, kept when regime_trend is rising and regime_agitation is calm "
               "and the 10-bar return stays inside the window; drift = coin's mean non-overlapping 10-bar return over all "
               "its windows (all regimes); slope t from pooled OLS with day-clustered (summed per day) standard errors "
               "with G/(G-1)*(N-1)/(N-K) correction; the plan's 'fewer cases is inconclusive' is reported as 'not observable' "
               "per the workflow.")

    # supporting check (day-summed t)
    sup_mean, sup_t = None, None
    if n_pos >= 2:
        u = pos["unusual"].values
        sup_mean = float(np.mean(u))
        dev = pd.Series(u - sup_mean).groupby(pos["day"].values).sum().values
        G = len(dev)
        if G > 1:
            se = np.sqrt(np.sum(dev ** 2) * G / (G - 1)) / n_pos
            sup_t = float(sup_mean / se) if se > 0 else None
    sup_pass = None if sup_mean is None else bool(sup_mean > 0)

    # slope with day-clustered t
    slope, slope_t = None, None
    if len(data) >= 3 and data["forecast"].nunique() > 1:
        x = data["forecast"].values
        y = data["unusual"].values
        X = np.column_stack([np.ones_like(x), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        e = y - X @ beta
        scores = pd.DataFrame(X * e[:, None]).groupby(data["day"].values).sum().values
        G = scores.shape[0]
        N, K = X.shape
        if G > 1 and N > K:
            meat = scores.T @ scores
            V = XtX_inv @ meat @ XtX_inv * (G / (G - 1)) * ((N - 1) / (N - K))
            se = np.sqrt(V[1, 1])
            slope = float(beta[1])
            slope_t = float(beta[1] / se) if se > 0 else None
        else:
            slope = float(beta[1])

    main = {"name": main_name, "value": slope,
            "statistic": None if slope_t is None else {"name": "day-clustered OLS slope t", "value": slope_t},
            "threshold": main_thr}
    sup = {"name": sup_name, "value": sup_mean, "passed": sup_pass}
    sc = {"agreement": None if agreement is None else float(agreement), "passed": passed}

    if n_pos < 40 or n_pos_days < 20:
        return {"status": "not observable", "situation_check": sc, "main_measure": main, "supporting_check": sup,
                "counts": counts,
                "decided_by": f"The plan needs at least 40 grid cases with forecast > 0 over at least 20 distinct days; "
                              f"there are {n_pos} cases over {n_pos_days} days.",
                "reading": reading}

    if slope_t is None:
        return {"status": "inconclusive", "situation_check": sc, "main_measure": main, "supporting_check": sup,
                "counts": counts, "decided_by": "The slope's t could not be computed, so neither confirm nor reject is met.",
                "reading": reading}

    if slope_t <= -2:
        status, by = "rejected", "Reject: the slope's t is -2 or less."
    elif sup_mean is not None and sup_mean < 0 and sup_t is not None and sup_t <= -2:
        status, by = "rejected", "Reject: the mean unusual move on forecast > 0 cases is negative with t -2 or less."
    elif slope_t >= 2 and sup_pass:
        status, by = "confirmed", "Confirm: the slope's t is 2 or more and the mean unusual move on forecast > 0 cases is above 0."
    elif slope_t >= 2:
        status, by = "inconclusive", "Inconclusive: a positive slope (t >= 2) whose supporting check fails."
    else:
        status, by = "inconclusive", "Inconclusive: the slope's t is between -2 and 2."

    return {"status": status, "situation_check": sc, "main_measure": main, "supporting_check": sup,
            "counts": counts, "decided_by": by, "reading": reading}
