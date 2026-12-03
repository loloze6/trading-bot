import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    BAND = 2.0
    RAW = "debug_info.components.rise_in_swings.last_history_value"

    def prep(df):
        d = df.reset_index(drop=True).copy()
        d["timestamp"] = pd.to_datetime(d["timestamp"], utc=True)
        d["close"] = pd.to_numeric(d["close"], errors="coerce")
        d["forecast"] = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
        if RAW in d.columns:
            d["_raw"] = pd.to_numeric(d[RAW], errors="coerce")
        else:
            d["_raw"] = np.nan
        return d

    data = {}
    for coin, wins in bars.items():
        data[coin] = {}
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            data[coin][w] = prep(df)

    # ---------- 1. Situation check ----------
    # Situation: the raw one-bar swing-scaled return is above zero; side: long.
    n_active = 0
    n_agree = 0
    for coin, wins in data.items():
        for w, d in wins.items():
            raw = d["_raw"].values.astype(float)
            c = d["close"].values.astype(float)
            ret1 = np.full(len(d), np.nan)
            if len(d) > 1:
                ret1[1:] = c[1:] / c[:-1] - 1.0
            # where the component is not recorded, recompute its sign from prices
            # (sign of a 1-bar return divided by a positive std = sign of the return)
            sit_val = np.where(np.isfinite(raw), raw, ret1)
            fc = d["forecast"].values.astype(float)
            active = fc != 0
            situation = np.isfinite(sit_val) & (sit_val > 0)
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "OLS slope of the 10-bar unusual move on the case's forecast"
    thr = "slope > 0 with t >= 2 (confirm, with timing check); slope < 0 with t <= -2 (reject)"
    sup_name = "mean unusual move bars 3-10 minus mean unusual move bars 0-3 (must be > 0)"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars on which the raw "
                           "swing-scaled one-day return is positive, as the plan's situation requires"
                           if n_active > 0 else "The record has no bar with a non-zero forecast."),
            "reading": "Situation taken as raw rise_in_swings > 0 (recomputed from the close-to-close return where not recorded), side long.",
        }

    # ---------- 2. Drifts: coin's mean h-bar return over all windows, non-overlapping grid ----------
    def drift(coin, h):
        vals = []
        for w, d in data[coin].items():
            c = d["close"].values.astype(float)
            for i in range(0, len(c) - h, h):
                if np.isfinite(c[i]) and np.isfinite(c[i + h]) and c[i] > 0:
                    vals.append(c[i + h] / c[i] - 1.0)
        return float(np.mean(vals)) if vals else np.nan

    # ---------- 3. Cases ----------
    cases = []  # (day, forecast, unusual10, unusual_3_10, unusual_0_3)
    for coin, wins in data.items():
        d10, d7, d3 = drift(coin, 10), drift(coin, 7), drift(coin, 3)
        for w, d in wins.items():
            fc = d["forecast"].values.astype(float)
            c = d["close"].values.astype(float)
            tr = d["regime_trend"].astype(str).values if "regime_trend" in d.columns else np.array([""] * len(d))
            ag = d["regime_agitation"].astype(str).values if "regime_agitation" in d.columns else np.array([""] * len(d))
            n = len(d)
            bet = np.zeros(n, dtype=bool)
            low = 0.0
            for i in range(n):
                f = fc[i]
                if f <= 0:
                    low = 0.0
                    continue
                if f - low >= BAND:
                    bet[i] = True
                    low = f
                else:
                    low = min(low, f)
            for start in range(0, n, H):
                for i in range(start, min(start + H, n)):
                    if not bet[i]:
                        continue
                    if not (tr[i] == "rising" and ag[i] == "calm"):
                        continue
                    if i + H >= n:
                        break
                    c0, c3, c10 = c[i], c[i + 3], c[i + H]
                    if not (np.isfinite(c0) and np.isfinite(c3) and np.isfinite(c10) and c0 > 0 and c3 > 0):
                        break
                    if not (np.isfinite(d10) and np.isfinite(d7) and np.isfinite(d3)):
                        break
                    u10 = (c10 / c0 - 1.0) - d10
                    u310 = (c10 / c3 - 1.0) - d7
                    u03 = (c3 / c0 - 1.0) - d3
                    day = d["timestamp"].iloc[i].normalize()
                    cases.append((day, fc[i], u10, u310, u03))
                    break  # one case per grid cell

    n_cases = len(cases)
    days = sorted(set(cs[0] for cs in cases))
    n_days = len(days)
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    reading = ("A case is the first bet (forecast rise of >= 2 points from its lowest level since the last bet) in each "
               "10-bar grid cell of a window, on a bar the record marks rising and calm, with close[t+10] in the window; "
               "drifts are the coin's mean non-overlapping 10-, 7- and 3-bar returns over all windows; the slope's t uses "
               "day-clustered (cases of one day summed) standard errors with a G/(G-1) correction.")

    slope = None
    tstat = None
    sup_val = None
    sup_pass = None
    if n_cases >= 2:
        arr = np.array([[cs[1], cs[2], cs[3], cs[4]] for cs in cases], dtype=float)
        x, y = arr[:, 0], arr[:, 1]
        sup_val = float(np.mean(arr[:, 2]) - np.mean(arr[:, 3]))
        sup_pass = bool(sup_val > 0)
        if np.var(x) > 0:
            X = np.column_stack([np.ones_like(x), x])
            XtX_inv = np.linalg.inv(X.T @ X)
            beta = XtX_inv @ X.T @ y
            e = y - X @ beta
            slope = float(beta[1])
            day_idx = pd.Series([cs[0] for cs in cases]).factorize()[0]
            G = int(day_idx.max()) + 1
            meat = np.zeros((2, 2))
            for g in range(G):
                m = day_idx == g
                s = X[m].T @ e[m]
                meat += np.outer(s, s)
            V = XtX_inv @ meat @ XtX_inv
            if G > 1:
                V *= G / (G - 1.0)
            se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
            tstat = float(slope / se) if np.isfinite(se) and se > 0 else None

    res = {
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": ({"name": "OLS slope t, cases of one day taken together", "value": tstat}
                                       if tstat is not None else None),
                         "threshold": thr},
        "supporting_check": {"name": sup_name, "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "reading": reading,
    }

    if n_cases < 30 or n_days < 30:
        res["status"] = "not observable"
        res["decided_by"] = ("Minimum count not reached: fewer than 30 cases" if n_cases < 30
                             else "Minimum count not reached: cases on fewer than 30 distinct days") + "."
        return res

    if slope is None or tstat is None:
        res["status"] = "inconclusive"
        res["decided_by"] = "The slope or its t could not be computed (no variation of the forecast across cases), so neither rule is met."
    elif slope > 0 and tstat >= 2 and sup_pass:
        res["status"] = "confirmed"
        res["decided_by"] = "The slope is positive with t >= 2 and the gain from bar 3 to 10 exceeds the gain over bars 0 to 3."
    elif slope > 0 and tstat >= 2:
        res["status"] = "inconclusive"
        res["decided_by"] = "The slope t is >= 2 but the timing check fails (bars 3-10 not above bars 0-3)."
    elif slope < 0 and tstat <= -2:
        res["status"] = "rejected"
        res["decided_by"] = "The slope is negative with t <= -2: a larger rise in swings is followed by a smaller excess 10-day return."
    else:
        res["status"] = "inconclusive"
        res["decided_by"] = "The slope t lies between -2 and 2."
    return res
