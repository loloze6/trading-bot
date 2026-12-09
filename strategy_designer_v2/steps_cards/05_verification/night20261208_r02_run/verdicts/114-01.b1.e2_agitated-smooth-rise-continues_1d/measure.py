import numpy as np
import pandas as pd


def measure(bars):
    H = 14
    COMP = "debug_info.components.smooth_rise.last_history_value"
    PERIOD = 28

    # ---------- 1. Situation check: the 28-day rise times its efficiency ratio is positive, expected side long ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            raw = (pd.to_numeric(df[COMP], errors="coerce").values
                   if COMP in df.columns else np.full(len(df), np.nan))
            for i in range(len(df)):
                f = fc[i]
                if not np.isfinite(f) or f == 0:
                    continue
                n_active += 1
                v = raw[i]
                if not np.isfinite(v) and i >= PERIOD:
                    # The component is not recorded on this bar: recompute it from the window's closes.
                    seg = close[i - PERIOD:i + 1]
                    net = seg[-1] - seg[0]
                    path = np.sum(np.abs(np.diff(seg)))
                    if seg[0] > 0 and path > 0:
                        v = (seg[-1] / seg[0] - 1.0) * (abs(net) / path)
                if np.isfinite(v) and v > 0 and f > 0:
                    n_agree += 1
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "least-squares slope of 14-bar excess return on forecast, agitated grid cases"
    threshold = "confirm: t >= 2 with supporting check passing; reject: t <= -2"
    reading = ("Cases are the bars at positions 0, 14, 28, ... of each window that are agitated, have a forecast, "
               "and have a 14-bar forward return inside the window. The coin's mean 14-bar return is taken over the "
               "same non-overlapping grid of all its windows, every regime included. The slope comes from OLS with an "
               "intercept, and its t uses day-clustered (CR1) standard errors. The top third is the ceil(n/3) cases "
               "with the largest forecasts, with ties broken in record order. A minimum count that is not reached "
               "gives 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on long side": int(n_agree)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars where the 28-day "
                           "return times its efficiency ratio is positive, so the config does not trade the "
                           "plan's situation."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    # The coin's mean 14-bar return over all its windows, on the non-overlapping grid.
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = df["close"].astype(float).values
            for i in range(0, len(close) - H, H):
                if close[i] > 0 and np.isfinite(close[i]) and np.isfinite(close[i + H]):
                    rets.append(close[i + H] / close[i] - 1.0)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ag = df["regime_agitation"].astype(str).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for i in range(0, len(df), H):
                if i + H >= len(df):
                    continue
                if ag[i] != "agitated":
                    continue
                if not np.isfinite(fc[i]) or not (close[i] > 0) or not np.isfinite(close[i + H]):
                    continue
                if not np.isfinite(coin_mean.get(coin, np.nan)):
                    continue
                r = close[i + H] / close[i] - 1.0
                rows.append({"day": ts.iloc[i].floor("D"),
                             "f": float(fc[i]),
                             "x": r - coin_mean[coin]})

    n = len(rows)
    n_days = len(set(r["day"] for r in rows)) if n else 0
    n_pos = int(sum(1 for r in rows if r["f"] > 0))
    counts = {"grid cases": int(n),
              "distinct days": int(n_days),
              "grid cases with positive forecast": n_pos}

    slope = None
    t = None
    sup_val = None
    sup_pass = None
    if n >= 3:
        f = np.array([r["f"] for r in rows])
        y = np.array([r["x"] for r in rows])
        days = np.array([r["day"].value for r in rows])
        if np.var(f) > 0:
            X = np.column_stack([np.ones(n), f])
            XtX_inv = np.linalg.inv(X.T @ X)
            beta = XtX_inv @ X.T @ y
            u = y - X @ beta
            slope = float(beta[1])
            meat = np.zeros((2, 2))
            groups = np.unique(days)
            for g in groups:
                m = days == g
                s = X[m].T @ u[m]
                meat += np.outer(s, s)
            G = len(groups)
            k = 2
            if G > 1 and n > k:
                corr = (G / (G - 1.0)) * ((n - 1.0) / (n - k))
                V = corr * XtX_inv @ meat @ XtX_inv
                se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
                if np.isfinite(se) and se > 0:
                    t = float(slope / se)
        k_top = int(np.ceil(n / 3.0))
        order = np.argsort(-f, kind="stable")[:k_top]
        sup_val = float(np.mean(y[order]))
        sup_pass = bool(sup_val > 0)

    main = {"name": main_name,
            "value": slope,
            "statistic": {"name": "t of slope, day-clustered", "value": t} if t is not None else None,
            "threshold": threshold}
    supporting = {"name": "mean excess return of top-third-forecast cases > 0",
                  "value": sup_val, "passed": sup_pass}

    if n < 150:
        status, decided = "not observable", f"Only {n} grid cases, below the plan's minimum of 150."
    elif n_days < 60:
        status, decided = "not observable", f"Cases fall on only {n_days} distinct days, below the plan's minimum of 60."
    elif n_pos < 50:
        status, decided = "not observable", f"Only {n_pos} cases carry a positive forecast, below the plan's minimum of 50."
    elif t is None:
        status, decided = "inconclusive", "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t >= 2 and sup_pass:
        status, decided = "confirmed", "The slope's t is 2 or more and the top third's mean excess return is above 0."
    elif t <= -2:
        status, decided = "rejected", "The slope's t is -2 or less."
    elif t >= 2:
        status, decided = "inconclusive", "The slope's t is 2 or more, but the supporting check fails."
    else:
        status, decided = "inconclusive", "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
