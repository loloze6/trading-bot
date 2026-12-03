import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    COMP = "ma_proximity"

    def _get_raw(df):
        col = "debug_info.components.%s.last_history_value" % COMP
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" not in df.columns:
            return out
        for i, v in enumerate(df["debug_info.components"].tolist()):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(COMP)
                if isinstance(c, str):
                    try:
                        c = json.loads(c)
                    except Exception:
                        c = None
                if isinstance(c, dict):
                    val = c.get("last_history_value")
                    try:
                        out[i] = float(val)
                    except Exception:
                        pass
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _get_raw(df)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            active = np.isfinite(fc) & (fc != 0)
            # situation: the proximity of the close to its 200-day mean, in usual swings, is defined
            # (1 / (1 + max(0, gap)) lies in (0, 1]); the expected side is long
            situ = np.isfinite(raw) & (raw > 0) & (raw <= 1 + 1e-9) & np.isfinite(close)
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc > 0)).sum())
    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)

    main_name = "slope t of 5-bar excess return on forecast (deviations summed per day)"
    thr = "confirm if t >= 2 (with top-minus-bottom third > 0); reject if t <= -2"
    reading = ("The situation is read as the bars where the proximity component's raw value is recorded and lies in (0, 1] "
               "(a close at or below the mean counts as gap 0), with a long forecast; cases are grid bars with forecast > 0 "
               "and a 5-bar return inside the window, holding is the coin's mean over all its windows' grid bars, the slope's t "
               "uses an OLS with intercept and day-clustered (CR1) errors, and thirds are the n//3 lowest and highest forecasts "
               "by stable sort.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Only %.1f%% of the bars with a non-zero forecast are long bars where the closeness-to-200-day-mean "
                           "component is defined, below the 90%% needed." % (100 * agreement)),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    xs, ys, days = [], [], []
    for coin, wins in bars.items():
        coin_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce").dt.floor("D")
            n = len(df)
            for p in range(0, n - H, H):
                c0, c1 = close[p], close[p + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                if np.isfinite(fc[p]) and fc[p] > 0 and not pd.isna(ts.iloc[p]):
                    coin_cases.append((fc[p], r, ts.iloc[p]))
        if len(coin_rets) == 0:
            continue
        mu = float(np.mean(coin_rets))
        for f, r, d in coin_cases:
            xs.append(f)
            ys.append(r - mu)
            days.append(d)

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n_cases = int(len(x))
    n_days = int(len(set(days))) if n_cases else 0
    counts = {"independent 5-bar cases (days) in the regime": n_days, "cases (coin-bars)": n_cases}

    if n_days < 30:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "Fewer than the plan's minimum of 30 independent 5-bar cases (days) in the regime (%d)." % n_days,
            "reading": reading,
        }

    # OLS with day-clustered errors
    slope = None
    t = None
    if n_cases >= 3 and np.var(x) > 0:
        X = np.column_stack([np.ones(n_cases), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        e = y - X @ beta
        day_index = pd.Series(pd.Index(days)).astype("int64").to_numpy() if False else None
        dkeys = pd.factorize(pd.Series(days))[0]
        G = int(dkeys.max() + 1)
        scores = np.zeros((G, 2))
        np.add.at(scores, dkeys, X * e[:, None])
        meat = scores.T @ scores
        corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - 2.0)) if G > 1 else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        t = float(slope / se) if np.isfinite(se) and se > 0 else None

    # supporting check: top third minus bottom third
    k = n_cases // 3
    diff = None
    if k >= 1:
        order = np.argsort(x, kind="stable")
        diff = float(np.mean(y[order[-k:]]) - np.mean(y[order[:k]]))
    sup_pass = None if diff is None else bool(diff > 0)

    if t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in the forecast), so the result is inconclusive."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the top-minus-bottom-third difference is positive."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: closer pullbacks rise less, or keep falling more."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the top-minus-bottom-third difference is 0 or below, which is inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2, which is inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if t is None else {"name": "slope t, day-clustered", "value": t},
            "threshold": thr,
        },
        "supporting_check": {
            "name": "mean excess 5-bar return, top third minus bottom third of forecasts",
            "value": diff,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
