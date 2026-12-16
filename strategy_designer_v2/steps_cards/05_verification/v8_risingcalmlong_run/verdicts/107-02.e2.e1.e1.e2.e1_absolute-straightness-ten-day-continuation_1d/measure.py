import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    MIN_CASES = 30

    # ---------- 1. Situation check: active bars must be bars with a 10-day net climb, on the long side ----------
    n_active = 0
    n_agree = 0
    n_active_unreadable = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").to_numpy(dtype=float)
            n = len(d)
            ret10 = np.full(n, np.nan)
            if n > H:
                ret10[H:] = close[H:] / close[:-H] - 1.0
            for i in range(n):
                f = fc[i]
                if not np.isfinite(f) or f == 0:
                    continue
                if not np.isfinite(ret10[i]):
                    n_active_unreadable += 1
                    continue
                n_active += 1
                if ret10[i] > 0 and f > 0:
                    n_agree += 1
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"independent cases": None},
            "decided_by": (
                "Fewer than 90 % of the bars with a non-zero forecast are bars with a positive 10-day net return "
                "and a positive (long) forecast, so the config does not do what the plan's Fidelity situation says."
                if n_active > 0 else
                "No active bar could be checked against the plan's situation (10-day net return above 0, long)."
            ),
            "reading": (
                "Active bars whose 10-day return cannot be computed inside their window (the first 10 rows) are "
                "left out of the agreement share."
            ),
        }

    # ---------- 2. Criterion ----------
    # coin's mean 10-bar return over all windows, on the non-overlapping grid (positions 0, 10, 20, ... of each window)
    coin_grid_rets = {}
    cases = []  # (coin, forecast, ret)
    for coin, wins in bars.items():
        rets_all = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").to_numpy(dtype=float)
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                rets_all.append(r)
                f = fc[i]
                if np.isfinite(f) and f != 0:
                    cases.append((coin, float(f), float(r)))
        coin_grid_rets[coin] = float(np.mean(rets_all)) if len(rets_all) > 0 else np.nan

    xs, ys = [], []
    for coin, f, r in cases:
        m = coin_grid_rets.get(coin, np.nan)
        if not np.isfinite(m):
            continue
        xs.append(f)
        ys.append(r - m)
    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n_cases = int(len(x))

    reading = (
        "Cases are grid bars (positions 0, 10, 20, ... of each window) with a non-zero forecast and a close 10 bars "
        "later in the same window; the coin's mean 10-bar return is taken on that same grid over all its windows; "
        "the slope's t is the ordinary least-squares t (intercept included); the top third is the first ceil(n/3) "
        "cases sorted by forecast descending (stable order for ties); the plan's 'fewer than 30 cases' rule is "
        "reported as not observable per the workflow; active bars in a window's first 10 rows are left out of the "
        "situation agreement."
    )

    slope = None
    t_slope = None
    if n_cases >= 3 and np.var(x) > 0:
        xm, ym = x.mean(), y.mean()
        sxx = np.sum((x - xm) ** 2)
        b = np.sum((x - xm) * (y - ym)) / sxx
        a = ym - b * xm
        resid = y - (a + b * x)
        s2 = np.sum(resid ** 2) / (n_cases - 2)
        se = np.sqrt(s2 / sxx) if s2 > 0 else np.nan
        slope = float(b)
        t_slope = float(b / se) if np.isfinite(se) and se > 0 else None

    top_mean = None
    if n_cases > 0:
        k = int(np.ceil(n_cases / 3.0))
        order = np.argsort(-x, kind="mergesort")
        top_mean = float(np.mean(y[order[:k]]))
    top_pass = None if top_mean is None else bool(top_mean > 0)

    main = {
        "name": "pooled OLS slope of excess 10-bar return on forecast",
        "value": slope,
        "statistic": {"name": "OLS slope t", "value": t_slope} if t_slope is not None else None,
        "threshold": "confirm if t >= 2 (with top-third mean excess > 0); reject if t <= -2",
    }
    support = {
        "name": "mean excess 10-bar return of top third of cases by forecast",
        "value": top_mean,
        "passed": top_pass,
    }
    counts = {"independent cases": n_cases}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_cases} independent cases, fewer than the plan's minimum of 30."
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t cannot be computed (no variation), so it meets neither the confirm nor the reject rule."
    elif t_slope >= 2:
        if top_pass:
            status = "confirmed"
            decided = "The slope's t is at least 2 and the top-third mean excess return is above 0."
        else:
            status = "inconclusive"
            decided = "The slope's t is at least 2 but the top-third mean excess return is at or below 0."
    elif t_slope <= -2:
        status = "rejected"
        decided = "The slope's t is at most -2."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
