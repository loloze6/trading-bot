import numpy as np
import pandas as pd


def measure(bars):
    AGREE_MIN = 0.90
    MIN_DAYS = 30
    T_CUT = 2.0

    # ---------- 1. Situation check (from the Fidelity lines) ----------
    # Situation: down close (close < previous close) and close in the lower half
    # of the high-low range ((close - low) / (high - low) < 0.5). Expected side: long.
    n_active = 0
    n_agree = 0
    n_active_unchecked = 0

    # ---------- data for the criterion ----------
    drift = {}
    case_rows = []

    for coin, wins in bars.items():
        # coin's normal drift: mean 1-bar return over all its windows (never across windows)
        all_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            c = pd.to_numeric(d["close"], errors="coerce").values.astype(float)
            if len(c) > 1:
                r = c[1:] / c[:-1] - 1.0
                all_rets.append(r[np.isfinite(r)])
        all_rets = np.concatenate(all_rets) if all_rets else np.array([])
        drift[coin] = float(np.mean(all_rets)) if all_rets.size else np.nan

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            o_c = pd.to_numeric(d["close"], errors="coerce").values.astype(float)
            hi = pd.to_numeric(d["high"], errors="coerce").values.astype(float)
            lo = pd.to_numeric(d["low"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values.astype(float)
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)

            prev_c = np.full(n, np.nan)
            prev_c[1:] = o_c[:-1]
            rng = hi - lo
            with np.errstate(divide="ignore", invalid="ignore"):
                loc = np.where(rng > 0, (o_c - lo) / rng, np.nan)
            move = o_c / prev_c - 1.0

            active = fc != 0
            computable = np.isfinite(loc) & np.isfinite(move)
            situation = computable & (loc < 0.5) & (move < 0.0)
            agree = situation & (fc > 0)

            n_active += int(np.sum(active & computable))
            n_agree += int(np.sum(agree & active))
            n_active_unchecked += int(np.sum(active & ~computable))

            # cases: forecast > 0, next-bar return inside the window
            nxt = np.full(n, np.nan)
            nxt[:-1] = o_c[1:] / o_c[:-1] - 1.0
            for i in range(n):
                if fc[i] > 0 and np.isfinite(nxt[i]) and np.isfinite(drift[coin]):
                    case_rows.append((ts.iloc[i].normalize(), fc[i], nxt[i] - drift[coin]))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= AGREE_MIN)

    reading = ("Situation check uses close location (close-low)/(high-low) < 0.5 and close below the previous close "
               "inside the same window, leaving out active bars where either cannot be computed (a window's first bar, "
               "a zero range); case bars are all bars with forecast > 0 as the criterion says, and 'cases on the same "
               "day summed together' is read as an OLS slope (with intercept) whose t uses a standard error with the "
               "cases' residual-score terms summed per UTC day (day-clustered), with the plan's 30 distinct case days "
               "treated as the minimum count.")

    main_name = "slope of next-bar return minus coin's normal drift on forecast (case bars)"
    threshold = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"distinct case days": None},
            "decided_by": ("Fewer than 90 % of the active bars (forecast != 0) are long bars on a down close with the "
                           "close in the lower half of the range, as the Fidelity's situation requires"
                           + ("" if agreement is not None else "; no checkable active bar") + "."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    if case_rows:
        cdf = pd.DataFrame(case_rows, columns=["day", "x", "y"])
    else:
        cdf = pd.DataFrame(columns=["day", "x", "y"])
    n_cases = int(len(cdf))
    n_days = int(cdf["day"].nunique()) if n_cases else 0

    counts = {"distinct case days": n_days, "case bars": n_cases}

    if n_days < MIN_DAYS:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": f"Only {n_days} distinct case days across all coins and windows, below the plan's minimum of 30.",
            "reading": reading,
        }

    x = cdf["x"].values.astype(float)
    y = cdf["y"].values.astype(float)
    xm = x.mean()
    xc = x - xm
    sxx = float(np.sum(xc ** 2))
    if sxx <= 0:
        return {
            "status": "inconclusive",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "The forecast does not vary over the cases, so no slope can be estimated.",
            "reading": reading,
        }
    slope = float(np.sum(xc * (y - y.mean())) / sxx)
    intercept = float(y.mean() - slope * xm)
    resid = y - intercept - slope * x

    # day-clustered sandwich SE for the slope
    X = np.column_stack([np.ones_like(x), x])
    bread = np.linalg.inv(X.T @ X)
    scores = X * resid[:, None]
    sdf = pd.DataFrame(scores, columns=["s0", "s1"])
    sdf["day"] = cdf["day"].values
    g = sdf.groupby("day")[["s0", "s1"]].sum().values
    G = g.shape[0]
    meat = g.T @ g
    N, K = X.shape
    corr = (G / (G - 1.0)) * ((N - 1.0) / (N - K)) if (G > 1 and N > K) else 1.0
    V = corr * bread @ meat @ bread
    se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
    t = float(slope / se) if np.isfinite(se) and se > 0 else np.nan

    if np.isfinite(t) and slope > 0 and t >= T_CUT:
        status = "confirmed"
        decided = f"The slope is positive ({slope:.6g}) with day-clustered t = {t:.2f} >= 2 (confirm rule)."
    elif np.isfinite(t) and slope < 0 and t <= -T_CUT:
        status = "rejected"
        decided = f"The slope is negative ({slope:.6g}) with day-clustered t = {t:.2f} <= -2 (reject rule)."
    else:
        status = "inconclusive"
        decided = f"|t| = {abs(t) if np.isfinite(t) else float('nan'):.2f} is below 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name,
                         "value": slope,
                         "statistic": {"name": "slope t, cases summed per day (day-clustered)",
                                       "value": t if np.isfinite(t) else None},
                         "threshold": threshold},
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
