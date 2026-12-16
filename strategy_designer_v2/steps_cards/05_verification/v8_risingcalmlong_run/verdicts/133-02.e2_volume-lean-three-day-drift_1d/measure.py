import numpy as np
import pandas as pd


def _ols_t(y, X):
    """OLS with intercept; returns (slope of first regressor, its t, n) or (None, None, n)."""
    y = np.asarray(y, dtype=float)
    X = np.asarray(X, dtype=float)
    if X.ndim == 1:
        X = X[:, None]
    n = len(y)
    A = np.column_stack([np.ones(n), X])
    k = A.shape[1]
    if n <= k:
        return None, None, n
    try:
        XtX_inv = np.linalg.inv(A.T @ A)
    except np.linalg.LinAlgError:
        return None, None, n
    beta = XtX_inv @ (A.T @ y)
    resid = y - A @ beta
    s2 = float(resid @ resid) / (n - k)
    var = s2 * XtX_inv[1, 1]
    if not np.isfinite(var) or var <= 0:
        return float(beta[1]), None, n
    return float(beta[1]), float(beta[1] / np.sqrt(var)), n


def _raw_lean_from_prices(df, period=20):
    """ln(mean volume of up days / mean volume of down days) over the last `period` bars, inside one window."""
    close = df["close"].astype(float).values
    vol = df["volume"].astype(float).values
    out = np.full(len(df), np.nan)
    for t in range(period, len(df)):
        c = close[t - period:t + 1]
        v = vol[t - period + 1:t + 1]
        d = np.diff(c)
        up = v[d > 0]
        dn = v[d < 0]
        if len(up) == 0 or len(dn) == 0:
            continue
        mu, md = up.mean(), dn.mean()
        if mu > 0 and md > 0:
            out[t] = np.log(mu / md)
    return out


def measure(bars):
    H = 3
    raw_col = "debug_info.components.updown_vol.last_history_value"

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin in sorted(bars):
        for w in sorted(bars[coin]):
            df = bars[coin][w].reset_index(drop=True)
            if len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            raw = (pd.to_numeric(df[raw_col], errors="coerce").values
                   if raw_col in df.columns else np.full(len(df), np.nan))
            if np.isnan(raw[(~np.isnan(fc)) & (fc != 0)]).any():
                recomputed = _raw_lean_from_prices(df, 20)
                raw = np.where(np.isnan(raw), recomputed, raw)
            active = (~np.isnan(fc)) & (fc != 0)
            n_active += int(active.sum())
            situ = (~np.isnan(raw)) & (raw > 0)
            n_agree += int((active & situ & (fc > 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of 3-day forward return minus coin's mean 3-day return on the recorded forecast, rising calm grid coin-days"
    main_thr = "confirm: slope > 0 with t >= 2.0 (and supporting check passes); reject: slope < 0 with t <= -2.0"
    sup_name = "forecast slope with controls 20-day return and 20-day up-day count: positive with t >= 1.5"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a nonzero forecast are long bars with a positive raw "
                           "up/down mean-volume log ratio, so the config does not take the long side on the "
                           "plan's heavier-up-day-volume situation."
                           if n_active > 0 else
                           "The record has no bar with a nonzero forecast, so no bar takes the plan's situation."),
            "reading": "The situation is a positive raw log up/down mean-volume ratio with a long (positive) forecast; the regime is not part of this check.",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin in sorted(bars):
        # coin's mean 3-day return over all windows, on the non-overlapping grid
        all_rets = []
        per_window = []
        for w in sorted(bars[coin]):
            df = bars[coin][w].reset_index(drop=True)
            if len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            n = len(df)
            grid = np.arange(0, n, H)
            fwd = np.full(len(grid), np.nan)
            for i, t in enumerate(grid):
                if t + H < n and close[t] > 0:
                    fwd[i] = close[t + H] / close[t] - 1.0
            all_rets.extend(fwd[~np.isnan(fwd)].tolist())
            per_window.append((df, close, grid, fwd))
        if len(all_rets) == 0:
            continue
        drift = float(np.mean(all_rets))
        for df, close, grid, fwd in per_window:
            fc = pd.to_numeric(df["forecast"], errors="coerce").values.astype(float)
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            for i, t in enumerate(grid):
                if not (rt[t] == "rising" and ra[t] == "calm"):
                    continue
                if np.isnan(fwd[i]) or np.isnan(fc[t]):
                    continue
                if t >= 20 and close[t - 20] > 0:
                    r20 = close[t] / close[t - 20] - 1.0
                    d = np.diff(close[t - 20:t + 1])
                    ups = float(np.sum(d > 0))
                else:
                    r20, ups = np.nan, np.nan
                rows.append((fwd[i] - drift, fc[t], r20, ups))

    data = np.array(rows, dtype=float) if rows else np.empty((0, 4))
    n_grid = int(len(data))
    n_pos = int((data[:, 1] > 0).sum()) if n_grid else 0
    counts = {"grid coin-days in rising calm": n_grid,
              "grid coin-days in rising calm with forecast above 0": n_pos}

    reading = ("Grid coin-days are the bars at positions 0,3,6,... of each window in rising calm with a 3-bar "
               "forward return inside the window (counted for the minimums too), the coin's mean is over that grid "
               "on all its windows, the regressions are OLS with an intercept, the controls use close[t]/close[t-20]-1 "
               "and the count of up closes among the last 20 day-to-day changes (rows lacking 20 prior bars left out "
               "of the controlled regression), and a minimum not reached gives 'not observable'.")

    if n_grid < 150 or n_pos < 60:
        which = ("at least 150 grid coin-days in rising calm" if n_grid < 150
                 else "at least 60 of them with a forecast above 0")
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": {"name": sup_name, "value": None, "passed": None},
            "counts": counts,
            "decided_by": f"The plan's minimum count was not reached: it needs {which}.",
            "reading": reading,
        }

    y = data[:, 0]
    slope, t_main, _ = _ols_t(y, data[:, 1])

    ctrl = data[~np.isnan(data[:, 2]) & ~np.isnan(data[:, 3])]
    slope_c, t_c, n_c = (None, None, 0)
    if len(ctrl) > 4:
        slope_c, t_c, n_c = _ols_t(ctrl[:, 0], ctrl[:, 1:4])
    sup_passed = bool(slope_c is not None and t_c is not None and slope_c > 0 and t_c >= 1.5)
    counts["grid coin-days in controlled regression"] = int(n_c)

    if slope is None or t_main is None:
        status = "inconclusive"
        decided = "The main slope's t could not be computed (no variation in the forecast), so neither the confirm nor the reject rule is met."
    elif slope > 0 and t_main >= 2.0 and sup_passed:
        status = "confirmed"
        decided = "Confirm rule: the main slope is positive with t >= 2.0 and the controlled slope is positive with t >= 1.5."
    elif slope < 0 and t_main <= -2.0:
        status = "rejected"
        decided = "Reject rule: the main slope is negative with t <= -2.0."
    elif t_main >= 2.0:
        status = "inconclusive"
        decided = "Inconclusive rule: the main t is >= 2.0 but the controlled slope fails the check (positive with t >= 1.5)."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: the main t lies between -2.0 and 2.0."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name,
                         "value": slope,
                         "statistic": ({"name": "OLS slope t", "value": t_main} if t_main is not None else None),
                         "threshold": main_thr},
        "supporting_check": {"name": sup_name, "value": t_c, "passed": sup_passed},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
