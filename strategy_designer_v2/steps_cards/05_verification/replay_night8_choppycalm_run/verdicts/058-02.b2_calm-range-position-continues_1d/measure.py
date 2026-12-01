import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.range_pos.last_history_value"
    PERIOD = 20

    def _raw_position(df):
        """Raw 20-day high-low range position, recorded value first, recomputed from prices where missing."""
        hh = df["high"].rolling(PERIOD, min_periods=PERIOD).max()
        ll = df["low"].rolling(PERIOD, min_periods=PERIOD).min()
        rng = hh - ll
        pos = (2.0 * (df["close"] - ll) / rng.replace(0, np.nan)) - 1.0
        if RAW in df.columns:
            rec = pd.to_numeric(df[RAW], errors="coerce")
            pos = rec.where(rec.notna(), pos)
        return pos

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            pos = _raw_position(df)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            exp_sign = np.sign(pos)
            ok = active & pos.notna() & (exp_sign != 0) & (np.sign(fc) == exp_sign)
            n_agree += int(ok.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "OLS slope of 5-bar excess return (minus coin drift) on forecast, non-overlapping grid, forecast != 0"
    threshold = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive"
    reading = ("The situation side is the sign of the raw 20-day range position (recomputed from highs/lows/closes "
               "where not recorded), and 'cases taken together by day' is read as a day-clustered (CR1) "
               "standard error of the OLS slope with an intercept, with drift = the coin's mean 5-bar return on "
               "the same grid over all its windows; the plan's 'too few cases' rule is reported as not observable.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"grid cases inside the profile": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast have a forecast whose sign matches "
                           "the side of the close in its 20-day range (long above the middle, short below)"
                           if n_active > 0 else "No bar has a non-zero forecast, so the situation cannot be matched."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    drift = {}
    for coin, wins in bars.items():
        all_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                f = fc[i]
                if np.isfinite(f) and f != 0:
                    coin_rows.append((coin, ts.iloc[i].floor("D"), float(f), r))
        if len(all_rets) > 0:
            drift[coin] = float(np.mean(all_rets))
            for (c, d, f, r) in coin_rows:
                rows.append((c, d, f, r - drift[coin]))

    n_cases = len(rows)
    days = sorted(set(r[1] for r in rows))
    n_days = len(days)
    counts = {"grid cases inside the profile": int(n_cases), "distinct days": int(n_days)}

    slope = None
    tstat = None
    if n_cases >= 3:
        x = np.array([r[2] for r in rows], dtype=float)
        y = np.array([r[3] for r in rows], dtype=float)
        dkeys = np.array([str(r[1]) for r in rows])
        X = np.column_stack([np.ones_like(x), x])
        XtX = X.T @ X
        if np.linalg.matrix_rank(XtX) == 2:
            XtX_inv = np.linalg.inv(XtX)
            beta = XtX_inv @ (X.T @ y)
            resid = y - X @ beta
            meat = np.zeros((2, 2))
            uniq = np.unique(dkeys)
            for g in uniq:
                m = dkeys == g
                s = X[m].T @ resid[m]
                meat += np.outer(s, s)
            G = len(uniq)
            N, K = X.shape
            if G > 1 and N > K:
                corr = (G / (G - 1.0)) * ((N - 1.0) / (N - K))
                V = corr * XtX_inv @ meat @ XtX_inv
                se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
                slope = float(beta[1])
                tstat = float(slope / se) if np.isfinite(se) and se > 0 else None
            else:
                slope = float(beta[1])

    main = {
        "name": main_name,
        "value": slope,
        "statistic": {"name": "day-clustered t of the slope", "value": tstat} if tstat is not None else None,
        "threshold": threshold,
    }

    if n_cases < 30 or n_days < 20:
        status = "not observable"
        parts = []
        if n_cases < 30:
            parts.append(f"only {n_cases} grid cases inside the profile (minimum 30)")
        if n_days < 20:
            parts.append(f"only {n_days} distinct days (minimum 20)")
        decided = "The plan's minimum count is not reached: " + " and ".join(parts) + "."
    elif tstat is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tstat >= 2:
        status = "confirmed"
        decided = "Confirm rule met: the slope is positive with t >= 2 (higher in the range, larger 5-day excess rise)."
    elif slope < 0 and tstat <= -2:
        status = "rejected"
        decided = "Reject rule met: the slope is negative with t <= -2 (higher in the range, smaller excess rise: reversion)."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule met: the slope's t lies between -2 and +2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
