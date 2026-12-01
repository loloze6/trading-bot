import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "scaled_fall"

    def _parse_cell(c):
        if isinstance(c, dict):
            return c
        if isinstance(c, str):
            try:
                return json.loads(c)
            except Exception:
                try:
                    return ast.literal_eval(c)
                except Exception:
                    return None
        return None

    def _raw_values(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, c in enumerate(df["debug_info.components"].tolist()):
                d = _parse_cell(c)
                if not isinstance(d, dict):
                    continue
                v = None
                if COMP in d and isinstance(d[COMP], dict):
                    v = d[COMP].get("last_history_value")
                elif COMP + ".last_history_value" in d:
                    v = d[COMP + ".last_history_value"]
                try:
                    out[i] = float(v) if v is not None else np.nan
                except Exception:
                    out[i] = np.nan
        return out

    # ---------- collect per-bar data ----------
    n_active = 0
    n_agree = 0
    rows = []  # (coin, day, forecast, next_ret)
    coin_rets = {}
    for coin, wins in bars.items():
        allr = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            raw = _raw_values(df)
            prev_ret = np.full(len(df), np.nan)
            prev_ret[1:] = close[1:] / close[:-1] - 1.0
            next_ret = np.full(len(df), np.nan)
            next_ret[:-1] = close[1:] / close[:-1] - 1.0
            allr.append(next_ret[~np.isnan(next_ret)])
            # situation: the bar's return below zero (raw scaled return < 0; prices if raw not recorded)
            sit_val = np.where(~np.isnan(raw), raw, prev_ret)
            situation = np.where(np.isnan(sit_val), False, sit_val < 0)
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())
            days = pd.to_datetime(df["timestamp"], utc=True).dt.floor("D").astype(str).to_numpy()
            for i in range(len(df)):
                if fc[i] > 0 and not np.isnan(next_ret[i]):
                    rows.append((coin, days[i], fc[i], next_ret[i]))
        coin_rets[coin] = float(np.mean(np.concatenate(allr))) if allr and sum(len(a) for a in allr) else np.nan

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.9)
    situation_check = {"agreement": agreement, "passed": bool(passed)}

    main_name = "slope of excess next-day return on forecast (forecast > 0)"
    thr = "slope t >= 2 confirms (with top-third check); t <= -2 rejects; otherwise inconclusive"
    reading = ("Situation bars are those whose raw scaled_fall value is below 0 (the bar's close-to-close return "
               "below 0 when the raw value is not recorded), expected side long; next-day return pairs only within a "
               "window and drift is each coin's mean daily return over all its windows; the slope is OLS with intercept "
               "and its t uses day-clustered (CR1) standard errors; 'top third' is the positive-forecast bars at or above "
               "the 2/3 quantile of the forecast; minimum counts are on bars with forecast > 0 and a valid next-day "
               "return, and missing them gives 'not observable' as the workflow states.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": situation_check,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"bars with forecast > 0": len(rows),
                       "distinct days": len(set(r[1] for r in rows))},
            "decided_by": ("Only %.1f%% of active bars are one-day falls with a long forecast; the plan requires a "
                           "long position on down days only." % (100 * agreement)),
            "reading": reading,
        }

    n = len(rows)
    ndays = len(set(r[1] for r in rows))
    counts = {"bars with forecast > 0": n, "distinct days": ndays}

    if n < 30 or ndays < 20:
        return {
            "status": "not observable",
            "situation_check": situation_check,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": {"name": "mean excess next-day return, top third of positive forecasts",
                                 "value": None, "passed": None},
            "counts": counts,
            "decided_by": "The plan's minimum of 30 bars with forecast > 0 on at least 20 distinct days is not reached.",
            "reading": reading,
        }

    f = np.array([r[2] for r in rows], dtype=float)
    y = np.array([r[3] - coin_rets[r[0]] for r in rows], dtype=float)
    days = np.array([r[1] for r in rows])

    X = np.column_stack([np.ones(n), f])
    XtX_inv = np.linalg.pinv(X.T @ X)
    beta = XtX_inv @ (X.T @ y)
    u = y - X @ beta
    meat = np.zeros((2, 2))
    uniq = np.unique(days)
    for d in uniq:
        m = days == d
        s = X[m].T @ u[m]
        meat += np.outer(s, s)
    G = len(uniq)
    k = 2
    corr = (G / (G - 1.0)) * ((n - 1.0) / (n - k)) if G > 1 and n > k else 1.0
    V = corr * XtX_inv @ meat @ XtX_inv
    se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
    slope = float(beta[1])
    t = slope / se if se and np.isfinite(se) and se > 0 else np.nan

    q = np.quantile(f, 2.0 / 3.0)
    top = y[f >= q]
    top_mean = float(np.mean(top)) if len(top) else np.nan
    sup_pass = bool(np.isfinite(top_mean) and top_mean > 0)

    if np.isfinite(t) and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the top-third mean excess next-day return is above 0."
    elif np.isfinite(t) and t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif np.isfinite(t) and t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the top-third check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2, which the plan calls inconclusive."

    counts["top-third bars"] = int(len(top))
    return {
        "status": status,
        "situation_check": situation_check,
        "main_measure": {"name": main_name,
                         "value": slope,
                         "statistic": {"name": "t of slope, day-clustered",
                                       "value": float(t) if np.isfinite(t) else None},
                         "threshold": thr},
        "supporting_check": {"name": "mean excess next-day return, top third of positive forecasts",
                             "value": top_mean if np.isfinite(top_mean) else None,
                             "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
