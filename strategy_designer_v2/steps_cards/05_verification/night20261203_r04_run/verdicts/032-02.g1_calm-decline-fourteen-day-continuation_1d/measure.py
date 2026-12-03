import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    RAW = "debug_info.components.fall14.last_history_value"
    POST = "debug_info.components.fall14.post_pipeline_value"

    def to_time(s):
        if pd.api.types.is_numeric_dtype(s):
            return pd.to_datetime(s, unit="ms", utc=True)
        return pd.to_datetime(s, utc=True)

    # ---------- 1. situation check: 14-bar fall -> short ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            # recompute the 14-bar percent return from prices where not recorded (inside the window only)
            recomputed = (close / close.shift(14) - 1.0) * 100.0
            raw = raw.where(raw.notna(), recomputed)
            active = fc != 0
            situation = raw < 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of 3-bar excess return on fall depth (-post_pipeline_value of fall14)"
    threshold = "confirm: slope < 0 with day-clustered t <= -2 and supporting check passes; reject: slope > 0 with t >= +2"
    reading = ("Situation check uses only the 14-bar fall (raw fall14 < 0) on the short side, the regime being checked by code; "
               "cases are grid bars (positions 0,3,6,... of each window) with forecast < 0 and regime_trend == 'falling' and "
               "regime_agitation == 'calm' and a close 3 bars later in the same window; the coin's mean 3-bar return is the mean "
               "over its grid returns of all windows; the t uses CR1 day-clustered standard errors (days = UTC dates); the plan's "
               "'fewer than 30 cases or days' rule is applied as the minimum counts, giving 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"independent cases": 0, "distinct days": 0},
            "decided_by": ("Fewer than 90 % of the active bars are short bars after a 14-bar fall: the config's forecast "
                           "does not follow the plan's situation and side." if agreement is not None else
                           "No active bar in the record: the config never takes the plan's position."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        grid_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            post = pd.to_numeric(df[POST], errors="coerce").values if POST in df.columns else np.full(len(df), np.nan)
            trend = df["regime_trend"].astype(str).values
            agit = df["regime_agitation"].astype(str).values
            ts = to_time(df["timestamp"])
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                r = close[i + H] / close[i] - 1.0
                if not np.isfinite(r):
                    continue
                grid_rets.append(r)
                if fc[i] < 0 and trend[i] == "falling" and agit[i] == "calm" and np.isfinite(post[i]):
                    coin_rows.append({"ret": r, "depth": -post[i], "day": ts.iloc[i].strftime("%Y-%m-%d")})
        if grid_rets and coin_rows:
            mu = float(np.mean(grid_rets))
            for d in coin_rows:
                d["excess"] = d["ret"] - mu
                rows.append(d)

    n_cases = len(rows)
    days = sorted(set(d["day"] for d in rows))
    n_days = len(days)
    counts = {"independent cases": int(n_cases), "distinct days": int(n_days)}

    slope = None
    tstat = None
    sup_val = None
    sup_pass = None
    if n_cases >= 3:
        y = np.array([d["excess"] for d in rows], dtype=float)
        x = np.array([d["depth"] for d in rows], dtype=float)
        g = np.array([d["day"] for d in rows])
        sup_val = float(np.mean(-y))
        sup_pass = bool(sup_val > 0)
        X = np.column_stack([np.ones_like(x), x])
        XtX = X.T @ X
        if np.linalg.matrix_rank(XtX) == 2:
            XtX_inv = np.linalg.inv(XtX)
            beta = XtX_inv @ (X.T @ y)
            u = y - X @ beta
            meat = np.zeros((2, 2))
            for day in np.unique(g):
                m = g == day
                s = X[m].T @ u[m]
                meat += np.outer(s, s)
            G = len(np.unique(g))
            k = 2
            corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - k)) if G > 1 and n_cases > k else 1.0
            V = corr * XtX_inv @ meat @ XtX_inv
            slope = float(beta[1])
            se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else 0.0
            tstat = float(slope / se) if se > 0 else None

    main = {
        "name": main_name,
        "value": slope,
        "statistic": None if tstat is None else {"name": "OLS t, clustered by day", "value": tstat},
        "threshold": threshold,
    }
    support = {"name": "mean short-signed excess 3-bar return > 0", "value": sup_val, "passed": sup_pass}

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        which = []
        if n_cases < 30:
            which.append(f"{n_cases} independent cases (< 30)")
        if n_days < 30:
            which.append(f"cases on {n_days} distinct days (< 30)")
        decided = "Minimum count not reached: " + " and ".join(which) + "."
    elif slope is None or tstat is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope < 0 and tstat <= -2 and sup_pass:
        status = "confirmed"
        decided = "Confirm rule: the slope is negative with t <= -2 and the mean short-signed excess return is above 0."
    elif slope > 0 and tstat >= 2:
        status = "rejected"
        decided = "Reject rule: the slope is positive with t >= +2 (deeper falls are followed by a rebound)."
    elif tstat <= -2:
        status = "inconclusive"
        decided = "Inconclusive rule: t <= -2 but the supporting check (mean short-signed excess return > 0) fails."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: the slope's t lies between -2 and +2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
