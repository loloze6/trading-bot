import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    BAND = 2.0
    MIN_CASES = 30
    COMP = "fall_depth"

    def _get_comp_value(df):
        """Raw value (last_history_value) of the strategy component, NaN where not recorded."""
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].tolist()):
                d = v
                if isinstance(d, str):
                    try:
                        d = json.loads(d)
                    except Exception:
                        d = None
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, dict):
                        x = c.get("last_history_value")
                        try:
                            out[i] = float(x)
                        except (TypeError, ValueError):
                            pass
        return out

    # ---------- pass 1: situation check and per-coin normal drift ----------
    n_active = 0
    n_agree = 0
    drift = {}
    prepared = {}
    for coin in sorted(bars.keys()):
        rets_all = []
        prepared[coin] = {}
        for w in sorted(bars[coin].keys()):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            n = len(df)

            # fall two bars ago in usual daily moves: recorded raw value, recomputed from prices where missing
            fall = _get_comp_value(df)
            r1 = pd.Series(close).pct_change()
            vol = r1.rolling(20).std()
            z = (r1 / vol).shift(2).to_numpy(dtype=float)
            fall = np.where(np.isnan(fall), z, fall)

            # 3-bar return (unrecovered), inside the window
            unrec = np.full(n, np.nan)
            if n > 3:
                unrec[3:] = close[3:] / close[:-3] - 1.0

            active = fc != 0
            situ = (fall <= -2.0 + 1e-9) & (unrec < 0)
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc < 0)).sum())

            # non-overlapping 10-bar returns on the grid 0, h, 2h, ...
            for p in range(0, n - H, H):
                if np.isfinite(close[p]) and np.isfinite(close[p + H]) and close[p] > 0:
                    rets_all.append(close[p + H] / close[p] - 1.0)

            days = pd.to_datetime(df["timestamp"], utc=True).dt.floor("D").astype(str).to_numpy()
            prepared[coin][w] = (close, fc, days)
        drift[coin] = float(np.mean(rets_all)) if rets_all else np.nan

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    threshold_txt = "confirm: mean > 0 with day-clustered t >= 2 from >= 30 cases and slope > 0; reject: mean t <= -2 or slope t <= -2"
    reading = ("Cases are short bets (a rise of the short forecast of at least 2 points from its lowest level since the last bet, "
               "from 0 after a flat or side change), the first in each cell of each window's 10-bar grid, kept only when the 10-bar "
               "return stays inside the window; drift is each coin's mean non-overlapping 10-bar return over all its windows; the "
               "mean's t sums deviations per day (with G/(G-1) correction) and the slope's t is ordinary OLS; fewer than 30 cases "
               "is reported as not observable; the situation check uses the recorded fall_depth raw value and the 3-bar return "
               "from closes, bars lacking 3 prior bars counting as not in the situation.")

    if n_active > 0 and not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": "mean short-direction unusual 10-bar move", "value": None,
                             "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Only %.1f%% of the bars with a non-zero forecast are short bars where the fall two bars ago is "
                           "2 usual moves or more and the 3-bar return is negative, under the 90%% required." % (100 * agreement)),
            "reading": reading,
        }

    # ---------- pass 2: cases ----------
    u_list, size_list, day_list = [], [], []
    for coin in sorted(prepared.keys()):
        d = drift[coin]
        if not np.isfinite(d):
            continue
        for w in sorted(prepared[coin].keys()):
            close, fc, days = prepared[coin][w]
            n = len(close)
            # short bets
            bet = np.zeros(n, dtype=bool)
            ref = 0.0
            for i in range(n):
                m = max(-fc[i], 0.0)
                if m <= 0:
                    ref = 0.0
                    continue
                if m - ref >= BAND - 1e-12:
                    bet[i] = True
                    ref = m
                else:
                    ref = min(ref, m)
            for start in range(0, n, H):
                idx = np.where(bet[start:start + H])[0]
                if len(idx) == 0:
                    continue
                t = start + int(idx[0])
                if t + H >= n:
                    continue
                if not (np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] > 0):
                    continue
                ret = close[t + H] / close[t] - 1.0
                u_list.append(-(ret - d))
                size_list.append(abs(fc[t]))
                day_list.append(days[t])

    n_cases = len(u_list)
    n_days = len(set(day_list))
    u = np.array(u_list, dtype=float)
    s = np.array(size_list, dtype=float)

    mean_u = float(u.mean()) if n_cases > 0 else None
    t_mean = None
    if n_cases > 1 and n_days > 1:
        dev = pd.Series(u - u.mean()).groupby(pd.Series(day_list)).sum().to_numpy()
        var = (n_days / (n_days - 1.0)) * float(np.sum(dev ** 2)) / (n_cases ** 2)
        if var > 0:
            t_mean = float(u.mean() / np.sqrt(var))

    slope, t_slope = None, None
    if n_cases > 2 and np.var(s) > 0:
        X = np.column_stack([np.ones(n_cases), s])
        beta, _, _, _ = np.linalg.lstsq(X, u, rcond=None)
        resid = u - X @ beta
        sigma2 = float(resid @ resid) / (n_cases - 2)
        cov = sigma2 * np.linalg.inv(X.T @ X)
        slope = float(beta[1])
        if cov[1, 1] > 0:
            t_slope = float(beta[1] / np.sqrt(cov[1, 1]))

    slope_pass = None if slope is None else bool(slope > 0)

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = "Only %d non-overlapping cases, under the plan's minimum of 30." % n_cases
    elif t_mean is not None and t_mean <= -2:
        status = "rejected"
        decided = "The mean short-direction unusual move has t <= -2: the coin rose more than its normal drift after these cases."
    elif t_slope is not None and t_slope <= -2:
        status = "rejected"
        decided = "The slope on forecast size has t <= -2: deeper falls were followed by smaller later falls."
    elif mean_u is not None and mean_u > 0 and t_mean is not None and t_mean >= 2 and slope_pass:
        status = "confirmed"
        decided = "The mean short-direction unusual move is above 0 with t >= 2 from at least 30 cases, and the slope on forecast size is positive."
    else:
        status = "inconclusive"
        decided = "The result lies between the confirm and reject bounds (mean t under 2, or slope at or below 0 without t <= -2)."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": passed},
        "main_measure": {
            "name": "mean short-direction unusual 10-bar move",
            "value": mean_u,
            "statistic": None if t_mean is None else {"name": "t of the mean, cases summed per day", "value": t_mean},
            "threshold": threshold_txt,
        },
        "supporting_check": {
            "name": "slope of unusual move on abs(forecast)",
            "value": slope,
            "passed": slope_pass,
        },
        "counts": {"cases": int(n_cases), "days": int(n_days), "active bars": int(n_active),
                   "slope t": t_slope},
        "decided_by": decided,
        "reading": reading,
    }
