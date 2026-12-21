import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    BAND = 2.0
    COMP = "slide"
    EPS = 1e-9

    def _parse(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            for f in (json.loads, ast.literal_eval):
                try:
                    out = f(v)
                    if isinstance(out, dict):
                        return out
                except Exception:
                    pass
        return None

    def _raw_series(df):
        col = "debug_info.components.%s.last_history_value" % COMP
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].tolist()):
                d = _parse(v)
                if not d:
                    continue
                c = d.get(COMP)
                if isinstance(c, str):
                    c = _parse(c)
                if isinstance(c, dict) and c.get("last_history_value") is not None:
                    try:
                        out[i] = float(c["last_history_value"])
                    except Exception:
                        pass
        return out

    def _prep(df):
        df = df.copy()
        df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
        df = df.sort_values("timestamp").reset_index(drop=True)
        return df

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = _prep(df)
            prepared[(coin, w)] = df
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_series(df)
            n = len(df)
            for t in range(n):
                if abs(f[t]) <= EPS:
                    continue
                n_active += 1
                r = raw[t]
                sit = np.isfinite(r) and abs(r) > EPS
                if sit and t - 2 >= 0 and np.isfinite(c[t]) and np.isfinite(c[t - 2]):
                    sit = c[t] < c[t - 2]
                if sit and f[t] < 0:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    threshold_txt = ("confirm: mean > 0 with t >= 2 and larger-forecast half beats smaller half; "
                     "reject: mean < 0 with t <= -2; minimum 30 cases and 30 distinct days")
    main_name = "mean short-direction unusual 10-day move (return minus coin's mean 10-day return)"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on short side": int(n_agree)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars where the slide "
                           "component's raw value is non-zero (2-sigma fall two days ago, still unrecovered)"
                           if n_active > 0 else "No bar has a non-zero forecast, so the test cannot match its plan"),
            "reading": "Situation bars are those with a non-zero finite raw slide value and, when the bar two days back is in the window, close below that bar's close; expected side short.",
        }

    # ---------- drift per coin ----------
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w in wins:
            if (coin, w) not in prepared:
                continue
            c = pd.to_numeric(prepared[(coin, w)]["close"], errors="coerce").to_numpy(dtype=float)
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    rets.append(c[p + H] / c[p] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------- cases ----------
    vals, days, absf = [], [], []
    for (coin, w), df in prepared.items():
        f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
        c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
        ts = df["timestamp"]
        n = len(df)
        ref = 0.0
        bet = np.zeros(n, dtype=bool)
        for t in range(n):
            m = max(-f[t], 0.0)
            if m <= EPS:
                ref = 0.0
                continue
            if m - ref >= BAND - EPS:
                bet[t] = True
                ref = m
            else:
                ref = min(ref, m)
        for start in range(0, n, H):
            idx = [t for t in range(start, min(start + H, n)) if bet[t]]
            if not idx:
                continue
            t = idx[0]
            if t + H >= n or not (np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0):
                continue
            if not np.isfinite(drift.get(coin, np.nan)):
                continue
            ret = c[t + H] / c[t] - 1.0
            vals.append(-(ret - drift[coin]))
            days.append(ts.iloc[t].strftime("%Y-%m-%d"))
            absf.append(abs(f[t]))

    vals = np.array(vals, dtype=float)
    absf = np.array(absf, dtype=float)
    n_cases = int(len(vals))
    n_days = int(len(set(days)))

    mean = float(np.mean(vals)) if n_cases else None
    tstat = None
    if n_cases >= 2 and n_days >= 2:
        dev = vals - mean
        s = pd.Series(dev).groupby(pd.Series(days)).sum().to_numpy()
        var = (n_days / (n_days - 1.0)) * np.sum(s ** 2) / (n_cases ** 2)
        if var > 0:
            tstat = float(mean / np.sqrt(var))

    sup_val, sup_pass = None, None
    if n_cases >= 2:
        med = float(np.median(absf))
        hi = vals[absf > med]
        lo = vals[absf <= med]
        if len(hi) and len(lo):
            sup_val = float(np.mean(hi) - np.mean(lo))
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided = "Minimum not reached: fewer than 30 cases or fewer than 30 distinct days (%d cases, %d days)." % (n_cases, n_days)
    elif tstat is not None and mean > 0 and tstat >= 2 and sup_pass:
        status = "confirmed"
        decided = "Confirm rule met: mean unusual move positive with t >= 2 and the larger-forecast half beats the smaller half."
    elif tstat is not None and mean < 0 and tstat <= -2:
        status = "rejected"
        decided = "Reject rule met: mean unusual move negative with t <= -2."
    elif tstat is not None and mean > 0 and tstat >= 2:
        status = "inconclusive"
        decided = "Inconclusive rule: confirming t but the supporting check failed."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: t between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean,
            "statistic": None if tstat is None else {"name": "t of the mean, same-day deviations summed", "value": tstat},
            "threshold": threshold_txt,
        },
        "supporting_check": {
            "name": "mean unusual move, larger |forecast| half minus smaller half (split at median)",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": {"cases": n_cases, "distinct days": n_days},
        "decided_by": decided,
        "reading": ("A case is the first short bet (forecast falling >= 2 points from its lowest short level since the last bet, "
                    "reset at flat) in each 10-bar grid cell from each window's first row, needing 10 bars ahead in the window; "
                    "the larger half is |forecast| strictly above the median, the smaller half at or below it; the clustered t "
                    "uses a D/(D-1) correction over days."),
    }
