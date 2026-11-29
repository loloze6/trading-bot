import numpy as np
import pandas as pd


def measure(bars):
    H = 6
    BAND = 2.0
    RAW = "debug_info.components.up_run_gain.last_history_value"
    MIN_CASES, MIN_DAYS = 100, 50

    def _prep(df):
        df = df.reset_index(drop=True).copy()
        df["close"] = pd.to_numeric(df["close"], errors="coerce")
        df["forecast"] = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
        df["_ts"] = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
        return df

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df0 in wins.items():
            df = _prep(df0)
            close = df["close"]
            # falling profile: price evolution over 360 bars below -10 % (the veto sends >= -10 to chop)
            evo = (close / close.shift(360) - 1.0) * 100.0
            regime_unknown = df["regime"].astype(str) == "unknown"
            falling = pd.Series(np.where(evo.notna(), evo < -10.0, regime_unknown), index=df.index)
            # up run: raw gain of the current up-streak > 0 (bar t closed up)
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            up_px = close > close.shift(1)
            up_run = pd.Series(np.where(raw.notna(), raw > 0, up_px), index=df.index)
            active = df["forecast"] != 0
            agree = active & falling.astype(bool) & up_run.astype(bool) & (df["forecast"] < 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)
    main_name = "slope of the 6-bar unusual move (short direction) on the case's absolute forecast"
    main_thr = "slope t >= 2 confirms (with mean unusual move > 0); slope t <= -2 rejects"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "agreeing bars": int(n_agree)},
            "decided_by": ("fewer than 90% of the bars with a non-zero forecast are short bars on an up-closing bar "
                           "in a falling market (360-bar price change below -10%), as the Fidelity's situation requires"),
            "reading": "falling market read as the 360-bar price change below -10% (the config's veto), from the regime column where 360 bars of the window are not yet available; an up run as a positive raw value (or an up close where the raw value is missing).",
        }

    # ---------- 2. cases ----------
    xs, us, days = [], [], []
    for coin, wins in bars.items():
        # normal drift: mean of non-overlapping 6-bar returns over all windows of the coin
        grid_rets = []
        prepped = {}
        for w, df0 in wins.items():
            df = _prep(df0)
            prepped[w] = df
            c = df["close"].values
            n = len(c)
            for i in range(0, n - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    grid_rets.append(c[i + H] / c[i] - 1.0)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w, df in prepped.items():
            f = df["forecast"].values
            c = df["close"].values
            ts = df["_ts"]
            n = len(f)
            bet = np.zeros(n, dtype=bool)
            ref = 0.0
            for i in range(n):
                mag = -f[i] if f[i] < 0 else 0.0
                if mag <= 0:
                    ref = 0.0
                    continue
                ref = min(ref, mag)
                if mag - ref >= BAND:
                    bet[i] = True
                    ref = mag
            for start in range(0, n, H):
                idx = np.where(bet[start:start + H])[0]
                if len(idx) == 0:
                    continue
                t = start + int(idx[0])
                if t + H >= n:
                    continue
                if not (np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0):
                    continue
                r = c[t + H] / c[t] - 1.0
                u = -(r - drift)
                tt = ts.iloc[t]
                if pd.isna(tt):
                    continue
                xs.append(abs(float(f[t])))
                us.append(float(u))
                days.append(tt.strftime("%Y-%m-%d"))

    xs = np.asarray(xs, dtype=float)
    us = np.asarray(us, dtype=float)
    days = np.asarray(days)
    n_cases = int(len(us))
    n_days = int(len(np.unique(days))) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    slope = None
    t_slope = None
    mean_u = None
    t_mean = None
    if n_cases >= 3 and n_days >= 2:
        # OLS slope with day-clustered standard error
        X = np.column_stack([np.ones(n_cases), xs])
        XtX = X.T @ X
        if np.linalg.matrix_rank(XtX) == 2:
            beta = np.linalg.solve(XtX, X.T @ us)
            e = us - X @ beta
            meat = np.zeros((2, 2))
            for d in np.unique(days):
                m = days == d
                s = X[m].T @ e[m]
                meat += np.outer(s, s)
            G = n_days
            corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - 2.0))
            XtXi = np.linalg.inv(XtX)
            V = corr * XtXi @ meat @ XtXi
            slope = float(beta[1])
            se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
            t_slope = float(slope / se) if np.isfinite(se) and se > 0 else None
        # mean with day-clustered standard error
        mean_u = float(np.mean(us))
        dev = us - mean_u
        sums = np.array([dev[days == d].sum() for d in np.unique(days)])
        G = n_days
        se_m = np.sqrt((G / (G - 1.0)) * np.sum(sums ** 2)) / n_cases
        t_mean = float(mean_u / se_m) if se_m > 0 else None
    elif n_cases > 0:
        mean_u = float(np.mean(us))

    sup_pass = None if mean_u is None else bool(mean_u > 0)
    supporting = {"name": "mean unusual move over all cases, short direction, above 0",
                  "value": mean_u, "passed": sup_pass}
    main = {"name": main_name, "value": slope,
            "statistic": None if t_slope is None else {"name": "OLS slope t, cases of one day clustered", "value": t_slope},
            "threshold": main_thr}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"the plan requires at least {MIN_CASES} cases on at least {MIN_DAYS} distinct days; "
                   f"the record has {n_cases} cases on {n_days} days")
    elif t_slope is None:
        status = "inconclusive"
        decided = "the slope's t could not be computed, so neither the confirm nor the reject rule is met"
    elif t_slope <= -2:
        status = "rejected"
        decided = "the slope is negative with t of -2 or less (larger runs followed by smaller falls), which rejects"
    elif t_mean is not None and t_mean <= -2:
        status = "rejected"
        decided = "the mean unusual move in the short direction has t of -2 or less (the price rises after the runs), which rejects"
    elif t_slope >= 2 and slope > 0 and sup_pass:
        status = "confirmed"
        decided = "the slope is positive with t of 2 or more and the mean unusual move is above 0, which confirms"
    elif t_slope >= 2 and slope > 0:
        status = "inconclusive"
        decided = "the slope is positive with t of 2 or more but the mean unusual move is not above 0, which is inconclusive"
    else:
        status = "inconclusive"
        decided = "the slope's |t| is below 2, which is inconclusive"

    counts["mean unusual move t (day-clustered)"] = t_mean if t_mean is not None else float("nan")
    counts = {"cases": n_cases, "distinct days": n_days}

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided + ("" if t_mean is None else f" (mean unusual move t = {t_mean:.3f})"),
        "reading": ("a case is the first bet (a fall of the forecast of at least 2 points below its least negative "
                    "level since the last bet, from 0 after a flat) in each 6-bar grid cell counted from each window's "
                    "first row, with its 6-bar return inside the window; the slope is an OLS fit with an intercept and "
                    "a day-clustered standard error, days being the signal bar's UTC date; the plan's 'fewer cases' rule "
                    "is reported as not observable per the workflow, and a reject rule is checked before the confirm rule."),
    }
