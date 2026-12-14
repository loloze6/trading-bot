import numpy as np
import pandas as pd


def measure(bars):
    H = 20
    RAW = "debug_info.components.depth_below_high.last_history_value"
    POST = "debug_info.components.depth_below_high.post_pipeline_value"

    # ---------- 1. Situation check: active bars must be below the 60-day closing high, on the short side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            # recompute the distance only where the component was not recorded (inside the window only)
            recomputed = close / close.rolling(60, min_periods=1).max() - 1.0
            raw = pd.to_numeric(df[RAW], errors="coerce") if RAW in df.columns else pd.Series(np.nan, index=df.index)
            raw = raw.where(raw.notna(), recomputed)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            active = fc != 0
            n_active += int(active.sum())
            situation = raw < 0  # close sits below its highest close of the past 60 days
            n_agree += int((active & situation & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.90)
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("the active bars are not, in at least 90 % of cases, bars where the close sits below its "
                           "60-day closing high with a short forecast"
                           if n_active > 0 else "the record has no active bar, so the forecast's situation cannot be checked"),
            "reading": "the situation is a close strictly below its 60-day closing high (raw distance < 0, recomputed from closes inside the window where not recorded) and the side is short; the regime is not part of this check.",
        }

    # ---------- 2. Criterion ----------
    # coin mean 20-day return over all windows: non-overlapping grid of every window, all bars
    cases = []  # (coin, window, day, excess, forecast)
    for coin, wins in bars.items():
        all_rets = []
        per_window = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            n = len(df)
            for p in range(0, n - H, H):
                c0, c1 = close[p], close[p + H]
                if np.isfinite(c0) and np.isfinite(c1) and c0 > 0:
                    r = c1 / c0 - 1.0
                    all_rets.append(r)
                    per_window.append((w, df, p, r))
        if not all_rets:
            continue
        coin_mean = float(np.mean(all_rets))
        for w, df, p, r in per_window:
            if str(df.loc[p, "regime_trend"]) != "falling":
                continue
            if POST not in df.columns:
                continue
            f = pd.to_numeric(pd.Series([df.loc[p, POST]]), errors="coerce").iloc[0]
            if not np.isfinite(f):
                continue
            day = pd.Timestamp(df.loc[p, "timestamp"]).floor("D")
            cases.append((coin, str(w), day, r - coin_mean, float(f)))

    n_cases = len(cases)
    n_windows = len(set(c[1] for c in cases))
    counts = {"grid cases in the falling regime": int(n_cases), "windows": int(n_windows)}
    reading = ("grid cases are rows 0, 20, 40, ... of each window with a 20-bar forward close inside it, kept when regime_trend "
               "is 'falling' and post_pipeline_value is recorded; the coin's mean is the mean of its grid 20-day returns over "
               "all windows and regimes; 'pooled by day' is a least-squares slope with standard errors clustered by calendar "
               "day; '10 windows' counts distinct window labels across coins; a minimum not reached gives 'not observable'.")

    main_name = "t of the slope of 20-day excess return on the forecast, falling-regime grid, days pooled"
    thr = "confirm: slope > 0 with t >= 2 (and supporting check); reject: slope < 0 with t <= -2; else inconclusive"

    if n_cases < 30 or n_windows < 10:
        return {
            "status": "not observable",
            "situation_check": {"agreement": float(agreement), "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "the plan's minimum of 30 grid cases in the falling regime over at least 10 windows is not reached.",
            "reading": reading,
        }

    y = np.array([c[3] for c in cases], dtype=float)
    f = np.array([c[4] for c in cases], dtype=float)
    days = np.array([c[2].value for c in cases])
    X = np.column_stack([np.ones(n_cases), f])
    XtX = X.T @ X
    slope = None
    t_val = None
    if np.linalg.matrix_rank(XtX) == 2:
        XtX_inv = np.linalg.inv(XtX)
        beta = XtX_inv @ (X.T @ y)
        e = y - X @ beta
        uniq = np.unique(days)
        G = len(uniq)
        meat = np.zeros((2, 2))
        for d in uniq:
            m = days == d
            s = X[m].T @ e[m]
            meat += np.outer(s, s)
        k = 2
        corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - k)) if G > 1 and n_cases > k else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        t_val = float(slope / se) if np.isfinite(se) and se > 0 else None
        counts["days"] = int(G)

    deep = f <= -10
    n_deep = int(deep.sum())
    counts["grid cases with forecast at or below -10"] = n_deep
    deep_mean = float(np.mean(y[deep])) if n_deep > 0 else None
    sup_pass = (deep_mean < 0) if deep_mean is not None else None
    supporting = {"name": "mean 20-day excess return on grid cases with forecast <= -10",
                  "value": deep_mean, "passed": sup_pass}

    if t_val is None:
        status = "inconclusive"
        decided = "the slope's t could not be computed (no spread in the forecast), so neither the confirm nor the reject rule is met."
    elif slope > 0 and t_val >= 2:
        if sup_pass is True:
            status = "confirmed"
            decided = "the slope is positive with t >= 2 and the mean excess return at forecast <= -10 is below zero."
        else:
            status = "inconclusive"
            decided = "the slope is positive with t >= 2 but the supporting check fails, which the plan calls inconclusive."
    elif slope < 0 and t_val <= -2:
        status = "rejected"
        decided = "the slope is negative with t <= -2: deeper below the high is followed by higher excess returns."
    else:
        status = "inconclusive"
        decided = "|t| < 2: the slope meets neither the confirm nor the reject rule."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {"name": main_name,
                         "value": t_val,
                         "statistic": ({"name": "slope t, clustered by day", "value": t_val} if t_val is not None else None),
                         "threshold": thr},
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
