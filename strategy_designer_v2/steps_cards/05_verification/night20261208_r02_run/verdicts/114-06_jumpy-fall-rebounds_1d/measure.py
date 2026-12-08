import numpy as np
import pandas as pd


def measure(bars):
    H = 14
    LOOK = 28
    RAW = "debug_info.components.top_loss_share.last_history_value"

    # ---------- 1. Situation check: 28-day fall with a positive top-loss share, long side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            raw = (pd.to_numeric(d[RAW], errors="coerce").values
                   if RAW in d.columns else np.full(len(d), np.nan))
            for i in range(len(d)):
                if fc[i] == 0:
                    continue
                n_active += 1
                if i >= LOOK and np.isfinite(close[i]) and np.isfinite(close[i - LOOK]):
                    falling = close[i] < close[i - LOOK]
                else:
                    # 28 bars back lie before the window's first row: the raw share
                    # is recorded only on bars of the falling-window regime
                    falling = np.isfinite(raw[i])
                share_pos = np.isfinite(raw[i]) and raw[i] > 0
                if falling and share_pos and fc[i] > 0:
                    n_agree += 1
    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.90)

    main_name = "forecast-weighted mean excess 14-bar return of cases (forecast > 0)"
    threshold = "confirm: > 0 with t >= 2 and high-minus-low > 0; reject: < 0 with t <= -2"
    reading = ("Cases are grid bars (positions 0, 14, 28, ... of each window) with forecast > 0 and a close 14 bars "
               "later in the same window; the coin's holding mean is the mean of its non-overlapping 14-bar grid "
               "returns over all its windows; t is the weighted mean over a standard error clustered by UTC day "
               "(day sums of weighted deviations, G/(G-1) correction); the median split excludes cases equal to the "
               "median and compares unweighted means; the plan's 'fewer is inconclusive' minimum is reported as "
               "'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on long side": int(n_agree)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars of a 28-day fall with a "
                           "positive top-loss share, as the plan's Fidelity requires."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    # coin holding mean of 14-bar grid returns over all windows
    coin_mean = {}
    cases = []
    for coin, wins in bars.items():
        all_r = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            for i in range(0, len(d) - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_r.append(r)
                if np.isfinite(fc[i]) and fc[i] > 0:
                    cases.append((coin, float(r), float(fc[i]), ts.iloc[i].strftime("%Y-%m-%d")))
        coin_mean[coin] = float(np.mean(all_r)) if all_r else np.nan

    rows = [(c, r - coin_mean[c], f, day) for (c, r, f, day) in cases if np.isfinite(coin_mean[c])]
    n_cases = len(rows)
    days = sorted(set(r[3] for r in rows))
    n_days = len(days)
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    value = None
    tval = None
    diff = None
    if n_cases > 0:
        ex = np.array([r[1] for r in rows])
        f = np.array([r[2] for r in rows])
        dy = np.array([r[3] for r in rows])
        sw = f.sum()
        value = float((ex * f).sum() / sw)
        dev = f * (ex - value)
        day_sums = pd.Series(dev).groupby(dy).sum().values
        G = len(day_sums)
        if G > 1:
            var = (day_sums ** 2).sum() / sw ** 2 * G / (G - 1)
            se = np.sqrt(var)
            tval = float(value / se) if se > 0 else None
        med = np.median(f)
        hi = ex[f > med]
        lo = ex[f < med]
        if len(hi) > 0 and len(lo) > 0:
            diff = float(hi.mean() - lo.mean())

    sup_passed = None if diff is None else bool(diff > 0)
    supporting = {"name": "mean excess return above minus below median forecast", "value": diff, "passed": sup_passed}
    stat = {"name": "t of weighted mean, day-clustered", "value": tval} if tval is not None else None

    if n_cases < 200 or n_days < 100:
        status = "not observable"
        decided = f"The minimum of 200 cases on 100 distinct days is not reached ({n_cases} cases, {n_days} days)."
    elif tval is None:
        status = "inconclusive"
        decided = "The t-statistic cannot be computed, so neither the confirm nor the reject rule is met."
    elif value > 0 and tval >= 2 and sup_passed:
        status = "confirmed"
        decided = "The forecast-weighted mean excess 14-bar return is above 0 with t >= 2 and the high-minus-low difference is positive."
    elif value < 0 and tval <= -2:
        status = "rejected"
        decided = "The forecast-weighted mean excess 14-bar return is below 0 with t <= -2."
    elif tval >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the high-minus-low difference is not positive, so the test is inconclusive."
    else:
        status = "inconclusive"
        decided = "t lies between -2 and 2, so the test is inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": value, "statistic": stat, "threshold": threshold},
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
