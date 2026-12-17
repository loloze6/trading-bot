import json
import numpy as np
import pandas as pd

COMP = "break_depth"
HORIZON = 5
BAND = 2.0
MIN_DAYS = 30


def _raw_component(df):
    """Return the raw value (last_history_value) of the break_depth component per bar, NaN where not recorded."""
    flat = "debug_info.components.%s.last_history_value" % COMP
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
    out = np.full(len(df), np.nan)
    if "debug_info.components" not in df.columns:
        return out
    for k, v in enumerate(df["debug_info.components"].tolist()):
        d = v
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                d = None
        if isinstance(d, dict):
            c = d.get(COMP)
            if isinstance(c, dict):
                val = c.get("last_history_value")
                try:
                    out[k] = float(val)
                except (TypeError, ValueError):
                    pass
    return out


def _situation_from_prices(low, close, period=90, side=2):
    """Fallback: is there a confirmed 2-bar fractal swing low of the prior 90 bars (bar t excluded) above the close."""
    n = len(close)
    swing = np.zeros(n, dtype=bool)
    for i in range(side, n - side):
        ok = True
        for j in range(1, side + 1):
            if not (low[i] < low[i - j] and low[i] < low[i + j]):
                ok = False
                break
        swing[i] = ok
    res = np.zeros(n, dtype=bool)
    for t in range(n):
        lo = max(0, t - period)
        hi = t - side - 1  # swing low at i is confirmed by bar i+side <= t-1
        if hi < lo:
            continue
        idx = np.where(swing[lo:hi + 1])[0] + lo
        if len(idx) and np.any(low[idx] > close[t]):
            res[t] = True
    return res


def _bets_short(f):
    """Bars where the forecast falls (on the short side) by >= BAND from its least-short level since the last bet."""
    bets = np.zeros(len(f), dtype=bool)
    ref = 0.0
    prev_short = False
    for k, x in enumerate(f):
        if not np.isfinite(x) or x >= 0:
            ref = 0.0
            prev_short = False
            continue
        depth = -x
        if not prev_short:
            ref = 0.0
        if depth - ref >= BAND - 1e-12:
            bets[k] = True
            ref = depth
        else:
            ref = min(ref, depth)
        prev_short = True
    return bets


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin in sorted(bars):
        for w in sorted(bars[coin]):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            raw = _raw_component(df)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            low = pd.to_numeric(df["low"], errors="coerce").to_numpy(dtype=float)
            fallback = None
            for k in range(len(df)):
                if f[k] == 0:
                    continue
                n_active += 1
                if np.isfinite(raw[k]):
                    sit = raw[k] != 0
                else:
                    if fallback is None:
                        fallback = _situation_from_prices(low, close)
                    sit = bool(fallback[k])
                if sit and f[k] < 0:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean signed (short) unusual 5-bar move of the cases, day-clustered t"
    thr = "confirm: mean > 0 with t >= 2 and supporting check > 0; reject: mean < 0 with t <= -2; fewer than 30 cases on distinct days: not enough"
    reading = ("A case is the first bar in each non-overlapping 5-bar grid cell (from each window's first row) where the "
               "forecast falls at least 2 points on the short side from its least-short level since the last bet (from 0 after "
               "flat), its return runs from that bar's close to close 5 bars later inside the window (cases without 5 bars left "
               "are dropped), holding is the coin's mean 5-bar return on the grid of all its windows, the t uses the "
               "cases' deviations summed per UTC day with a K/(K-1) correction, the count is the number of distinct days, and "
               "the supporting split puts cases with |forecast| strictly above the median in the upper half.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are bars where the close sits below a 90-day "
                           "swing low with a short forecast (agreement %s)." % (
                               "n/a" if agreement is None else "%.3f" % agreement)),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    # holding: coin's mean 5-bar return on the non-overlapping grid of all its windows
    hold = {}
    for coin in sorted(bars):
        rets = []
        for w in sorted(bars[coin]):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for p in range(0, len(c) - HORIZON, HORIZON):
                if np.isfinite(c[p]) and np.isfinite(c[p + HORIZON]) and c[p] > 0:
                    rets.append(c[p + HORIZON] / c[p] - 1.0)
        hold[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []  # (day, unusual, absf)
    for coin in sorted(bars):
        mu = hold.get(coin, np.nan)
        if not np.isfinite(mu):
            continue
        for w in sorted(bars[coin]):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            bets = _bets_short(f)
            seen = set()
            for k in np.where(bets)[0]:
                cell = k // HORIZON
                if cell in seen:
                    continue
                seen.add(cell)
                if k + HORIZON >= len(c):
                    continue
                if not (np.isfinite(c[k]) and np.isfinite(c[k + HORIZON]) and c[k] > 0):
                    continue
                r = c[k + HORIZON] / c[k] - 1.0
                unusual = -(r - mu)
                day = ts.iloc[k].strftime("%Y-%m-%d")
                cases.append((day, unusual, abs(f[k])))

    n_cases = len(cases)
    days = sorted(set(d for d, _, _ in cases))
    n_days = len(days)
    counts = {"cases": int(n_cases), "cases on distinct days": int(n_days)}

    mean = None
    tval = None
    if n_cases > 0:
        x = np.array([u for _, u, _ in cases], dtype=float)
        mean = float(np.mean(x))
        dev = pd.Series(x - mean).groupby([d for d, _, _ in cases]).sum().to_numpy()
        K = len(dev)
        if K > 1:
            var = np.sum(dev ** 2) / (n_cases ** 2) * K / (K - 1)
            se = np.sqrt(var)
            tval = float(mean / se) if se > 0 else None

    supp_val = None
    supp_pass = None
    if n_cases > 0:
        a = np.array([af for _, _, af in cases], dtype=float)
        x = np.array([u for _, u, _ in cases], dtype=float)
        med = np.median(a)
        up = x[a > med]
        lo = x[a <= med]
        if len(up) > 0 and len(lo) > 0:
            supp_val = float(np.mean(up) - np.mean(lo))
            supp_pass = bool(supp_val > 0)
        else:
            supp_pass = False

    stat = {"name": "t of the mean, cases of one day summed", "value": tval} if tval is not None else None

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = "Fewer than 30 cases on distinct days (%d), the plan's minimum count." % n_days
    elif tval is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean > 0 and tval >= 2:
        if supp_pass:
            status = "confirmed"
            decided = "The mean signed unusual move is above 0 with t >= 2 and the supporting check is positive."
        else:
            status = "inconclusive"
            decided = "t >= 2 but the supporting check (upper minus lower half) is at or below 0, which the plan calls inconclusive."
    elif mean < 0 and tval <= -2:
        status = "rejected"
        decided = "The mean signed unusual move is below 0 with t <= -2: the break snaps back."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": mean, "statistic": stat, "threshold": thr},
        "supporting_check": {"name": "upper minus lower half (median |forecast|) mean signed unusual move",
                             "value": supp_val, "passed": supp_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
