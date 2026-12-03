import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    BAND = 2.0
    MIN_DAYS = 30
    RAW = "debug_info.components.scaled_rise.last_history_value"

    def regime_mask(df):
        if "regime_trend" not in df.columns or "regime_agitation" not in df.columns:
            return pd.Series(False, index=df.index)
        return (df["regime_trend"].astype(str) == "rising") & (df["regime_agitation"].astype(str) == "calm")

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            close = pd.to_numeric(df["close"], errors="coerce")
            ret1 = close / close.shift(1) - 1.0  # inside the window only
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
                raw = raw.where(raw.notna(), ret1)  # sign of the scaled return = sign of the day's return
            else:
                raw = ret1
            active = fc != 0
            situation = raw > 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading = ("The situation is a raw scaled_rise value above 0 (the day's return from closes where the value is not "
               "recorded) on the long side; cases are bets (a rise of at least 2 points from the lowest long forecast "
               "since the last bet, from 0 after a flat) of the forecast set to 0 outside rising-calm bars "
               "(regime_trend/regime_agitation), the first in each window's 10-bar grid cell, its forward return "
               "inside the window, the regression on the case's forecast with day-clustered standard errors (G/(G-1) "
               "correction) and the mean unusual move's t with deviations summed per day; fewer than 30 distinct "
               "days is 'not observable'.")

    main_name = "slope of excess 10-bar return on the case's forecast"
    thr = "slope t >= 2 (with mean unusual move > 0) confirms; slope t <= -2 or mean unusual move t <= -2 rejects"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars on a day whose "
                           "volatility-scaled return is positive, as the plan's situation requires."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    # coin's normal drift: mean of non-overlapping 10-bar returns over all its windows
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] != 0:
                    rets.append(c[p + H] / c[p] - 1.0)
        drift[coin] = float(np.mean(rets)) if len(rets) else np.nan

    cases = []  # (day, forecast, excess)
    for coin, wins in bars.items():
        if not np.isfinite(drift.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            reg = regime_mask(df)
            f = np.where(reg.to_numpy(), fc.to_numpy(dtype=float), 0.0)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            low = 0.0
            signal = np.zeros(n, dtype=bool)
            for i in range(n):
                v = f[i]
                if v <= 0:
                    low = 0.0
                    continue
                if v - low >= BAND:
                    signal[i] = True
                    low = v
                else:
                    low = min(low, v)
            seen = set()
            for i in range(n):
                if not signal[i]:
                    continue
                cell = i // H
                if cell in seen:
                    continue
                seen.add(cell)
                if i + H >= n:
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] != 0):
                    continue
                if pd.isna(ts.iloc[i]):
                    continue
                excess = c[i + H] / c[i] - 1.0 - drift[coin]
                cases.append((ts.iloc[i].normalize(), float(f[i]), float(excess)))

    n_cases = len(cases)
    days = sorted(set(d for d, _, _ in cases))
    n_days = len(days)
    counts = {"cases": int(n_cases), "cases on distinct days": int(n_days)}

    slope = None
    slope_t = None
    mean_ex = None
    mean_t = None
    if n_cases >= 3 and n_days >= 2:
        d_arr = np.array([str(d) for d, _, _ in cases])
        x = np.array([fv for _, fv, _ in cases])
        y = np.array([e for _, _, e in cases])
        X = np.column_stack([np.ones(n_cases), x])
        XtX = X.T @ X
        if np.linalg.matrix_rank(XtX) == 2:
            XtX_inv = np.linalg.inv(XtX)
            beta = XtX_inv @ X.T @ y
            resid = y - X @ beta
            meat = np.zeros((2, 2))
            for g in np.unique(d_arr):
                m = d_arr == g
                s = X[m].T @ resid[m]
                meat += np.outer(s, s)
            G = len(np.unique(d_arr))
            V = XtX_inv @ meat @ XtX_inv * (G / (G - 1.0))
            se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
            slope = float(beta[1])
            slope_t = float(beta[1] / se) if np.isfinite(se) and se > 0 else None
        mean_ex = float(np.mean(y))
        dev = y - mean_ex
        sums = pd.Series(dev).groupby(d_arr).sum().to_numpy()
        G = len(sums)
        se_m = np.sqrt(np.sum(sums ** 2) * G / (G - 1.0)) / n_cases
        mean_t = float(mean_ex / se_m) if se_m > 0 else None
    elif n_cases > 0:
        mean_ex = float(np.mean([e for _, _, e in cases]))

    support_pass = None if mean_ex is None else bool(mean_ex > 0)

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} cases on distinct days, below the plan's minimum of 30."
    elif slope_t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope_t <= -2 or (mean_t is not None and mean_t <= -2):
        status = "rejected"
        decided = ("Reject: the slope's t is -2 or less." if slope_t <= -2
                   else "Reject: the mean unusual move has a t of -2 or less (a reversal).")
    elif slope_t >= 2 and mean_ex is not None and mean_ex > 0:
        status = "confirmed"
        decided = "Confirm: the slope's t is 2 or more and the mean unusual move is positive, on at least 30 distinct days."
    else:
        status = "inconclusive"
        if slope_t >= 2:
            decided = ("Inconclusive: a positive slope with a mean unusual move that is not positive and "
                       "does not have a t of -2 or less.")
        else:
            decided = "Inconclusive: the slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "slope t, cases of a day summed (day-clustered)", "value": slope_t}
                          if slope_t is not None else None),
            "threshold": thr,
        },
        "supporting_check": {
            "name": "mean unusual move (excess 10-bar return) above 0",
            "value": mean_ex,
            "passed": support_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading + (f" Mean unusual move t (days summed) = {mean_t}." if mean_t is not None else ""),
    }
