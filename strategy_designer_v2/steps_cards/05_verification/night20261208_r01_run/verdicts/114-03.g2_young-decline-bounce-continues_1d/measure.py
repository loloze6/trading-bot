import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10

    def _parse(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            try:
                d = json.loads(v)
                return d if isinstance(d, dict) else None
            except Exception:
                return None
        return None

    def comp_series(df, cid, field):
        col = "debug_info.components.%s.%s" % (cid, field)
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").reset_index(drop=True)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            vals = df["debug_info.components"].tolist()
            for i, v in enumerate(vals):
                d = _parse(v)
                if not d:
                    continue
                c = d.get(cid)
                if isinstance(c, str):
                    c = _parse(c)
                if isinstance(c, dict) and field in c:
                    try:
                        out[i] = float(c[field])
                    except Exception:
                        pass
        return pd.Series(out)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        for w, df0 in wins.items():
            df = df0.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(df["close"], errors="coerce").values
            age_raw = comp_series(df, "fall_age", "last_history_value").values
            rise_raw = comp_series(df, "rise10", "last_history_value").values
            rise_pp = comp_series(df, "rise10", "post_pipeline_value").values
            age_pp = comp_series(df, "fall_age", "post_pipeline_value").values
            off_pp = comp_series(df, "offset", "post_pipeline_value").values
            score = (rise_pp + age_pp + off_pp) / 3.0
            falling_state = age_raw <= -20
            active = fc != 0
            for i in np.where(active)[0]:
                n_active += 1
                if (falling_state[i] and np.isfinite(rise_raw[i]) and np.isfinite(score[i])
                        and np.sign(score[i]) == np.sign(fc[i]) and score[i] != 0):
                    n_agree += 1
            prepared[(coin, w)] = (df, fc, close, age_pp)

    agreement = (n_agree / n_active) if n_active > 0 else None
    reading = ("The situation is graded, so a bar counts as the situation on its side when the close has been at "
               "least 20 bars under the 200-day mean (raw fall_age <= -20) and the forecast's sign equals the sign of "
               "the graded score (rise10 + fall_age + offset values after transforms)/3, a positive score being the "
               "long side; the grid is positions 0,10,20,... of each window, the drift is each coin's mean 10-bar "
               "grid return over all its windows, slopes are pooled OLS over all coins, and a minimum count not "
               "reached gives 'not observable'.")

    if agreement is not None and agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the active bars are bars where the falling state holds (>= 20 closes "
                           "under the 200-day mean) with the forecast on the side of the graded rise-and-youth score."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    # drift per coin: mean 10-bar return on the non-overlapping grid over all windows
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w in wins:
            df, fc, close, age_pp = prepared[(coin, w)]
            n = len(close)
            for t in range(0, n, H):
                if t + H < n and np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] > 0:
                    rets.append(close[t + H] / close[t] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    X, Y, A, AY, days = [], [], [], [], []
    for (coin, w), (df, fc, close, age_pp) in prepared.items():
        n = len(close)
        reg = df["regime_trend"].astype(str).values
        ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
        for t in range(0, n, H):
            if t + H >= n:
                continue
            if reg[t] != "falling" or fc[t] == 0:
                continue
            if not (np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] > 0):
                continue
            if not np.isfinite(drift[coin]):
                continue
            ex = close[t + H] / close[t] - 1.0 - drift[coin]
            X.append(float(fc[t]))
            Y.append(ex)
            days.append(ts.iloc[t].strftime("%Y-%m-%d") if pd.notna(ts.iloc[t]) else None)
            if np.isfinite(age_pp[t]):
                A.append(float(age_pp[t]))
                AY.append(ex)

    n_cases = len(X)
    n_days = len(set(d for d in days if d is not None))
    counts = {"grid cases": int(n_cases), "distinct days": int(n_days)}
    threshold = "confirm: slope > 0 with t >= 2 and supporting slope > 0; reject: slope < 0 with t <= -2"
    mm_name = "slope of 10-bar excess forward return on forecast (falling regime, 10-bar grid)"
    sc_name = "slope of excess forward return on fall_age post_pipeline_value"
    sit = {"agreement": (float(agreement) if agreement is not None else None),
           "passed": agreement is not None}

    if n_cases < 50 or n_days < 20:
        return {
            "status": "not observable",
            "situation_check": sit,
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": sc_name, "value": None, "passed": None},
            "counts": counts,
            "decided_by": ("The plan's minimum of 50 grid cases over at least 20 distinct days is not reached "
                           "(%d cases, %d days)." % (n_cases, n_days)),
            "reading": reading,
        }

    X = np.asarray(X); Y = np.asarray(Y)
    if np.std(X) == 0:
        slope, tval = None, None
    else:
        lr = stats.linregress(X, Y)
        slope = float(lr.slope)
        tval = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else (
            float(np.sign(lr.slope) * np.inf) if lr.slope != 0 else 0.0)

    sup_slope = None
    if len(A) >= 3 and np.std(A) > 0:
        sup_slope = float(stats.linregress(np.asarray(A), np.asarray(AY)).slope)
    sup_pass = (sup_slope is not None and sup_slope > 0)

    if slope is None:
        status = "inconclusive"
        decided = "The forecast does not vary over the cases, so no slope can be fitted; neither rule is met."
    elif slope > 0 and tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The main slope is positive with t >= 2 and the supporting slope on fall_age is above 0."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The main slope is negative with t <= -2."
    elif slope > 0 and tval >= 2:
        status = "inconclusive"
        decided = "The main slope has t >= 2 but the supporting slope on fall_age is at or below 0."
    else:
        status = "inconclusive"
        decided = "The main slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": {"name": mm_name, "value": slope,
                         "statistic": ({"name": "OLS slope t", "value": tval} if tval is not None else None),
                         "threshold": threshold},
        "supporting_check": {"name": sc_name, "value": sup_slope, "passed": bool(sup_pass)},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
