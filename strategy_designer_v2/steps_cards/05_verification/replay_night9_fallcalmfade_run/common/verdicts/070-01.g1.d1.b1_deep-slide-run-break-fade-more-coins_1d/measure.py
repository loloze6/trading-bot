import json
import numpy as np
import pandas as pd

COMP_ID = "run_break_fade"


def _raw_component(df):
    """Raw value (last_history_value) of the strategy component, NaN where not recorded."""
    flat = "debug_info.components.%s.last_history_value" % COMP_ID
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
    out = np.full(len(df), np.nan)
    if "debug_info.components" not in df.columns:
        return out
    for i, v in enumerate(df["debug_info.components"].to_numpy()):
        d = v
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                d = None
        if isinstance(d, dict):
            c = d.get(COMP_ID)
            if isinstance(c, str):
                try:
                    c = json.loads(c)
                except Exception:
                    c = None
            if isinstance(c, dict):
                try:
                    x = c.get("last_history_value")
                    out[i] = float(x) if x is not None else np.nan
                except Exception:
                    pass
    return out


def measure(bars):
    # ---------- 1. situation check ----------
    active_n = 0
    agree_n = 0
    # ---------- 2. data for the criterion ----------
    case_rows = []  # (day, unusual, absforecast)
    counts_cases = 0

    for coin, wins in bars.items():
        # coin's mean daily return over all its windows together
        all_rets = []
        prepared = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.copy()
            df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            nxt = np.full(len(close), np.nan)
            if len(close) > 1:
                nxt[:-1] = close[1:] / close[:-1] - 1.0
            all_rets.append(nxt[np.isfinite(nxt)])
            prepared.append((df, close, fc, nxt))
        if not prepared:
            continue
        allr = np.concatenate(all_rets) if all_rets else np.array([])
        mu = float(np.mean(allr)) if len(allr) else np.nan

        for df, close, fc, nxt in prepared:
            raw = _raw_component(df)
            n = len(close)
            for t in range(n):
                f = fc[t]
                if not np.isfinite(f) or f == 0:
                    continue
                active_n += 1
                # situation: up close breaking a run of >= 2 down closes (inside the window)
                if t >= 3 and np.all(np.isfinite(close[t - 3:t + 1])):
                    sit = (close[t] > close[t - 1]) and (close[t - 1] < close[t - 2]) and (close[t - 2] < close[t - 3])
                else:
                    sit = bool(np.isfinite(raw[t]) and raw[t] != 0)
                if sit and f < 0:
                    agree_n += 1
            # cases
            for t in range(n):
                f = fc[t]
                if not np.isfinite(f) or f >= 0:
                    continue
                if not np.isfinite(nxt[t]) or not np.isfinite(mu):
                    continue
                unusual = -(nxt[t] - mu)
                day = df["timestamp"].iloc[t].floor("D")
                case_rows.append((str(day.date()), float(unusual), abs(float(f))))

    if active_n == 0:
        agreement = None
        passed = True
    else:
        agreement = agree_n / active_n
        passed = agreement >= 0.9

    threshold_txt = "confirm: mean > 0 with t >= 2 over >= 30 cases on >= 30 distinct days and slope > 0; reject: mean < 0 with t <= -2 over >= 30 cases"
    reading = ("Every bar with forecast below 0 is a case (the plan calls each a new short bet; horizon 1 bar so all are on the grid); "
               "the coin's drift is its mean close-to-close daily return over all its windows; the t is the day-clustered t "
               "(deviations summed per day, SE = sqrt(G/(G-1) * sum of squared day sums) / n); the slope is OLS of the unusual move on abs(forecast); "
               "the situation is an up close after two or more down closes in the same window, read from the raw component where fewer than 3 prior bars exist.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": "mean short-direction unusual 1-day move", "value": None,
                             "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": "Fewer than 90 % of the bars with a non-zero forecast are short bars on an up close breaking a run of two or more down closes, as the plan's situation requires.",
            "reading": reading,
        }

    n = len(case_rows)
    days = sorted(set(r[0] for r in case_rows))
    G = len(days)
    x = np.array([r[1] for r in case_rows], dtype=float)
    a = np.array([r[2] for r in case_rows], dtype=float)

    mean = float(np.mean(x)) if n else None
    tstat = None
    if n >= 2 and G >= 2:
        dev = x - mean
        s = pd.Series(dev).groupby([r[0] for r in case_rows]).sum().to_numpy()
        var = (G / (G - 1.0)) * float(np.sum(s ** 2)) / (n ** 2)
        if var > 0:
            tstat = float(mean / np.sqrt(var))
    slope = None
    if n >= 2 and len(np.unique(a)) >= 2:
        slope = float(np.polyfit(a, x, 1)[0])
    slope_pass = (slope is not None and slope > 0)

    main = {"name": "mean short-direction unusual 1-day move", "value": mean,
            "statistic": ({"name": "day-clustered t of the mean", "value": tstat} if tstat is not None else None),
            "threshold": threshold_txt}
    supp = {"name": "slope of unusual move on abs(forecast)", "value": slope,
            "passed": (bool(slope_pass) if slope is not None else None)}
    counts = {"cases": int(n), "distinct days": int(G)}

    if n < 30 or G < 30:
        status = "not observable"
        decided = "The plan's minimum of 30 cases on 30 distinct days is not reached (%d cases, %d days)." % (n, G)
    elif tstat is None:
        status = "inconclusive"
        decided = "The t of the mean could not be computed (zero dispersion), so neither the confirm nor the reject rule is met."
    elif mean > 0 and tstat >= 2 and slope_pass:
        status = "confirmed"
        decided = "Confirm rule: mean short-direction unusual move above 0 with t >= 2 over at least 30 cases on 30 days, and positive slope."
    elif mean < 0 and tstat <= -2:
        status = "rejected"
        decided = "Reject rule: mean short-direction unusual move below 0 with t <= -2 over at least 30 cases."
    elif mean > 0 and tstat >= 2 and not slope_pass:
        status = "inconclusive"
        decided = "Inconclusive rule: a confirm-strength mean with a slope not above 0."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: the t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
