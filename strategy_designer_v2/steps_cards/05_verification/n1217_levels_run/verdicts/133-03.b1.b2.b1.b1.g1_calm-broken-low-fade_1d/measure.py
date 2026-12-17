import numpy as np
import pandas as pd
from scipy import stats


def _swing_low_flags(low, side=2):
    # A bar is a swing low when its low is the lowest of the bars `side` before and `side` after it.
    n = len(low)
    flags = np.zeros(n, dtype=bool)
    for j in range(side, n - side):
        seg = low[j - side:j + side + 1]
        if np.all(np.isfinite(seg)) and low[j] <= np.min(seg):
            flags[j] = True
    return flags


def _tested_low_count(low, close, period=90, side=2, band=2.0):
    """Count of swing lows within `band` % of the lowest swing low at or above the close,
    over the past `period` bars, bar t excluded. Returns NaN where the lookback is not full
    inside the window (the window's earlier bars are not recorded)."""
    n = len(close)
    flags = _swing_low_flags(low, side)
    out = np.full(n, np.nan)
    for t in range(n):
        start = t - period
        if start - side < 0:
            continue  # lookback (and its pivots' left neighbours) not fully inside the window
        # history ends at t-1; a pivot needs its `side` right neighbours inside that history
        last_pivot = t - 1 - side
        idx = np.arange(start, last_pivot + 1)
        idx = idx[flags[idx]]
        c = close[t]
        if len(idx) == 0 or not np.isfinite(c):
            out[t] = 0.0
            continue
        lows = low[idx]
        above = lows[lows >= c]
        if len(above) == 0:
            out[t] = 0.0
            continue
        ref = np.min(above)
        out[t] = float(np.sum(np.abs(lows - ref) <= band / 100.0 * ref))
    return out


def measure(bars):
    H = 10
    MIN_CASES = 30

    # ---------- 1. Situation check ----------
    n_active_eval = 0
    n_agree = 0
    n_active_total = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            d = df.copy()
            if "timestamp" in d.columns:
                d = d.sort_values("timestamp").reset_index(drop=True)
            low = d["low"].to_numpy(dtype=float)
            close = d["close"].to_numpy(dtype=float)
            f = pd.to_numeric(d["forecast"], errors="coerce").to_numpy(dtype=float)
            cnt = _tested_low_count(low, close)
            active = np.isfinite(f) & (f != 0)
            n_active_total += int(active.sum())
            ev = active & np.isfinite(cnt)
            n_active_eval += int(ev.sum())
            n_agree += int((ev & (cnt >= 3) & (f < 0)).sum())

    if n_active_eval > 0:
        agreement = n_agree / n_active_eval
        passed = agreement >= 0.9
    else:
        agreement = None
        passed = True  # nothing evaluable: no evidence of a mismatch

    reading_check = ("situation recomputed only on active bars with a full 90-bar lookback inside their window "
                     "(swing lows with 2 bars each side, confirmed before bar t, counted within 2 % either side of "
                     "the lowest swing low at or above the close), expected side short")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": "|forecast|-weighted mean short-side excess 10-bar return",
                             "value": None, "statistic": None,
                             "threshold": "above 0 with t >= 2 to confirm; t <= -2 to reject"},
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active_eval), "active bars": int(n_active_total)},
            "decided_by": (f"only {agreement:.1%} of the checkable active bars are short bars with the close below a "
                           f"90-day swing-low cluster of 3 or more bounces, under the 90 % required"),
            "reading": reading_check + ".",
        }

    # ---------- 2. Criterion ----------
    # Coin drift: mean 10-bar return on the non-overlapping grid of all its windows
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            d = df.sort_values("timestamp").reset_index(drop=True) if "timestamp" in df.columns else df.reset_index(drop=True)
            c = d["close"].to_numpy(dtype=float)
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    rets.append(c[i + H] / c[i] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    xs, ws, days = [], [], []
    for coin, wins in bars.items():
        if not np.isfinite(drift.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            d = df.sort_values("timestamp").reset_index(drop=True) if "timestamp" in df.columns else df.reset_index(drop=True)
            c = d["close"].to_numpy(dtype=float)
            f = pd.to_numeric(d["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(d["timestamp"], utc=True) if "timestamp" in d.columns else None
            for i in range(0, len(c) - H, H):
                if not (np.isfinite(f[i]) and f[i] < 0):
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                r = c[i + H] / c[i] - 1.0
                xs.append(-(r - drift[coin]))
                ws.append(abs(f[i]))
                days.append(str(ts.iloc[i].date()) if ts is not None else f"{w}_{i}")

    xs = np.array(xs, dtype=float)
    ws = np.array(ws, dtype=float)
    n_cases = int(len(xs))
    n_days = int(len(set(days)))
    counts = {"grid cases": n_cases, "days": n_days}

    name = "|forecast|-weighted mean short-side excess 10-bar return"
    threshold = "weighted mean above 0 with t >= 2 (and Spearman > 0) to confirm; t <= -2 to reject"
    reading = (reading_check + "; drift is the coin's mean 10-bar return on the non-overlapping grid of all its "
               "windows, and the weighted mean's t sums the weighted deviations per day (n days, ddof 1 scaling).")

    if n_cases < MIN_CASES:
        m = float(np.sum(ws * xs) / np.sum(ws)) if n_cases > 0 and np.sum(ws) > 0 else None
        return {
            "status": "not observable",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
            "main_measure": {"name": name, "value": m, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "Spearman(|forecast|, short-side excess)", "value": None, "passed": None},
            "counts": counts,
            "decided_by": f"only {n_cases} grid cases, under the plan's minimum of 30.",
            "reading": reading,
        }

    W = np.sum(ws)
    m = float(np.sum(ws * xs) / W)
    dev = pd.Series(ws * (xs - m)).groupby(pd.Series(days)).sum().to_numpy()
    nd = len(dev)
    if nd > 1:
        se = np.sqrt(np.sum(dev ** 2) * nd / (nd - 1)) / W
        t = float(m / se) if se > 0 else float("nan")
    else:
        t = float("nan")

    rho = stats.spearmanr(ws, xs).correlation if n_cases > 2 else np.nan
    rho = float(rho) if np.isfinite(rho) else None
    corr_pass = (rho is not None) and (rho > 0)

    if np.isfinite(t) and m > 0 and t >= 2 and corr_pass:
        status = "confirmed"
        decided = "the weighted mean is above 0 with t >= 2 and the Spearman correlation is above 0 (confirm rule)."
    elif np.isfinite(t) and t <= -2:
        status = "rejected"
        decided = "the weighted mean has t <= -2: the coin rose beyond its drift after these breaks (reject rule)."
    elif np.isfinite(t) and m > 0 and t >= 2 and not corr_pass:
        status = "inconclusive"
        decided = "a confirming t with a Spearman correlation of 0 or below (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "the t lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {"name": name, "value": m,
                         "statistic": {"name": "t of the weighted mean, same-day cases pooled",
                                       "value": t if np.isfinite(t) else None},
                         "threshold": threshold},
        "supporting_check": {"name": "Spearman(|forecast|, short-side excess)", "value": rho, "passed": bool(corr_pass)},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
