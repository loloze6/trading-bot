import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.swing_calm.last_history_value"
    H = 10
    T_THR = 2.0
    MIN_DAYS = 30

    def to_day(ts):
        s = pd.Series(ts)
        if pd.api.types.is_numeric_dtype(s):
            unit = "ms" if s.dropna().abs().median() > 1e11 else "s"
            dt = pd.to_datetime(s, unit=unit, utc=True)
        else:
            dt = pd.to_datetime(s, utc=True)
        return dt.dt.strftime("%Y-%m-%d").values

    # ---------- 1. situation check ----------
    # Fidelity: the coin's own 30-day swing against its prior-year swing (raw = ratio - 1);
    # the expected side is long when the swing is below its usual (raw < 0), short when above (raw > 0).
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce")
            raw = (pd.to_numeric(df[RAW], errors="coerce") if RAW in df.columns
                   else pd.Series(np.nan, index=df.index))
            active = f.notna() & (f != 0)
            n_active += int(active.sum())
            ok = active & raw.notna() & (raw != 0) & (np.sign(f) == -np.sign(raw))
            n_agree += int(ok.sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of forward 10-bar return minus the coin's normal drift on the forecast"
    thr_text = "confirm if slope > 0 with t >= 2; reject if slope < 0 with t <= -2; else inconclusive"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr_text},
            "supporting_check": None,
            "counts": {"independent grid cases (days) inside the regime": None,
                       "active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast have the sign opposite to the "
                           "raw recent-to-prior swing ratio (long below usual swing, short above)"
                           if n_active > 0 else "No bar with a non-zero forecast in the record."),
            "reading": "Situation bars are those with a recorded raw swing ratio whose negated sign equals the forecast's sign.",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        grid_all = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            f = pd.to_numeric(df["forecast"], errors="coerce").values
            days = to_day(df["timestamp"])
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_all.append(r)
                if rt[i] == "rising" and ra[i] == "calm" and np.isfinite(f[i]):
                    coin_rows.append((days[i], float(f[i]), r))
        if not grid_all:
            continue
        drift = float(np.mean(grid_all))
        for d, fc, r in coin_rows:
            rows.append((d, fc, r - drift))

    n_cases = len(rows)
    n_days = len(set(r[0] for r in rows)) if rows else 0
    counts = {"independent grid cases (days) inside the regime": int(n_days),
              "grid cases (coin-days) inside the regime": int(n_cases)}
    reading = ("Regime bars are regime_trend == 'rising' and regime_agitation == 'calm' at the grid bar; "
               "the drift is the coin's mean 10-bar return on the grid of all its windows; the slope is a pooled "
               "OLS (with intercept) of excess return on forecast over all regime grid cases, its t uses "
               "day-clustered (CR1) standard errors so cases of the same day are taken together.")

    if n_days < MIN_DAYS:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr_text},
            "supporting_check": None,
            "counts": counts,
            "decided_by": f"Fewer than {MIN_DAYS} independent grid cases (days) inside the regime ({n_days}).",
            "reading": reading,
        }

    d = np.array([r[0] for r in rows])
    x = np.array([r[1] for r in rows], dtype=float)
    y = np.array([r[2] for r in rows], dtype=float)
    X = np.column_stack([np.ones_like(x), x])
    XtX = X.T @ X
    if np.linalg.matrix_rank(XtX) < 2:
        return {
            "status": "inconclusive",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr_text},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "The forecast does not vary over the regime grid cases, so no slope can be estimated.",
            "reading": reading,
        }
    XtX_inv = np.linalg.inv(XtX)
    beta = XtX_inv @ X.T @ y
    resid = y - X @ beta
    meat = np.zeros((2, 2))
    uniq, inv = np.unique(d, return_inverse=True)
    G = len(uniq)
    for g in range(G):
        m = inv == g
        s = X[m].T @ resid[m]
        meat += np.outer(s, s)
    N, K = X.shape
    adj = (G / (G - 1.0)) * ((N - 1.0) / (N - K)) if (G > 1 and N > K) else 1.0
    V = adj * XtX_inv @ meat @ XtX_inv
    se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
    slope = float(beta[1])
    t = float(slope / se) if np.isfinite(se) and se > 0 else float("nan")

    if np.isfinite(t) and slope > 0 and t >= T_THR:
        status = "confirmed"
        decided = f"The slope is positive with t = {t:.2f} >= 2 over {n_days} days: the excess rise grows as the swing gets lower."
    elif np.isfinite(t) and slope < 0 and t <= -T_THR:
        status = "rejected"
        decided = f"The slope is negative with t = {t:.2f} <= -2 over {n_days} days: lower swing is followed by a smaller excess rise."
    else:
        status = "inconclusive"
        decided = f"The slope has |t| < 2 (t = {t:.2f}) over {n_days} days."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name,
                         "value": slope,
                         "statistic": {"name": "slope t (day-clustered OLS)", "value": t if np.isfinite(t) else None},
                         "threshold": thr_text},
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
