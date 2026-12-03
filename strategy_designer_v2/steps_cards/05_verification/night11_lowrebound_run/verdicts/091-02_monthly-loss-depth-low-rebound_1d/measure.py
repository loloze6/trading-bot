import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    LOOKBACK = 30
    DIST_MAX = 5.0
    MIN_CASES = 30
    MIN_DAYS = 30
    eps = 1e-9

    # ---------- 1. Situation check ----------
    # Situation: close within 5 % above its lowest close of the past 30 bars (bar t included). Side: long.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            low30 = close.rolling(LOOKBACK, min_periods=LOOKBACK).min()
            dist = (close / low30 - 1.0) * 100.0
            computable = dist.notna() & fc.notna()
            active = computable & (fc != 0)
            situ = dist <= DIST_MAX + eps
            agree = active & situ & (fc > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    reading = (
        "Situation computed per window as (close / min of last 30 closes incl. bar t - 1) x 100 <= 5 with long side "
        "forecast > 0, on bars with 30 in-window closes (earlier bars cannot be rebuilt from the record and are left "
        "out of the check); cases are grid bars 0,5,10,... of each window with regime mean_reversion, forecast > 0 "
        "and a 5-bar return inside the window; the coin's drift is the mean 5-bar return on that grid over all its "
        "windows; 'cases from the same day summed into one' is read as an OLS slope of excess return on forecast with "
        "its standard error clustered by UTC day (scores summed per day, G/(G-1) correction); minimum counts not "
        "reached give 'not observable'."
    )

    main_name = "t of the OLS slope of 5-bar excess return on forecast (day-clustered)"
    threshold = "t >= 2 confirms (with mean excess > 0), t <= -2 rejects, otherwise inconclusive"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": (
                "Fewer than 90 % of the active bars are bars where the close is within 5 % of its 30-day closing low "
                "with a long forecast, so the config does not do what the plan's Fidelity says."
                if n_active > 0 else
                "No active bar could be checked against the plan's situation."
            ),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    xs, ys_raw, days, coins_l = [], [], [], []
    drift = {}
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").to_numpy(dtype=float)
            reg = d["regime"].astype(str).to_numpy()
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for i in range(0, n - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                if reg[i] == "mean_reversion" and np.isfinite(fc[i]) and fc[i] > 0:
                    coin_cases.append((fc[i], r, ts.iloc[i].floor("D")))
        if grid_rets:
            drift[coin] = float(np.mean(grid_rets))
            for f, r, day in coin_cases:
                xs.append(f)
                ys_raw.append(r - drift[coin])
                days.append(day)
                coins_l.append(coin)

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys_raw, dtype=float)
    n_cases = int(len(x))
    n_days = int(len(set(days))) if days else 0
    counts = {"independent cases": n_cases, "distinct days": n_days}

    mean_excess = float(np.mean(y)) if n_cases > 0 else None
    t_slope = None
    slope = None
    if n_cases >= 3:
        xm = x.mean()
        ym = y.mean()
        sxx = float(np.sum((x - xm) ** 2))
        if sxx > 0:
            slope = float(np.sum((x - xm) * (y - ym)) / sxx)
            a = ym - slope * xm
            e = y - a - slope * x
            score = pd.Series((x - xm) * e).groupby(pd.Series(days)).sum().to_numpy()
            G = len(score)
            if G > 1:
                var = (G / (G - 1)) * float(np.sum(score ** 2)) / sxx ** 2
                if var > 0:
                    t_slope = float(slope / np.sqrt(var))

    supp_pass = None if mean_excess is None else bool(mean_excess > 0)
    supporting = {"name": "mean excess 5-bar return over the cases above 0",
                  "value": mean_excess, "passed": supp_pass}
    main = {"name": main_name, "value": t_slope,
            "statistic": None if t_slope is None else {"name": "day-clustered OLS slope t", "value": t_slope},
            "threshold": threshold}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"The plan's minimum of 30 independent cases on 30 distinct days is not reached "
                   f"({n_cases} cases on {n_days} days).")
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in the forecast), which meets neither rule."
    elif t_slope >= 2 and supp_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the mean excess return is above 0 (confirm rule)."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the mean excess return is 0 or less (inconclusive rule)."
    elif t_slope <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less (reject rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
