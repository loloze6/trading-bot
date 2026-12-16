import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    RAW = "debug_info.components.up_share_change.last_history_value"
    MIN_INREG = 60
    MIN_POS = 30

    def _recompute_raw(df):
        # UpDayVolumeShare "change": share of volume on up closes over last 10 bars
        # minus that share over the 20 bars before them (inside the window only).
        c = df["close"].astype(float)
        v = df["volume"].astype(float)
        up = (c > c.shift(1)).astype(float)
        up[c.shift(1).isna()] = np.nan
        vu = v * up
        s_up_last = vu.rolling(10, min_periods=10).sum()
        s_v_last = v.rolling(10, min_periods=10).sum()
        s_up_prior = vu.shift(10).rolling(20, min_periods=20).sum()
        s_v_prior = v.shift(10).rolling(20, min_periods=20).sum()
        with np.errstate(divide="ignore", invalid="ignore"):
            last = s_up_last / s_v_last.replace(0, np.nan)
            prior = s_up_prior / s_v_prior.replace(0, np.nan)
        return last - prior

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            if raw.isna().any():
                rc = _recompute_raw(df)
                raw = raw.where(raw.notna(), rc)
            active = f.notna() & (f != 0)
            n_active += int(active.sum())
            agree = active & (raw > 0) & (f > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.9)

    main_name = "slope of excess 10-bar return on forecast, in-regime grid bars"
    threshold = "confirm: t >= 2 with forecast-weighted mean excess > 0; reject: t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None,
                             "threshold": threshold},
            "supporting_check": None,
            "counts": {"in-regime grid bars": None, "in-regime grid bars with forecast > 0": None},
            "decided_by": ("Fewer than 90% of bars with a nonzero forecast are long bars where the raw "
                           "up-day volume share change (last 10 vs prior 20 days) is positive, as the "
                           "plan's situation requires."),
            "reading": "The situation check uses the raw share change > 0 with a positive forecast; the regime is left to the regime columns.",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").values
            n = len(df)
            for p in range(0, n, H):
                if p + H >= n:
                    break
                if not (np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] != 0):
                    continue
                r = c[p + H] / c[p] - 1.0
                coin_rets.append(r)
                tr = str(df["regime_trend"].iloc[p]).strip().lower()
                ag = str(df["regime_agitation"].iloc[p]).strip().lower()
                fc = pd.to_numeric(pd.Series([df["forecast"].iloc[p]]), errors="coerce").iloc[0]
                ts = pd.to_datetime(df["timestamp"].iloc[p], utc=True)
                coin_rows.append((r, tr == "rising" and ag == "calm", fc, ts.floor("D")))
        if not coin_rets:
            continue
        mean_coin = float(np.mean(coin_rets))
        for r, inreg, fc, day in coin_rows:
            if inreg and np.isfinite(fc):
                rows.append((r - mean_coin, float(fc), day))

    n_inreg = len(rows)
    n_pos = sum(1 for e, f, d in rows if f > 0)
    counts = {"in-regime grid bars": n_inreg, "in-regime grid bars with forecast > 0": n_pos}

    # main measure: OLS slope with day-clustered standard error
    slope = None
    t = None
    n_days = 0
    if n_inreg >= 3:
        y = np.array([r[0] for r in rows])
        x = np.array([r[1] for r in rows])
        days = np.array([r[2].value for r in rows])
        X = np.column_stack([np.ones_like(x), x])
        XtX = X.T @ X
        if np.linalg.matrix_rank(XtX) == 2:
            XtX_inv = np.linalg.inv(XtX)
            beta = XtX_inv @ X.T @ y
            resid = y - X @ beta
            uniq = np.unique(days)
            n_days = len(uniq)
            meat = np.zeros((2, 2))
            for d in uniq:
                m = days == d
                s = X[m].T @ resid[m]
                meat += np.outer(s, s)
            G, N, K = n_days, len(y), 2
            if G > 1 and N > K:
                corr = (G / (G - 1)) * ((N - 1) / (N - K))
                V = corr * XtX_inv @ meat @ XtX_inv
                se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
                slope = float(beta[1])
                t = float(beta[1] / se) if np.isfinite(se) and se > 0 else None
            else:
                slope = float(beta[1])

    # supporting check
    pos = [(e, f) for e, f, d in rows if f > 0]
    wmean = None
    if pos:
        sf = sum(f for e, f in pos)
        if sf > 0:
            wmean = float(sum(e * f for e, f in pos) / sf)
    sup_passed = None if wmean is None else bool(wmean > 0)

    if n_inreg < MIN_INREG or n_pos < MIN_POS:
        status = "not observable"
        decided = (f"Minimum counts not reached: {n_inreg} in-regime grid bars (60 needed) and "
                   f"{n_pos} with forecast > 0 (30 needed).")
    elif t is not None and t >= 2 and sup_passed:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the forecast-weighted mean excess return is above 0."
    elif t is not None and t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif t is not None and t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the forecast-weighted mean excess return is at or below 0."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2 (or cannot be computed)."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if t is None else {"name": f"OLS slope t, day-clustered SE ({n_days} days)", "value": t},
            "threshold": threshold,
        },
        "supporting_check": {"name": "forecast-weighted mean excess 10-bar return, forecast > 0",
                             "value": wmean, "passed": sup_passed},
        "counts": counts,
        "decided_by": decided,
        "reading": ("Holding is each coin's mean 10-bar return on the non-overlapping grid of all its windows, "
                    "the regression has an intercept and a day-clustered (CR1) standard error, and the plan's "
                    "minimum counts are applied as 'not observable' per the workflow."),
    }
