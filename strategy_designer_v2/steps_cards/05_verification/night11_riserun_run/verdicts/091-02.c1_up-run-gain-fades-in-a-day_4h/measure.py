import numpy as np
import pandas as pd


def measure(bars):
    H = 6
    PROFILE_PERIOD = 360
    PROFILE_LEVEL = -10.0
    MIN_CASES = 100
    RAW = "debug_info.components.up_run_gain.last_history_value"

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").astype(float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).astype(float)
            raw = (pd.to_numeric(d[RAW], errors="coerce").astype(float)
                   if RAW in d.columns else pd.Series(np.nan, index=d.index))
            regime = d["regime"].astype(str) if "regime" in d.columns else pd.Series("", index=d.index)

            # falling profile: 60-day (360-bar) change below -10 %, recomputed from prices when the
            # window holds 360 earlier bars, otherwise read from the recorded regime decision
            prev360 = close.shift(PROFILE_PERIOD)
            chg = (close / prev360 - 1.0) * 100.0
            falling = pd.Series(np.where(chg.notna(), chg < PROFILE_LEVEL, regime != "chop"),
                                index=d.index).astype(bool)

            # bar of a running up-run: the bar closed up and the run's gain is positive
            prev_close = close.shift(1)
            closed_up = pd.Series(np.where(prev_close.notna(), close > prev_close, True),
                                  index=d.index).astype(bool)
            in_run = closed_up & (raw > 0).fillna(False)

            active = fc != 0
            agree = active & (fc < 0) & in_run & falling
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "grid cases": None},
            "decided_by": ("Fewer than 90 % of the active bars are short bars of a running up-run "
                           "(bar closed up, positive run gain) inside a 60-day fall of more than 10 %"
                           if n_active > 0 else "The record has no active bar, so the forecast never "
                           "takes the plan's short in the plan's situation"),
            "reading": "The falling profile is recomputed as the 360-bar close change below -10 % where "
                       "the window holds 360 earlier bars, otherwise read from the recorded regime.",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").astype(float).values
            fc = pd.to_numeric(d["forecast"], errors="coerce").astype(float).values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                f = fc[i]
                if np.isfinite(f) and f < 0:
                    coin_cases.append((r, abs(f), ts.iloc[i].strftime("%Y-%m-%d")))
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))
        for r, af, day in coin_cases:
            rows.append((r - drift, af, day))

    n_cases = len(rows)
    days = sorted(set(r[2] for r in rows))
    n_days = len(days)
    reading = ("Cases are the grid bars (positions 0, 6, 12, ... of each window, with a full 6-bar return inside "
               "the window) with forecast < 0, the drift is the coin's mean grid 6-bar return over all its windows, "
               "the slope t is an OLS slope of excess return on |forecast| with an intercept and a day-clustered "
               "(UTC date, CR1) standard error, and the plan's 100-case minimum is applied as 'not observable'; "
               "the falling profile in the check is recomputed from 360-bar closes where possible, else from the regime.")

    counts = {"grid cases": int(n_cases), "days": int(n_days), "active bars": int(n_active)}
    threshold = "confirm if slope t <= -2 with mean excess < 0; reject if slope t >= +2; else inconclusive"

    if n_cases < MIN_CASES:
        mean_ex = float(np.mean([r[0] for r in rows])) if n_cases else None
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": "slope of 6-bar excess return on |forecast|", "value": None,
                             "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "mean 6-bar excess return over cases below zero",
                                 "value": mean_ex,
                                 "passed": (bool(mean_ex < 0) if mean_ex is not None else None)},
            "counts": counts,
            "decided_by": f"Only {n_cases} grid cases, fewer than the plan's minimum of 100.",
            "reading": reading,
        }

    y = np.array([r[0] for r in rows], dtype=float)
    x = np.array([r[1] for r in rows], dtype=float)
    g = np.array([r[2] for r in rows])
    X = np.column_stack([np.ones(n_cases), x])
    XtX = X.T @ X
    slope_val = None
    t_val = None
    if np.linalg.matrix_rank(XtX) == 2:
        XtX_inv = np.linalg.inv(XtX)
        beta = XtX_inv @ (X.T @ y)
        resid = y - X @ beta
        meat = np.zeros((2, 2))
        dfr = pd.DataFrame({"g": g, "e0": X[:, 0] * resid, "e1": X[:, 1] * resid})
        sums = dfr.groupby("g")[["e0", "e1"]].sum().values
        for s in sums:
            meat += np.outer(s, s)
        G = sums.shape[0]
        K = 2
        corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - K)) if G > 1 else np.nan
        V = corr * XtX_inv @ meat @ XtX_inv
        se = float(np.sqrt(V[1, 1])) if np.isfinite(V[1, 1]) and V[1, 1] > 0 else np.nan
        slope_val = float(beta[1])
        t_val = float(beta[1] / se) if np.isfinite(se) and se > 0 else None

    mean_ex = float(np.mean(y))
    sup_pass = bool(mean_ex < 0)

    if t_val is None:
        status = "inconclusive"
        decided = "The slope t cannot be computed (no spread in |forecast| or one day only), so neither rule is met."
    elif t_val <= -2:
        if sup_pass:
            status = "confirmed"
            decided = "Slope t is -2 or less and the mean excess return over the cases is below zero (confirm rule)."
        else:
            status = "inconclusive"
            decided = "Slope t is -2 or less but the mean excess return is not below zero (inconclusive rule)."
    elif t_val >= 2:
        status = "rejected"
        decided = "Slope t is +2 or more (reject rule)."
    else:
        status = "inconclusive"
        decided = "Slope t lies between -2 and +2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": "slope of 6-bar excess return on |forecast|",
                         "value": slope_val,
                         "statistic": ({"name": "day-clustered slope t", "value": t_val}
                                       if t_val is not None else None),
                         "threshold": threshold},
        "supporting_check": {"name": "mean 6-bar excess return over cases below zero",
                             "value": mean_ex, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
