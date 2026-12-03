import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.week_rise.last_history_value"
    H = 10
    PERIOD = 5

    def _to_ts(s):
        if np.issubdtype(s.dtype, np.number):
            unit = "ms" if np.nanmax(np.abs(s.values.astype(float))) > 1e11 else "s"
            return pd.to_datetime(s, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    # ---------------- 1. situation check ----------------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            recomputed = close / close.shift(PERIOD) - 1.0  # inside the window only
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
                raw = raw.where(raw.notna(), recomputed)
            else:
                raw = recomputed
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            ok = active & raw.notna() & (np.sign(raw) == np.sign(fc)) & (raw != 0)
            n_agree += int(ok.sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    main_name = "slope of 10-bar forward excess return (minus coin drift) on forecast, rising-calm grid bars"
    main_thr = "confirm: slope > 0 with t >= 2 (and top-minus-bottom third > 0); reject: slope < 0 with t <= -2"
    sup_name = "top third minus bottom third of forecast: mean excess 10-bar return"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"grid cases": None, "distinct days": None},
            "decided_by": (f"Only {agreement:.1%} of the active bars have a forecast whose sign matches the sign of the "
                           f"raw 5-bar return (long after a rising week, short after a falling week), under the 90% required."),
            "reading": "The situation is every bar with a raw 5-bar return (recorded, or recomputed from closes inside the window when missing), the expected side being the sign of that return.",
        }

    # ---------------- 2. criterion ----------------
    rows = []
    for coin, wins in bars.items():
        all_fwd = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = _to_ts(df["timestamp"])
            trend = df["regime_trend"].astype(str).values
            agit = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_fwd.append(r)
                if trend[i] == "rising" and agit[i] == "calm" and np.isfinite(fc[i]):
                    coin_rows.append((ts.iloc[i].floor("D"), float(fc[i]), r))
        if not all_fwd:
            continue
        drift = float(np.mean(all_fwd))
        for d, f, r in coin_rows:
            rows.append((d, f, r - drift))

    n_cases = len(rows)
    days = sorted(set(r[0] for r in rows))
    n_days = len(days)
    counts = {"grid cases": int(n_cases), "distinct days": int(n_days)}
    reading = ("Cases are every rising-calm bar (regime_trend 'rising', regime_agitation 'calm') on each window's 10-bar grid "
               "with a full 10-bar forward return, forecast 0 included; drift is the coin's mean 10-bar grid return over all its "
               "windows and bars; the slope is from OLS with intercept and day-clustered standard errors (CR1 small-sample "
               "correction); the thirds are the floor(n/3) lowest and highest forecasts after a stable sort.")

    if n_cases < 100 or n_days < 50:
        which = []
        if n_cases < 100:
            which.append(f"{n_cases} grid cases (< 100)")
        if n_days < 50:
            which.append(f"{n_days} distinct days (< 50)")
        return {
            "status": "not observable",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": {"name": sup_name, "value": None, "passed": None},
            "counts": counts,
            "decided_by": "The plan's minimum is not reached: " + " and ".join(which) + ".",
            "reading": reading,
        }

    d_arr = np.array([r[0] for r in rows])
    x = np.array([r[1] for r in rows], dtype=float)
    y = np.array([r[2] for r in rows], dtype=float)
    X = np.column_stack([np.ones_like(x), x])
    XtX = X.T @ X
    slope = None
    t_val = None
    try:
        XtX_inv = np.linalg.inv(XtX)
        beta = XtX_inv @ X.T @ y
        e = y - X @ beta
        meat = np.zeros((2, 2))
        codes = pd.factorize(pd.Series(d_arr))[0]
        G = codes.max() + 1
        for g in range(G):
            m = codes == g
            s = X[m].T @ e[m]
            meat += np.outer(s, s)
        N, K = X.shape
        corr = (G / (G - 1.0)) * ((N - 1.0) / (N - K)) if G > 1 and N > K else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        slope = float(beta[1])
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        t_val = float(slope / se) if np.isfinite(se) and se > 0 else None
    except np.linalg.LinAlgError:
        pass

    order = np.argsort(x, kind="mergesort")
    k = n_cases // 3
    diff = None
    if k > 0:
        bottom = y[order[:k]]
        top = y[order[-k:]]
        diff = float(top.mean() - bottom.mean())
    sup_pass = None if diff is None else bool(diff > 0)

    if slope is not None and t_val is not None and slope > 0 and t_val >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "Confirm rule met: the slope is positive with t >= 2 and the top-minus-bottom third difference is above 0."
        else:
            status = "inconclusive"
            decided = "Inconclusive rule: positive slope with t >= 2 but the top-minus-bottom third difference is not above 0."
    elif slope is not None and t_val is not None and slope < 0 and t_val <= -2:
        status = "rejected"
        decided = "Reject rule met: the slope is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: the slope's t is between -2 and 2 (or could not be computed)."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": None if t_val is None else {"name": "day-clustered OLS slope t", "value": t_val},
                         "threshold": main_thr},
        "supporting_check": {"name": sup_name, "value": diff, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
