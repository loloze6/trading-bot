import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    RAW = "debug_info.components.scaled_fall.last_history_value"
    MIN_CASES = 300
    MIN_DEEP = 30

    # ---------- collect per-bar data, windows kept separate ----------
    frames = []
    for coin, wins in bars.items():
        coin_parts = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy().reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            d["_ret_next"] = close.shift(-1) / close - 1.0   # inside the window only
            d["_ret_prev"] = close / close.shift(1) - 1.0
            d["_coin"] = coin
            d["_win"] = w
            coin_parts.append(d)
        if not coin_parts:
            continue
        cdf = pd.concat(coin_parts, ignore_index=True)
        # the coin's mean daily return over all its windows together
        cdf["_coin_mean"] = cdf["_ret_next"].dropna().mean()
        frames.append(cdf)

    if not frames:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": "t of the x² coefficient", "value": None, "statistic": None,
                             "threshold": "x² coefficient positive with t >= 2 (confirm), negative with t <= -2 (reject)"},
            "supporting_check": None,
            "counts": {"down-day cases": 0, "cases with x >= 2": 0},
            "decided_by": "No bars in the record, so the minimum of 300 down-day cases is not reached.",
            "reading": "none",
        }

    allb = pd.concat(frames, ignore_index=True)
    raw = pd.to_numeric(allb[RAW], errors="coerce") if RAW in allb.columns else pd.Series(np.nan, index=allb.index)
    fc = pd.to_numeric(allb["forecast"], errors="coerce").fillna(0.0)

    # ---------- 1. situation check: a down day (scaled return < 0), long ----------
    # raw value's sign; where it is not recorded, the sign of the day's return gives the same sign
    down_sign = raw.copy()
    miss = down_sign.isna()
    down_sign[miss] = allb.loc[miss, "_ret_prev"]
    situation = down_sign < 0
    active = fc != 0
    n_active = int(active.sum())
    if n_active == 0:
        agreement = None
        passed = False
    else:
        agree = active & situation & (fc > 0)
        agreement = float(agree.sum()) / n_active
        passed = agreement >= 0.90

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": "t of the x² coefficient", "value": None, "statistic": None,
                             "threshold": "x² coefficient positive with t >= 2 (confirm), negative with t <= -2 (reject)"},
            "supporting_check": None,
            "counts": {},
            "decided_by": ("The forecast is not mainly long on down days (scaled one-day return below 0): "
                           + ("no active bar at all." if agreement is None
                              else f"only {agreement:.1%} of active bars are long down-day bars, under 90%.")),
            "reading": "The plan's choppy regime is left out of the situation check, as instructed; the situation is a negative scaled_fall raw value with a long forecast.",
        }

    # ---------- 2. main measure ----------
    allb["_y"] = allb["_ret_next"] - allb["_coin_mean"]
    allb["_raw"] = raw
    cases = allb[(allb["_raw"] < 0) & allb["_y"].notna()].copy()
    cases["_x"] = -cases["_raw"]
    cases["_day"] = pd.to_datetime(cases["timestamp"], utc=True).dt.floor("D")
    n_cases = int(len(cases))
    deep = cases[cases["_x"] >= 2]
    n_deep = int(len(deep))

    b2 = None
    t2 = None
    n_days = int(cases["_day"].nunique()) if n_cases else 0
    if n_cases >= 4 and n_days >= 2:
        x = cases["_x"].to_numpy(float)
        y = cases["_y"].to_numpy(float)
        X = np.column_stack([np.ones_like(x), x, x ** 2])
        XtX_inv = np.linalg.pinv(X.T @ X)
        beta = XtX_inv @ (X.T @ y)
        u = y - X @ beta
        g = pd.factorize(cases["_day"])[0]
        G = int(g.max()) + 1
        K = X.shape[1]
        N = len(y)
        scores = X * u[:, None]
        S = np.zeros((G, K))
        np.add.at(S, g, scores)
        meat = S.T @ S
        corr = (G / (G - 1.0)) * ((N - 1.0) / (N - K)) if N > K and G > 1 else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        se2 = float(np.sqrt(max(V[2, 2], 0.0)))
        b2 = float(beta[2])
        t2 = float(b2 / se2) if se2 > 0 else None

    # deep-fall excess return (x >= 2), ordinary t of the mean
    deep_mean = None
    deep_t = None
    if n_deep >= 2:
        dy = deep["_y"].to_numpy(float)
        deep_mean = float(dy.mean())
        sd = float(dy.std(ddof=1))
        deep_t = float(deep_mean / (sd / np.sqrt(n_deep))) if sd > 0 else None

    # ---------- supporting check: position x excess next-day return on choppy bars ----------
    reg = allb[(allb["regime_trend"] == "choppy")].copy()
    pos = pd.to_numeric(reg["postRebalance_current_allocation"], errors="coerce")
    pnl = (pos * reg["_y"]).dropna().to_numpy(float)
    sup_mean = None
    sup_t = None
    sup_pass = None
    if len(pnl) >= 2:
        sup_mean = float(pnl.mean())
        sd = float(pnl.std(ddof=1))
        sup_t = float(sup_mean / (sd / np.sqrt(len(pnl)))) if sd > 0 else None
        sup_pass = bool(sup_mean > 0 and sup_t is not None and sup_t >= 2)
    else:
        sup_pass = False

    counts = {"down-day cases": n_cases, "cases with x >= 2": n_deep}

    reading = ("Cases are all recorded bars with a negative scaled_fall raw value and a next-day return in the same window, "
               "with no regime filter since the main measure names none, while the supporting check uses the bars whose "
               "regime_trend is choppy; the deep-fall t is the ordinary t of the mean; a reject rule met takes precedence "
               "over the confirm rule; the plan's 'fewer is inconclusive' minimum is reported as not observable.")

    main = {
        "name": "t of the x² coefficient (excess next-day return on x and x², clustered by day)",
        "value": t2,
        "statistic": {"name": "day-clustered t of x² coefficient", "value": t2} if t2 is not None else None,
        "threshold": "x² coefficient positive with t >= 2 (confirm), negative with t <= -2 (reject)",
    }
    supporting = {
        "name": "mean position x excess next-day return on choppy bars > 0 with t >= 2",
        "value": sup_mean,
        "passed": sup_pass,
    }

    base = {
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "reading": reading,
    }

    if n_cases < MIN_CASES:
        return dict(base, status="not observable",
                    decided_by=f"Only {n_cases} down-day cases, under the plan's minimum of {MIN_CASES}.")
    if n_deep < MIN_DEEP:
        return dict(base, status="not observable",
                    decided_by=f"Only {n_deep} cases with x >= 2, under the plan's minimum of {MIN_DEEP}.")
    if t2 is None:
        return dict(base, status="inconclusive",
                    decided_by="The x² coefficient's t could not be computed, so neither rule is met.")

    rej_sq = b2 < 0 and t2 <= -2
    rej_deep = deep_mean is not None and deep_t is not None and deep_mean < 0 and deep_t <= -2
    if rej_sq or rej_deep:
        parts = []
        if rej_sq:
            parts.append(f"the x² coefficient is negative with t = {t2:.2f} <= -2")
        if rej_deep:
            parts.append(f"the deep-fall (x >= 2) excess return is negative with t = {deep_t:.2f} <= -2")
        return dict(base, status="rejected", decided_by="Reject rule met: " + " and ".join(parts) + ".")

    if b2 > 0 and t2 >= 2:
        if sup_pass:
            return dict(base, status="confirmed",
                        decided_by=f"Confirm rule met: x² coefficient positive with t = {t2:.2f} >= 2 and the supporting check passes.")
        return dict(base, status="inconclusive",
                    decided_by=f"The x² term confirms (t = {t2:.2f}) but the supporting check fails, which the plan calls inconclusive.")

    return dict(base, status="inconclusive",
                decided_by=f"The x² coefficient's t = {t2:.2f} lies between -2 and 2 and no reject rule is met.")
