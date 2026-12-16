import numpy as np
import pandas as pd


def _ols(y, X):
    """OLS with intercept. Returns (coefs, t-stats) for the non-intercept columns, or (None, None)."""
    y = np.asarray(y, dtype=float)
    X = np.asarray(X, dtype=float)
    if X.ndim == 1:
        X = X[:, None]
    n, k = X.shape
    A = np.column_stack([np.ones(n), X])
    if n <= k + 1:
        return None, None
    if np.linalg.matrix_rank(A) < k + 1:
        return None, None
    beta, _, _, _ = np.linalg.lstsq(A, y, rcond=None)
    resid = y - A @ beta
    dof = n - (k + 1)
    s2 = float(resid @ resid) / dof
    try:
        cov = s2 * np.linalg.inv(A.T @ A)
    except np.linalg.LinAlgError:
        return None, None
    se = np.sqrt(np.diag(cov))
    with np.errstate(divide="ignore", invalid="ignore"):
        t = beta / se
    return beta[1:], t[1:]


def _updown_log_ratio(df, period=20):
    """Recompute the 20-bar log ratio of up-day to down-day mean volume, inside one window."""
    close = df["close"].astype(float).values
    vol = df["volume"].astype(float).values
    n = len(df)
    out = np.full(n, np.nan)
    chg = np.full(n, np.nan)
    chg[1:] = close[1:] - close[:-1]
    for i in range(period, n):
        c = chg[i - period + 1:i + 1]
        v = vol[i - period + 1:i + 1]
        up = v[c > 0]
        dn = v[c < 0]
        if len(up) == 0 or len(dn) == 0:
            continue
        mu, md = up.mean(), dn.mean()
        if mu > 0 and md > 0:
            out[i] = np.log(mu / md)
    return out


def measure(bars):
    H = 5
    RISE_RAW = "debug_info.components.rise20.last_history_value"
    VOL_RAW = "debug_info.components.updown_vol.last_history_value"
    RISE_PP = "debug_info.components.rise20.post_pipeline_value"
    VOL_PP = "debug_info.components.updown_vol.post_pipeline_value"

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            close = df["close"].astype(float)
            rise = (pd.to_numeric(df[RISE_RAW], errors="coerce").values
                    if RISE_RAW in df.columns else np.full(len(df), np.nan))
            volr = (pd.to_numeric(df[VOL_RAW], errors="coerce").values
                    if VOL_RAW in df.columns else np.full(len(df), np.nan))
            # Fall back to a recomputation from prices where a raw value is not recorded.
            rise_re = (close / close.shift(20) - 1.0).values
            rise = np.where(np.isnan(rise), rise_re, rise)
            if np.isnan(volr).any():
                volr = np.where(np.isnan(volr), _updown_log_ratio(df), volr)
            active = (~np.isnan(fc)) & (fc != 0)
            # Situation (as adapted): the mean of the two clipped, scaled parts is positive
            # when the 20-bar rise is positive or the up/down log volume ratio is positive.
            situ = (np.nan_to_num(rise, nan=0.0) > 0) | (np.nan_to_num(volr, nan=0.0) > 0)
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc > 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of excess 5-bar forward return on the forecast, rising calm bars, non-overlapping 5-bar grid"
    threshold = "confirm t >= 2 (with volume coefficient > 0); reject t <= -2; at least 100 non-overlapping in-regime cases"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars where the 20-bar rise "
                           "or the up/down volume log ratio is positive"
                           if n_active > 0 else "The forecast is never non-zero, so the config never takes the plan's position."),
            "reading": "The situation is read as the averaged clipped parts being positive, i.e. a positive 20-bar rise or a positive up/down volume log ratio, on the long side.",
        }

    # ---------- 2. Criterion ----------
    # Coin's mean 5-bar return over all windows (holding), on the non-overlapping grid of every window.
    hold_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = df["close"].astype(float).values
            for i in range(0, len(c) - H, H):
                if c[i] > 0 and np.isfinite(c[i]) and np.isfinite(c[i + H]):
                    rets.append(c[i + H] / c[i] - 1.0)
        hold_mean[coin] = float(np.mean(rets)) if rets else np.nan

    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            rpp = (pd.to_numeric(df[RISE_PP], errors="coerce").values
                   if RISE_PP in df.columns else np.full(len(df), np.nan))
            vpp = (pd.to_numeric(df[VOL_PP], errors="coerce").values
                   if VOL_PP in df.columns else np.full(len(df), np.nan))
            tr = df["regime_trend"].astype(str).values
            ag = df["regime_agitation"].astype(str).values
            for i in range(0, len(c) - H, H):
                if tr[i] != "rising" or ag[i] != "calm":
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                if not np.isfinite(hold_mean.get(coin, np.nan)):
                    continue
                ex = c[i + H] / c[i] - 1.0 - hold_mean[coin]
                rows.append((ex, fc[i], rpp[i], vpp[i]))

    arr = np.array(rows, dtype=float) if rows else np.empty((0, 4))
    main_mask = np.isfinite(arr[:, 0]) & np.isfinite(arr[:, 1]) if len(arr) else np.array([], dtype=bool)
    n_cases = int(main_mask.sum())

    slope, slope_t = None, None
    if n_cases >= 3:
        b, t = _ols(arr[main_mask, 0], arr[main_mask, 1])
        if b is not None and np.isfinite(t[0]):
            slope, slope_t = float(b[0]), float(t[0])

    sup_mask = (np.isfinite(arr[:, 0]) & np.isfinite(arr[:, 2]) & np.isfinite(arr[:, 3])) if len(arr) else np.array([], dtype=bool)
    n_sup = int(sup_mask.sum())
    vol_coef = None
    if n_sup >= 4:
        b2, _ = _ols(arr[sup_mask, 0], arr[sup_mask, 2:4])
        if b2 is not None:
            vol_coef = float(b2[1])
    sup_passed = None if vol_coef is None else bool(vol_coef > 0)

    counts = {"non-overlapping in-regime cases": n_cases,
              "cases with both components recorded (supporting check)": n_sup}

    if n_cases < 100:
        status = "not observable"
        decided = f"Only {n_cases} non-overlapping rising-calm cases, below the plan's minimum of 100."
    elif slope_t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in the forecast), so neither the confirm nor the reject rule is met."
    elif slope_t >= 2 and sup_passed is True:
        status = "confirmed"
        decided = "The slope has t >= 2 and the volume coefficient is above 0."
    elif slope_t <= -2:
        status = "rejected"
        decided = "The slope has t <= -2."
    elif slope_t >= 2:
        status = "inconclusive"
        decided = "The slope has t >= 2 but the volume coefficient is at or below 0 (or not computable)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": None if slope_t is None else {"name": "OLS slope t", "value": slope_t},
                         "threshold": threshold},
        "supporting_check": {"name": "up/down volume coefficient in joint regression on both post_pipeline values",
                             "value": vol_coef, "passed": sup_passed},
        "counts": counts,
        "decided_by": decided,
        "reading": ("Cases are the rising-calm bars (read from regime_trend and regime_agitation) on each window's grid "
                    "0, 5, 10, ... with a 5-bar return inside the window, pooled over coins in one OLS with intercept; "
                    "holding is each coin's mean 5-bar return on the same grid over all its windows; bars with a missing "
                    "post_pipeline_value are left out of the supporting regression."),
    }
