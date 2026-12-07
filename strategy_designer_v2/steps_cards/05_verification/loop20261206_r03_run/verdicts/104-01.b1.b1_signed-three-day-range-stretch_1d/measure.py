import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.stretch.last_history_value"

    # ---------- 1. Situation check ----------
    # Situation: 3-day return > 0 (up-closed stretch) with a positive range ratio,
    # on the long side.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            ret3 = close / close.shift(3) - 1.0
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)
            active = fc.notna() & (fc != 0) & ret3.notna()
            n_active += int(active.sum())
            raw_ok = raw.isna() | (raw > 0)
            situ = (ret3 > 0) & raw_ok & (fc > 0)
            n_agree += int((active & situ).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    reading = (
        "Situation is the 3-day return close[t]/close[t-3]-1 > 0 computed inside each window "
        "(active bars without three prior closes in the window left out) with the recorded raw "
        "stretch positive where recorded, on the long side. "
        "The coin's mean 5-bar return is the mean over the non-overlapping 5-bar grid of all bars "
        "of all its windows. The grid is positions 0, 5, 10, ... from each window's first row, "
        "kept only where regime_trend is rising and regime_agitation is agitated. "
        "The slope is an OLS with intercept, with day-clustered (CR1) standard errors. "
        "The plan's minimum counts, if not reached, give 'not observable'."
    )

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {
                "name": "slope of 5-bar excess return on forecast (in-regime grid)",
                "value": None,
                "statistic": None,
                "threshold": "slope > 0 with day-clustered t >= 2 to confirm; t <= -2 to reject",
            },
            "supporting_check": None,
            "counts": {"grid cases with forecast > 0": None, "distinct days": None},
            "decided_by": (
                "Fewer than 90% of the active bars are up-closed 3-day stretches with a long "
                "forecast, as the Fidelity's situation requires."
            ),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_grid_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            rt = d["regime_trend"].astype(str).values
            ra = d["regime_agitation"].astype(str).values
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_grid_rets.append(r)
                if rt[i] == "rising" and ra[i] == "agitated" and np.isfinite(fc[i]) and pd.notna(ts.iloc[i]):
                    coin_rows.append((r, float(fc[i]), ts.iloc[i].strftime("%Y-%m-%d")))
        if not coin_grid_rets:
            continue
        mu = float(np.mean(coin_grid_rets))
        for r, f, day in coin_rows:
            rows.append((r - mu, f, day))

    if rows:
        ex = np.array([x[0] for x in rows], dtype=float)
        f = np.array([x[1] for x in rows], dtype=float)
        days = np.array([x[2] for x in rows])
    else:
        ex = np.array([])
        f = np.array([])
        days = np.array([])

    pos = f > 0
    n_pos = int(pos.sum())
    n_days_pos = int(len(np.unique(days[pos]))) if n_pos > 0 else 0
    counts = {
        "grid cases with forecast > 0": n_pos,
        "distinct days of grid cases with forecast > 0": n_days_pos,
        "in-regime grid cases": int(len(ex)),
    }

    # Supporting check
    sup_val = float(np.mean(ex[pos])) if n_pos > 0 else None
    sup_pass = bool(sup_val is not None and sup_val > 0)
    supporting = {
        "name": "mean excess 5-bar return on grid bars with forecast > 0",
        "value": sup_val,
        "passed": sup_pass if sup_val is not None else None,
    }

    # Regression with day-clustered errors
    slope = None
    tstat = None
    if len(ex) >= 3 and np.var(f) > 0:
        X = np.column_stack([np.ones(len(f)), f])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ ex
        resid = ex - X @ beta
        meat = np.zeros((2, 2))
        uniq = np.unique(days)
        for g in uniq:
            m = days == g
            s = X[m].T @ resid[m]
            meat += np.outer(s, s)
        G = len(uniq)
        N, K = X.shape
        corr = (G / (G - 1.0)) * ((N - 1.0) / (N - K)) if G > 1 and N > K else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        tstat = float(slope / se) if np.isfinite(se) and se > 0 else None

    main = {
        "name": "slope of 5-bar excess return on forecast (in-regime grid)",
        "value": slope,
        "statistic": {"name": "t of slope, day-clustered errors", "value": tstat} if tstat is not None else None,
        "threshold": "slope > 0 with t >= 2 (and supporting check) to confirm; slope < 0 with t <= -2 to reject",
    }

    if n_pos < 100 or n_days_pos < 30:
        status = "not observable"
        decided = (
            "The plan's minimum of 100 grid cases with forecast > 0 over at least 30 distinct days "
            f"is not reached ({n_pos} cases on {n_days_pos} days)."
        )
    elif slope is None or tstat is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tstat >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope is positive with t >= 2 and the mean excess return on forecast > 0 bars is above 0."
        else:
            status = "inconclusive"
            decided = "The slope is positive with t >= 2 but the supporting check fails, which the plan calls inconclusive."
    elif slope < 0 and tstat <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The slope's |t| is below 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
