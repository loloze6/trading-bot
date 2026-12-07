import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    BAND = 2.0
    MIN_CASES = 30
    MIN_DAYS = 30

    # ---------- 1. situation check: red day (close < open), long side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            o = pd.to_numeric(df["open"], errors="coerce").values
            c = pd.to_numeric(df["close"], errors="coerce").values
            active = f != 0
            with np.errstate(invalid="ignore", divide="ignore"):
                drop = (o - c) / o  # BarBodySizeComponent, relative to open, form "drop"
            red = np.nan_to_num(drop, nan=0.0) > 0
            n_active += int(active.sum())
            n_agree += int((active & red & (f > 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "mean 3-bar excess return of the cases over the coin's mean 3-bar return"
    threshold = ("confirm: mean > 0 with t >= 2 and forecast-weighted mean above the unweighted mean; "
                 "reject: mean < 0 with t <= -2; at least 30 cases on at least 30 distinct days")
    reading = ("A case is a holding-period bet (forecast rise of at least 2 points from its lowest positive level "
               "since the last bet, from 0 after a flat), the first such bet in each 3-bar grid cell (positions 0, 3, 6, "
               "... of each window) whose 3-bar forward return lies inside the window; the drift is the coin's mean "
               "3-bar return on the same grid over all its windows pooled; the measure is the plain mean over cases and "
               "its t uses a standard error from the cases' deviations summed per UTC day; the weight is the signal "
               "bar's forecast; the plan's 'fewer than 30 cases or days' is treated as the minimum count (not observable).")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars on red days, long": int(n_agree)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are red days (close below open) "
                           "with a positive (long) forecast, so the config does not do what the plan's Fidelity says."
                           if n_active > 0 else "No bar has a non-zero forecast, so the plan's situation is never traded."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    case_x = []   # raw 3-bar returns
    case_f = []   # forecast at signal bar
    case_coin = []
    case_day = []
    drift = {}

    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").values
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            # drift grid
            for p in range(0, n - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    grid_rets.append(c[p + H] / c[p] - 1.0)
            # bets (long side)
            ref = 0.0
            bets = np.zeros(n, dtype=bool)
            for t in range(n):
                ft = f[t]
                if ft <= 0:
                    ref = 0.0
                    continue
                if ft - ref >= BAND:
                    bets[t] = True
                    ref = ft
                else:
                    ref = min(ref, ft)
            # once per grid cell
            seen = set()
            for t in range(n):
                if not bets[t]:
                    continue
                cell = t // H
                if cell in seen:
                    continue
                seen.add(cell)
                if t + H >= n:
                    continue
                if not (np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0):
                    continue
                if pd.isna(ts.iloc[t]):
                    continue
                coin_cases.append((c[t + H] / c[t] - 1.0, f[t], ts.iloc[t].floor("D")))
        drift[coin] = float(np.mean(grid_rets)) if len(grid_rets) > 0 else np.nan
        for r, fv, d in coin_cases:
            if np.isfinite(drift[coin]):
                case_x.append(r - drift[coin])
                case_f.append(fv)
                case_coin.append(coin)
                case_day.append(d)

    x = np.array(case_x, dtype=float)
    wts = np.array(case_f, dtype=float)
    n_cases = int(len(x))
    n_days = int(len(set(case_day)))
    counts = {"cases": n_cases, "distinct days": n_days}

    mean = float(np.mean(x)) if n_cases > 0 else None
    t_stat = None
    if n_cases > 0 and n_days >= 2:
        dev = x - mean
        day_sums = pd.Series(dev).groupby(pd.Series(case_day)).sum().values
        var = (n_days / (n_days - 1.0)) * float(np.sum(day_sums ** 2)) / (n_cases ** 2)
        se = np.sqrt(var)
        t_stat = float(mean / se) if se > 0 else None

    wmean = float(np.sum(x * wts) / np.sum(wts)) if n_cases > 0 and np.sum(wts) > 0 else None
    sup_val = (wmean - mean) if (wmean is not None and mean is not None) else None
    sup_pass = bool(sup_val > 0) if sup_val is not None else None

    main = {"name": main_name, "value": mean,
            "statistic": {"name": "t of the mean, cases of one day summed", "value": t_stat} if t_stat is not None else None,
            "threshold": threshold}
    supporting = {"name": "forecast-weighted mean minus unweighted mean of excess returns",
                  "value": sup_val, "passed": sup_pass}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"The plan's minimum is not reached: {n_cases} cases on {n_days} distinct days, "
                   f"against at least 30 cases on at least 30 distinct days.")
    elif t_stat is None:
        status = "inconclusive"
        decided = "The t of the mean could not be computed (zero standard error), so neither rule is met."
    elif mean > 0 and t_stat >= 2 and sup_pass:
        status = "confirmed"
        decided = "The mean 3-bar excess return is positive with t >= 2 and the forecast-weighted mean is above the unweighted mean."
    elif mean < 0 and t_stat <= -2:
        status = "rejected"
        decided = "The mean 3-bar excess return is negative with t <= -2."
    elif mean > 0 and t_stat >= 2:
        status = "inconclusive"
        decided = "The t is 2 or more but the forecast-weighted mean is not above the unweighted mean, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and +2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
