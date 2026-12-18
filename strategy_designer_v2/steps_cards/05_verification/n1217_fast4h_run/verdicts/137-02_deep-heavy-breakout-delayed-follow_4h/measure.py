import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    BAND = 2.0
    MIN_DAYS = 100
    RAW = "debug_info.components.deep_heavy_break.last_history_value"

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy()
            d["timestamp"] = pd.to_datetime(d["timestamp"], utc=True)
            d = d.sort_values("timestamp").reset_index(drop=True)
            close = d["close"].astype(float)
            high = d["high"].astype(float)
            fc = d["forecast"].astype(float).fillna(0.0)
            prior_high = high.shift(1).rolling(6, min_periods=6).max()
            sit = close > prior_high
            # Where the prior 24h high is not inside the window (first 6 rows), use the raw component (>0 only on a breakout)
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
                fallback = raw > 0
                sit = sit.where(prior_high.notna(), fallback)
            else:
                sit = sit.where(prior_high.notna(), False)
            sit = sit.fillna(False).astype(bool)
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & sit & (fc > 0)).sum())
            prepared.setdefault(coin, {})[w] = (d, close, fc)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "forecast-weighted mean excess 3-bar return of the bets"
    threshold = "confirm: > 0 with t >= 2 (and top-minus-bottom third > 0); reject: < 0 with t <= -2"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": "Fewer than 90 % of the bars with a nonzero forecast are long bars closing above the prior 24h high (close > max(high[t-6..t-1])), the plan's situation and side.",
            "reading": "Situation computed from prices within each window; on a window's first 6 rows, where the prior 24h high is not recorded, the raw component > 0 stands for it.",
        }

    # ---------- 2. criterion ----------
    cases = []  # (coin, excess, forecast, day)
    for coin, wins in prepared.items():
        # coin's mean 3-bar return over all its windows, non-overlapping grid
        grid_rets = []
        for w, (d, close, fc) in wins.items():
            c = close.values
            n = len(c)
            for i in range(0, n - H, H):
                if c[i] > 0 and np.isfinite(c[i]) and np.isfinite(c[i + H]):
                    grid_rets.append(c[i + H] / c[i] - 1.0)
        if len(grid_rets) == 0:
            continue
        mu = float(np.mean(grid_rets))

        for w, (d, close, fc) in wins.items():
            c = close.values
            f = fc.values
            n = len(c)
            ts = d["timestamp"]
            # bets: rise of the long forecast by >= BAND from its lowest level since the last bet (0 after flat)
            ref = 0.0
            bet = np.zeros(n, dtype=bool)
            for i in range(n):
                v = f[i]
                if not np.isfinite(v) or v <= 0:
                    ref = 0.0
                    continue
                if v - ref >= BAND - 1e-12:
                    bet[i] = True
                    ref = v
                else:
                    ref = min(ref, v)
            # once per 3-bar grid cell (first bet in the cell)
            for start in range(0, n, H):
                idx = [i for i in range(start, min(start + H, n)) if bet[i]]
                if not idx:
                    continue
                i = idx[0]
                if i + H >= n:
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                r = c[i + H] / c[i] - 1.0
                cases.append((coin, r - mu, float(f[i]), ts.iloc[i].date()))

    n_cases = len(cases)
    days = sorted(set(cd[3] for cd in cases))
    n_days = len(days)
    counts = {"separate days with cases": n_days, "cases": n_cases}
    sit_out = {"agreement": None if agreement is None else float(agreement), "passed": passed}
    reading = ("Cases are the first bet (long forecast rising >= 2 points from its lowest level since the last bet, "
               "from 0 after a flat) in each 3-bar grid cell from each window's first row; the coin mean is over the "
               "non-overlapping 3-bar grid of all its windows; t is the day-clustered t of the forecast-weighted mean "
               "(weighted deviations summed per UTC day); the thirds are n//3 cases by forecast, compared on unweighted "
               "means; fewer than 100 days gives 'not observable'.")

    if n_days < MIN_DAYS:
        return {
            "status": "not observable",
            "situation_check": sit_out,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": f"The minimum of 100 separate days with cases is not reached ({n_days}).",
            "reading": reading,
        }

    x = np.array([cd[1] for cd in cases], dtype=float)
    wt = np.array([cd[2] for cd in cases], dtype=float)
    dkey = [cd[3] for cd in cases]
    sw = wt.sum()
    m = float((wt * x).sum() / sw)
    dev = pd.Series(wt * (x - m)).groupby(pd.Series(dkey)).sum().values
    G = len(dev)
    var = (dev ** 2).sum() / sw ** 2 * (G / (G - 1)) if G > 1 else np.nan
    t = float(m / np.sqrt(var)) if var > 0 and np.isfinite(var) else 0.0

    order = np.argsort(wt, kind="mergesort")
    k = n_cases // 3
    if k > 0:
        diff = float(x[order[-k:]].mean() - x[order[:k]].mean())
        sup_pass = bool(diff > 0)
    else:
        diff, sup_pass = None, False

    if m > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The forecast-weighted mean excess 3-bar return is positive with t >= 2 and the top-third minus bottom-third difference is above 0."
    elif m < 0 and t <= -2:
        status = "rejected"
        decided = "The forecast-weighted mean excess 3-bar return is negative with t <= -2."
    elif t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the top-third minus bottom-third difference is not above 0, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": sit_out,
        "main_measure": {"name": main_name, "value": m,
                         "statistic": {"name": "t of the mean, cases of one day summed", "value": t},
                         "threshold": threshold},
        "supporting_check": {"name": "top-third minus bottom-third mean excess 3-bar return (ranked by forecast)",
                             "value": diff, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
