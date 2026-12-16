import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    RET_PERIOD = 10

    # ---------- 1. Situation check ----------
    # The plan's situation: the coin's 10-day return > 0. The expected side is short.
    # The 10-day return is a detector component that is not recorded, so it is recomputed from the
    # closes inside each window. Bars without 10 earlier bars in the window cannot be checked and are left out.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            ret10 = close / close.shift(RET_PERIOD) - 1.0
            active = fc.notna() & (fc != 0) & ret10.notna()
            n_active += int(active.sum())
            agree = active & (ret10 > 0) & (fc < 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading_check = ("The 10-day return is recomputed as close[t]/close[t-10]-1 inside each window, and active bars "
                     "without 10 earlier bars in their window are left out of the agreement")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {
                "name": "|forecast|-weighted mean short-side excess 10-bar return",
                "value": None,
                "statistic": None,
                "threshold": "confirm: above 0 with t >= 2 (day-clustered); reject: below 0 with t <= -2",
            },
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active)},
            "decided_by": ("Fewer than 90% of the active bars are short bars with the 10-day return above 0"
                           if n_active > 0 else
                           "No active bar could be checked against the plan's situation"),
            "reading": reading_check + ".",
        }

    # ---------- 2. Criterion ----------
    # The coin's mean 10-bar return over all windows, on a non-overlapping grid.
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            n = len(close)
            for i in range(0, n - H, H):
                r = close[i + H] / close[i] - 1.0
                if np.isfinite(r):
                    rets.append(r)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    rows = []
    for coin, wins in bars.items():
        mu = coin_mean.get(coin, np.nan)
        if not np.isfinite(mu):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for i in range(0, n - H, H):
                f = fc[i]
                if not np.isfinite(f) or f >= 0:
                    continue
                r = close[i + H] / close[i] - 1.0
                if not np.isfinite(r):
                    continue
                ex = -(r - mu)
                rows.append((ts.iloc[i].normalize(), abs(f), ex))

    n_cases = len(rows)
    days = sorted(set(r[0] for r in rows))
    n_days = len(days)
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    threshold = "confirm: above 0 with t >= 2 (cases of one day summed) and Spearman > 0; reject: below 0 with t <= -2"
    reading = (reading_check + "; cases are the bars at grid positions 0, 10, 20, ... of each window with a forecast "
               "below 0 and a close 10 bars later in the same window, the coin's mean is that of all its non-overlapping "
               "10-bar returns over all windows, the t uses the weighted deviations summed per UTC day, and the plan's "
               "'fewer than 30 cases on at least 20 distinct days' is read as needing at least 30 cases and at least 20 days.")

    m = None
    t = None
    rho = None
    if n_cases > 0:
        w = np.array([r[1] for r in rows], dtype=float)
        x = np.array([r[2] for r in rows], dtype=float)
        day = [r[0] for r in rows]
        sw = w.sum()
        if sw > 0:
            m = float(np.sum(w * x) / sw)
            contrib = pd.Series(w * (x - m) / sw).groupby(pd.Index(day)).sum().to_numpy()
            G = len(contrib)
            if G > 1:
                var = (G / (G - 1.0)) * np.sum(contrib ** 2)
                se = np.sqrt(var)
                if se > 0:
                    t = float(m / se)
        if n_cases > 2 and np.std(w) > 0 and np.std(x) > 0:
            rho_val = stats.spearmanr(w, x).correlation
            rho = float(rho_val) if np.isfinite(rho_val) else None

    sup_passed = None if rho is None else bool(rho > 0)
    main = {
        "name": "|forecast|-weighted mean short-side excess 10-bar return",
        "value": m,
        "statistic": None if t is None else {"name": "t of the weighted mean, cases of one day summed", "value": t},
        "threshold": threshold,
    }
    supporting = {"name": "Spearman(|forecast|, short-side excess return)", "value": rho, "passed": sup_passed}

    if n_cases < 30 or n_days < 20:
        status = "not observable"
        decided_by = (f"The minimum of 30 cases on at least 20 distinct days is not reached "
                      f"({n_cases} cases on {n_days} days).")
    elif m is None or t is None:
        status = "inconclusive"
        decided_by = "The weighted mean or its t could not be computed, so neither the confirm nor the reject rule is met."
    elif m > 0 and t >= 2 and sup_passed is True:
        status = "confirmed"
        decided_by = "The weighted mean short-side excess return is above 0 with t >= 2 and the Spearman correlation is above 0."
    elif m < 0 and t <= -2:
        status = "rejected"
        decided_by = "The weighted mean short-side excess return is below 0 with t <= -2: the coin rises against the short."
    elif t >= 2:
        status = "inconclusive"
        decided_by = "t >= 2 but the Spearman correlation is 0 or below (or not computable), which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided_by = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
