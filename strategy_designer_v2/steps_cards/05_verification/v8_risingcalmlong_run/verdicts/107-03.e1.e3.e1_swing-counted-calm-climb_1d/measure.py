import numpy as np
import pandas as pd

H = 5
COL_RAW = "debug_info.components.swing_rise.last_history_value"
COL_POST = "debug_info.components.swing_rise.post_pipeline_value"


def _raw_from_prices(close, period=20, vol_period=20):
    # VolatilityScaledReturnComponent: 20-day return / (std of last 20 daily returns * sqrt(20)), inside the window only
    ret_p = close / close.shift(period) - 1.0
    daily = close.pct_change()
    sd = daily.rolling(vol_period, min_periods=vol_period).std()
    with np.errstate(divide="ignore", invalid="ignore"):
        out = ret_p / (sd * np.sqrt(period))
    return out.replace([np.inf, -np.inf], np.nan)


def _clustered_ols(y, X, groups):
    n, k = X.shape
    XtX = X.T @ X
    try:
        bread = np.linalg.inv(XtX)
    except np.linalg.LinAlgError:
        return None, None, None
    beta = bread @ (X.T @ y)
    u = y - X @ beta
    meat = np.zeros((k, k))
    uniq = pd.unique(groups)
    G = len(uniq)
    for g in uniq:
        m = groups == g
        s = X[m].T @ u[m]
        meat += np.outer(s, s)
    if G < 2 or n <= k:
        return beta, None, None
    c = (G / (G - 1.0)) * ((n - 1.0) / (n - k))
    V = c * bread @ meat @ bread
    se = np.sqrt(np.diag(V))
    return beta, se, G


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = df["close"].astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            raw = pd.to_numeric(df[COL_RAW], errors="coerce") if COL_RAW in df.columns else pd.Series(np.nan, index=df.index)
            raw = raw.where(raw.notna(), _raw_from_prices(close))
            active = fc != 0
            situ = raw > 0  # a 20-day rise counted in swings
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc > 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "t of the forecast's coefficient in a pooled regression of 5-bar excess return on forecast and 20-day % return"
    threshold = "confirm: coefficient > 0 with t >= 2 and supporting check passes; reject: coefficient < 0 with t <= -2"
    reading = ("Situation check uses the raw component value > 0 with forecast > 0 (regime left to the regime columns); "
               "the 20-day percent return is close[t]/close[t-20]-1 inside the window, so grid cases in a window's first 20 bars are dropped; "
               "the coin's mean 5-bar return is over its non-overlapping 5-bar grid of all windows; day clusters use CR1 small-sample correction; "
               "the book's regime-day return is postRebalance_total_value[t+1]/postRebalance_total_value[t]-1 on rising-calm coin-days; "
               "the plan's 'fewer cases is inconclusive' minimum is reported as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"independent grid cases": None, "distinct days": None},
            "decided_by": (f"Only {agreement:.1%} of the bars with a non-zero forecast are long bars where the 20-day move "
                           "in swings is positive, below the 90 % the plan's situation requires."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    book_rows = []
    for coin, wins in bars.items():
        # coin's normal drift: mean 5-bar return on the non-overlapping grid of all its windows
        drift_vals = []
        for w, df in wins.items():
            c = df["close"].astype(float).to_numpy()
            for i in range(0, len(c) - H, H):
                if c[i] > 0 and np.isfinite(c[i + H]):
                    drift_vals.append(c[i + H] / c[i] - 1.0)
        drift = float(np.mean(drift_vals)) if drift_vals else np.nan

        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = df["close"].astype(float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            day = ts.dt.floor("D")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            post = pd.to_numeric(df[COL_POST], errors="coerce") if COL_POST in df.columns else pd.Series(np.nan, index=df.index)
            rc = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")
            ret20 = close / close.shift(20) - 1.0
            fwd = close.shift(-H) / close - 1.0
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                if not (rc.iloc[i] and fc.iloc[i] > 0):
                    continue
                y = fwd.iloc[i] - drift
                x1 = post.iloc[i]
                x2 = ret20.iloc[i]
                if np.isfinite(y) and np.isfinite(x1) and np.isfinite(x2):
                    rows.append((y, x1, x2, day.iloc[i]))

            # book on the days of its regime
            val = pd.to_numeric(df["postRebalance_total_value"], errors="coerce")
            book_r = val.shift(-1) / val - 1.0
            hold_r = close.shift(-1) / close - 1.0
            for i in range(n - 1):
                if rc.iloc[i] and np.isfinite(book_r.iloc[i]) and np.isfinite(hold_r.iloc[i]):
                    book_rows.append((day.iloc[i], book_r.iloc[i], hold_r.iloc[i]))

    n_cases = len(rows)
    n_days = len(set(r[3] for r in rows)) if rows else 0

    # supporting check
    sup_val = None
    sup_pass = None
    if book_rows:
        b = pd.DataFrame(book_rows, columns=["day", "book", "hold"]).groupby("day")[["book", "hold"]].mean()
        if len(b) > 1:
            sb, sh = b["book"].std(ddof=1), b["hold"].std(ddof=1)
            if sb > 0 and sh > 0:
                sharpe_b = b["book"].mean() / sb * np.sqrt(365)
                sharpe_h = b["hold"].mean() / sh * np.sqrt(365)
                sup_val = float(sharpe_b - sharpe_h)
                sup_pass = bool(sup_val > 0)
            else:
                sup_pass = False
    if sup_pass is None:
        sup_pass = False
    supporting = {"name": "book Sharpe minus holding Sharpe on rising-calm coin-days", "value": sup_val, "passed": sup_pass}

    counts = {"independent grid cases": int(n_cases), "distinct days": int(n_days)}
    sc = {"agreement": None if agreement is None else float(agreement), "passed": True}

    if n_cases < 100 or n_days < 50:
        return {
            "status": "not observable",
            "situation_check": sc,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": supporting,
            "counts": counts,
            "decided_by": f"The plan's minimum of 100 independent grid cases on 50 distinct days is not reached ({n_cases} cases on {n_days} days).",
            "reading": reading,
        }

    arr = np.array([[r[0], r[1], r[2]] for r in rows], dtype=float)
    y = arr[:, 0]
    X = np.column_stack([np.ones(len(y)), arr[:, 1], arr[:, 2]])
    groups = np.array([str(r[3]) for r in rows])
    beta, se, G = _clustered_ols(y, X, groups)
    coef = None
    t = None
    if beta is not None:
        coef = float(beta[1])
        if se is not None and np.isfinite(se[1]) and se[1] > 0:
            t = float(beta[1] / se[1])

    if t is not None and coef > 0 and t >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "Confirm: the forecast's coefficient is positive with t >= 2 and the book beats holding's Sharpe on its regime days."
        else:
            status = "inconclusive"
            decided = "Inconclusive: the forecast's t is >= 2 but the supporting check (Sharpe above holding's) fails."
    elif t is not None and coef < 0 and t <= -2:
        status = "rejected"
        decided = "Reject: the forecast's coefficient is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "Inconclusive: the forecast's t lies between -2 and 2 (or could not be computed)."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": {
            "name": main_name,
            "value": coef,
            "statistic": None if t is None else {"name": "t of forecast coefficient, day-clustered errors", "value": t},
            "threshold": threshold,
        },
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
