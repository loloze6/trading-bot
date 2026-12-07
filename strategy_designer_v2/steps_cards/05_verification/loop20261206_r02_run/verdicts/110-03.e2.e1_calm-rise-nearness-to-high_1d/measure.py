import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.high_proximity.last_history_value"
    POST = "debug_info.components.high_proximity.post_pipeline_value"
    H = 10

    # ---------- 1. Situation check: nearness to the 60-day closing high, long side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = pd.to_numeric(df[RAW], errors="coerce") if RAW in df.columns else pd.Series(np.nan, index=df.index)
            active = fc.notna() & (fc != 0)
            # the situation: a nearness to the 60-day closing high is defined (proximity in (0, 1]); side: long
            situ = raw.notna() & np.isfinite(raw) & (raw > 0) & (raw <= 1.0 + 1e-9)
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": "Fewer than 90 % of the bars with a non-zero forecast are long bars with a recorded nearness to the 60-day closing high, so the config does not do what the plan's Fidelity says.",
            "reading": "The situation is taken as a bar with a recorded proximity to the 60-day closing high in (0, 1], and the expected side as long (forecast > 0).",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        # coin's mean 10-bar return over all windows (non-overlapping grid, all bars)
        all_rets = []
        per_window = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            n = len(d)
            for i in range(0, n, H):
                if i + H < n and np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0:
                    r = close[i + H] / close[i] - 1.0
                    all_rets.append(r)
                    per_window.append((d, i, r))
        if len(all_rets) == 0:
            continue
        mu = float(np.mean(all_rets))
        for d, i, r in per_window:
            tr = d.at[i, "regime_trend"] if "regime_trend" in d.columns else None
            ag = d.at[i, "regime_agitation"] if "regime_agitation" in d.columns else None
            if not (str(tr) == "rising" and str(ag) == "calm"):
                continue
            x = pd.to_numeric(pd.Series([d.at[i, POST]]), errors="coerce").iloc[0] if POST in d.columns else np.nan
            if not np.isfinite(x):
                continue
            ts = pd.to_datetime(d.at[i, "timestamp"], utc=True)
            rows.append({"coin": coin, "day": ts.strftime("%Y-%m-%d"), "x": float(x), "y": r - mu})

    n_cases = len(rows)
    n_days = len(set(r["day"] for r in rows))
    counts = {"grid cases in the regime": n_cases, "days": n_days, "active bars": n_active}
    threshold = "confirm: t >= 2 with top-minus-bottom third > 0; reject: t <= -2; else inconclusive"
    reading = ("Regime bars are grid bars with regime_trend 'rising' and regime_agitation 'calm'; the coin's mean "
               "10-bar return is over its non-overlapping grid in all windows; grid cases without a recorded "
               "post_pipeline_value are left out; the slope's t uses day-clustered standard errors with the usual "
               "G/(G-1)*(N-1)/(N-2) correction; thirds are cut by the forecast-sorted order with numpy array_split.")

    if n_cases < 30:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": passed},
            "main_measure": {"name": "slope t of excess 10-bar return on forecast", "value": None,
                             "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "top minus bottom third mean excess return", "value": None, "passed": None},
            "counts": counts,
            "decided_by": "Fewer than 30 grid cases in the regime across all coins and windows.",
            "reading": reading,
        }

    df = pd.DataFrame(rows)
    x = df["x"].to_numpy(float)
    y = df["y"].to_numpy(float)
    X = np.column_stack([np.ones(n_cases), x])
    slope = None
    t = None
    try:
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        e = y - X @ beta
        meat = np.zeros((2, 2))
        groups = df.groupby("day").indices
        G = len(groups)
        for _, idx in groups.items():
            s = X[idx].T @ e[idx]
            meat += np.outer(s, s)
        if G > 1:
            corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - 2.0))
            V = corr * XtX_inv @ meat @ XtX_inv
            se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
            slope = float(beta[1])
            t = float(slope / se) if np.isfinite(se) and se > 0 else None
        else:
            slope = float(beta[1])
    except np.linalg.LinAlgError:
        pass

    order = np.argsort(x, kind="mergesort")
    parts = np.array_split(order, 3)
    diff = float(np.mean(y[parts[2]]) - np.mean(y[parts[0]])) if len(parts[0]) and len(parts[2]) else None
    sup_pass = None if diff is None else bool(diff > 0)

    if t is not None and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the top-minus-bottom-third difference is above 0."
    elif t is not None and t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the top-minus-bottom-third difference is at or below 0."
    elif t is not None and t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2 (or cannot be computed)."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": passed},
        "main_measure": {"name": "slope of excess 10-bar return on forecast (day-clustered)",
                         "value": slope,
                         "statistic": None if t is None else {"name": "slope t, day-clustered", "value": t},
                         "threshold": threshold},
        "supporting_check": {"name": "top minus bottom third mean excess 10-bar return",
                             "value": diff, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
