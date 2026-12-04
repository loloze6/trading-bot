import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    PERIOD = 30
    BAND = 2.0
    BET_BAND = 2.0
    EPS = 1e-9

    def _num(df, col):
        return pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=float)

    # ---------- 1. Situation check (recomputed from prices: detector components are not recorded) ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            low = _num(df, "low")
            close = _num(df, "close")
            vol = _num(df, "volume")
            fc = _num(df, "forecast")
            n = len(df)
            for t in range(PERIOD, n):
                f = fc[t]
                if not np.isfinite(f) or f == 0:
                    continue
                lw = low[t - PERIOD:t]
                if not np.all(np.isfinite(lw)) or not np.isfinite(close[t]) or not np.isfinite(vol[t]):
                    continue
                n_active += 1
                j = int(np.argmin(lw)) + (t - PERIOD)
                lmin = low[j]
                if not (lmin > 0) or not np.isfinite(vol[j]):
                    continue
                dist = (close[t] / lmin - 1.0) * 100.0
                in_band = (dist >= -BAND - EPS) and (dist <= BAND + EPS)
                lighter = vol[t] < vol[j]
                if in_band and lighter and f > 0:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.90)

    reading_check = ("Situation rebuilt from prices: prior 30-day low = min of `low` over the 30 bars before t "
                     "(earliest bar if tied), close within -2%..+2% of it and today's volume strictly below that day's, "
                     "forecast > 0; the first 30 rows of each window (no prior 30 bars in the record) are left out of the check")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are light-volume retests within 2 % of "
                           "the prior 30-day low with a positive (long) forecast, as the Fidelity requires."),
            "reading": reading_check + ".",
        }

    # ---------- 2. Criterion ----------
    case_ret = []
    case_coin = []
    case_day = []
    case_fc = []
    coin_drift = {}

    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = _num(df, "close")
            fc = _num(df, "forecast")
            days = pd.to_datetime(df["timestamp"], utc=True).dt.floor("D")
            n = len(df)
            # non-overlapping grid returns for drift
            for p in range(0, n - H, H):
                a, b = close[p], close[p + H]
                if np.isfinite(a) and np.isfinite(b) and a > 0:
                    grid_rets.append(b / a - 1.0)
            # bets: rise of the forecast on the long side of >= 2 from its lowest level since last bet
            trough = 0.0
            taken_cells = set()
            for t in range(n):
                f = fc[t]
                if not np.isfinite(f) or f <= 0:
                    trough = 0.0
                    continue
                if f - trough >= BET_BAND - EPS:
                    trough = f
                    cell = t // H
                    if cell in taken_cells:
                        continue
                    taken_cells.add(cell)
                    if t + H < n and np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] > 0:
                        coin_cases.append((close[t + H] / close[t] - 1.0, days.iloc[t], f))
                else:
                    trough = min(trough, f)
        drift = float(np.mean(grid_rets)) if len(grid_rets) > 0 else np.nan
        coin_drift[coin] = drift
        for r, d, f in coin_cases:
            if np.isfinite(drift):
                case_ret.append(r - drift)
                case_coin.append(coin)
                case_day.append(d)
                case_fc.append(f)

    x = np.array(case_ret, dtype=float)
    n_cases = int(len(x))
    n_days = int(len(set(case_day))) if n_cases > 0 else 0

    mean_ex = float(np.mean(x)) if n_cases > 0 else None
    t_stat = None
    if n_cases > 0 and n_days > 1:
        dev = pd.Series(x - mean_ex, index=pd.Index(case_day))
        s_d = dev.groupby(level=0).sum().to_numpy()
        var_m = (n_days / (n_days - 1.0)) * np.sum(s_d ** 2) / (n_cases ** 2)
        if var_m > 0:
            t_stat = float(mean_ex / np.sqrt(var_m))

    sup_val = None
    sup_pass = None
    if n_cases > 0:
        fcs = np.array(case_fc, dtype=float)
        med = float(np.median(fcs))
        above = x[fcs > med]
        below = x[fcs < med]
        if len(above) > 0 and len(below) > 0:
            sup_val = float(np.mean(above) - np.mean(below))
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    main = {
        "name": "mean excess 5-bar return of cases over the coin's mean 5-bar return",
        "value": mean_ex,
        "statistic": {"name": "t of the mean, cases of one day taken together", "value": t_stat} if t_stat is not None else None,
        "threshold": "confirm: mean > 0 with t >= 2 and supporting check positive; reject: mean < 0 with t <= -2",
    }
    supporting = {"name": "mean excess above median forecast minus below median",
                  "value": sup_val, "passed": sup_pass}
    counts = {"case-days": n_days, "cases": n_cases}

    reading = (reading_check + "; a case is the first long bet (forecast rise >= 2 from its lowest positive level since "
               "the last bet, reset to 0 on a flat bar) in each 5-bar grid cell from each window's first row, with its "
               "return from the bet's close to 5 bars later inside the window; the day-clustered t uses a D/(D-1) "
               "correction; cases equal to the median forecast are left out of the split; fewer than 30 case-days gives "
               "'not observable' as the minimum count.")

    if n_days < 30 or mean_ex is None or t_stat is None:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": main,
            "supporting_check": supporting,
            "counts": counts,
            "decided_by": f"The plan's minimum of 30 case-days is not reached ({n_days} case-days).",
            "reading": reading,
        }

    if mean_ex > 0 and t_stat >= 2 and sup_pass:
        status = "confirmed"
        decided = "Mean excess return > 0 with t >= 2 and the supporting check positive (confirm rule)."
    elif mean_ex < 0 and t_stat <= -2:
        status = "rejected"
        decided = "Mean excess return < 0 with t <= -2 (reject rule)."
    elif mean_ex > 0 and t_stat >= 2:
        status = "inconclusive"
        decided = "A confirming main measure whose supporting check is not positive (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
