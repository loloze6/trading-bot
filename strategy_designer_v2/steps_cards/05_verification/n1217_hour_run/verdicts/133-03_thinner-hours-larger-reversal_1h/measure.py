import numpy as np
import pandas as pd


def _ols(y, X):
    """OLS with intercept already in X. Returns (coefs, t-stats) or (None, None)."""
    n, k = X.shape
    if n <= k:
        return None, None
    try:
        XtX_inv = np.linalg.inv(X.T @ X)
    except np.linalg.LinAlgError:
        return None, None
    beta = XtX_inv @ (X.T @ y)
    resid = y - X @ beta
    s2 = float(resid @ resid) / (n - k)
    se = np.sqrt(np.clip(np.diag(XtX_inv) * s2, 0.0, None))
    with np.errstate(divide="ignore", invalid="ignore"):
        t = np.where(se > 0, beta / se, np.nan)
    return beta, t


def measure(bars):
    H = 8
    P = 4
    W = 720
    RAW = "debug_info.components.quiet_rev.last_history_value"

    # ---------------- 1. Situation check ----------------
    n_active = 0
    n_agree = 0
    coin_rows = {}  # coin -> list of per-window grid frames

    for coin in sorted(bars.keys()):
        wins = bars[coin]
        frames = []
        for w in sorted(wins.keys(), key=lambda s: int(str(s).lstrip("w")) if str(s).lstrip("w").isdigit() else str(s)):
            df = wins[w]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = (pd.to_numeric(df[RAW], errors="coerce").to_numpy(dtype=float)
                   if RAW in df.columns else np.full(len(df), np.nan))
            n = len(df)

            # 4-bar past return inside the window
            ret4 = np.full(n, np.nan)
            if n > P:
                ret4[P:] = close[P:] / close[:-P] - 1.0

            # expected side: against the past 4-bar move; fallback to raw sign where ret4 unavailable
            exp_side = -np.sign(ret4)
            fb = np.isnan(ret4)
            exp_side[fb] = np.sign(raw[fb])  # raw already = -(move) x positive quietness
            exp_side = np.where(np.isnan(exp_side), 0.0, exp_side)

            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & (exp_side != 0) & (np.sign(fc) == exp_side)).sum())

            # ---------------- grid for the criterion ----------------
            idx = np.arange(0, n, H)
            fwd = np.full(len(idx), np.nan)
            ok = idx + H < n
            fwd[ok] = close[idx[ok] + H] / close[idx[ok]] - 1.0

            # plain scaled reversal: -(ret4)/(mean |ret4| over 720 bars ending at t), needs 724 prior bars
            abs4 = pd.Series(np.abs(ret4))
            mabs = abs4.rolling(W, min_periods=W).mean().to_numpy()
            plain = np.full(n, np.nan)
            elig = np.arange(n) >= (W + P)
            with np.errstate(divide="ignore", invalid="ignore"):
                vals = -ret4 / mabs
            vals[~np.isfinite(vals)] = np.nan
            plain[elig] = vals[elig]

            frames.append(pd.DataFrame({
                "fwd": fwd,
                "fc": fc[idx],
                "raw": raw[idx],
                "plain": plain[idx],
            }))
        if frames:
            coin_rows[coin] = pd.concat(frames, ignore_index=True)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading = ("Situation side taken as the opposite of the sign of the past 4-bar close-to-close return within the "
               "window (raw value's sign on the first 4 rows); drift is the coin's mean 8-bar return on the "
               "non-overlapping grid of all its windows; the main regression uses every grid bar with a forward return "
               "(forecast 0 included) with intercept and OLS t; the plain reversal's 720-bar mean absolute 4-bar return "
               "includes bar t; the 500-case minimum is applied to the main grid cases.")

    main_name = "OLS slope of drift-adjusted 8-bar forward return on forecast, pooled grid"
    main_thr = "confirm: slope > 0 with t >= 2 and check passes; reject: slope < 0 with t <= -2 or raw coefficient t <= -2"
    sup_name = "t of raw value coefficient in regression of drift-adjusted 8-bar return on raw value and plain reversal"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast have it signed against the past "
                           "4-bar move, as the plan's Fidelity (opposite move) requires."),
            "reading": reading,
        }

    # ---------------- 2. Criterion ----------------
    pooled = []
    for coin, d in coin_rows.items():
        d = d.copy()
        drift = d["fwd"].mean()  # coin's mean 8-bar return over all windows (grid)
        d["y"] = d["fwd"] - drift
        pooled.append(d)
    allg = pd.concat(pooled, ignore_index=True) if pooled else pd.DataFrame(columns=["y", "fc", "raw", "plain"])

    m = allg.dropna(subset=["y", "fc"])
    n_main = int(len(m))
    slope, t_main = None, None
    if n_main >= 3:
        beta, t = _ols(m["y"].to_numpy(float), np.column_stack([np.ones(n_main), m["fc"].to_numpy(float)]))
        if beta is not None:
            slope, t_main = float(beta[1]), (float(t[1]) if np.isfinite(t[1]) else None)

    s = allg.dropna(subset=["y", "raw", "plain"])
    n_sup = int(len(s))
    t_raw = None
    if n_sup >= 4:
        beta, t = _ols(s["y"].to_numpy(float),
                       np.column_stack([np.ones(n_sup), s["raw"].to_numpy(float), s["plain"].to_numpy(float)]))
        if beta is not None and np.isfinite(t[1]):
            t_raw = float(t[1])
    sup_passed = None if t_raw is None else bool(t_raw >= 2)

    counts = {"independent grid cases": n_main, "supporting check grid cases": n_sup, "active bars": int(n_active)}

    if n_main < 500:
        status = "not observable"
        decided = f"Only {n_main} independent grid cases, below the plan's minimum of 500."
    elif (slope is not None and t_main is not None and slope < 0 and t_main <= -2) or (t_raw is not None and t_raw <= -2):
        status = "rejected"
        if slope is not None and t_main is not None and slope < 0 and t_main <= -2:
            decided = "Reject: the main slope is negative with t <= -2 (moves continue)."
        else:
            decided = "Reject: the raw value's coefficient in the supporting check has t <= -2 (quiet-hour moves reverse less)."
    elif slope is not None and t_main is not None and slope > 0 and t_main >= 2 and sup_passed:
        status = "confirmed"
        decided = "Confirm: the main slope is positive with t >= 2 and the raw value's coefficient has t >= 2."
    else:
        status = "inconclusive"
        if slope is not None and t_main is not None and slope > 0 and t_main >= 2:
            decided = "Inconclusive: main t >= 2 but the supporting check's t is not >= 2."
        else:
            decided = "Inconclusive: the main t is between -2 and 2 and no reject rule is met."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": ({"name": "OLS t of slope", "value": t_main} if t_main is not None else None),
                         "threshold": main_thr},
        "supporting_check": {"name": sup_name, "value": t_raw, "passed": sup_passed},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
