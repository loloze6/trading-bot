import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    BAND = 2.0
    RAW = "debug_info.components.wide_low_close.last_history_value"

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(df["close"], errors="coerce").values
            high = pd.to_numeric(df["high"], errors="coerce").values
            low = pd.to_numeric(df["low"], errors="coerce").values
            raw = (pd.to_numeric(df[RAW], errors="coerce").values
                   if RAW in df.columns else np.full(len(df), np.nan))
            rng = high - low
            for i in range(len(df)):
                if f[i] == 0:
                    continue
                if i == 0 or not np.isfinite(close[i - 1]) or not np.isfinite(close[i]):
                    continue  # down-day condition cannot be read inside the window
                n_active += 1
                down = close[i] < close[i - 1]
                r = raw[i]
                if not np.isfinite(r):
                    if i >= 30:
                        base = np.nanmean(rng[i - 30:i])
                        r = (high[i] - close[i]) / base if base and np.isfinite(base) and base > 0 else np.nan
                width_ok = True if not np.isfinite(r) else (r >= 0)
                if down and width_ok and f[i] < 0:
                    n_agree += 1
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)
    if n_active > 0 and not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Fewer than 90 % of the active bars are down days (close below the prior close) with a short "
                          "forecast and a non-negative (high - close) / mean 30-day range, as the Fidelity's situation requires.",
            "reading": "Bars whose prior close lies outside the window are left out of the check; regime is not checked here.",
        }

    # ---------- 2. criterion ----------
    cases = []  # (day, unusual, |forecast|)
    for coin, wins in bars.items():
        # coin's normal 5-bar drift over all windows (non-overlapping grid)
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    rets.append(c[p + H] / c[p] - 1.0)
        if len(rets) == 0:
            continue
        drift = float(np.mean(rets))
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            c = pd.to_numeric(df["close"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            ref = 0.0
            used_cells = set()
            for i in range(len(df)):
                if f[i] >= 0:
                    ref = 0.0
                    continue
                m = -f[i]
                if m - ref >= BAND:
                    ref = m
                    cell = i // H
                    if cell in used_cells:
                        continue
                    used_cells.add(cell)
                    if i + H < len(df) and np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                        r = c[i + H] / c[i] - 1.0
                        u = -(r - drift)
                        cases.append((ts.iloc[i].strftime("%Y-%m-%d"), u, m))
                else:
                    ref = min(ref, m)

    n = len(cases)
    days = sorted(set(d for d, _, _ in cases))
    G = len(days)
    counts = {"cases": int(n), "distinct days": int(G)}
    mm_name = "mean unusual 5-bar move of the cases, short direction"
    thr = "confirm: mean > 0 and t >= 2 with supporting difference > 0; reject: t <= -2"
    reading = ("Cases are the first forecast fall of >= 2 points (from the lowest short level since the last bet, reset "
               "at flat) in each 5-bar grid cell of a window with a full 5-bar return; the day-pooled t uses a "
               "cluster-robust standard error with G/(G-1) correction; top/bottom halves are the upper and lower n//2 "
               "cases ranked by |forecast| (the middle case dropped when n is odd); bars whose prior close lies "
               "outside the window are left out of the situation check.")

    if n < 30 or G < 30:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": passed},
            "main_measure": {"name": mm_name, "value": float(np.mean([u for _, u, _ in cases])) if n else None,
                             "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "The plan's minimum of 30 cases on at least 30 distinct days is not reached.",
            "reading": reading,
        }

    u = np.array([x[1] for x in cases], dtype=float)
    a = np.array([x[2] for x in cases], dtype=float)
    d = np.array([x[0] for x in cases])
    mean = float(u.mean())
    dev = u - mean
    sums = pd.Series(dev).groupby(d).sum().values
    var = (G / (G - 1.0)) * np.sum(sums ** 2) / (n ** 2) if G > 1 else np.nan
    se = float(np.sqrt(var)) if np.isfinite(var) else np.nan
    t = float(mean / se) if se and np.isfinite(se) and se > 0 else float("nan")

    order = np.argsort(a, kind="mergesort")
    k = n // 2
    bottom = u[order[:k]]
    top = u[order[n - k:]]
    diff = float(top.mean() - bottom.mean()) if k > 0 else None
    sup_pass = bool(diff is not None and diff > 0)

    if np.isfinite(t) and mean > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "Confirm rule met: positive mean unusual move with day-pooled t >= 2 and top-minus-bottom half difference above 0."
    elif np.isfinite(t) and t <= -2:
        status = "rejected"
        decided = "Reject rule met: day-pooled t <= -2, these days rebound against the coin's drift."
    else:
        status = "inconclusive"
        if np.isfinite(t) and t >= 2 and not sup_pass:
            decided = "Inconclusive: t >= 2 but the supporting difference is <= 0."
        else:
            decided = "Inconclusive: t lies between -2 and 2 (neither confirm nor reject rule met)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": {"name": mm_name, "value": mean,
                         "statistic": {"name": "t of the mean, cases pooled by day",
                                       "value": t if np.isfinite(t) else None},
                         "threshold": thr},
        "supporting_check": {"name": "mean unusual move, top half minus bottom half of |forecast|",
                             "value": diff, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
