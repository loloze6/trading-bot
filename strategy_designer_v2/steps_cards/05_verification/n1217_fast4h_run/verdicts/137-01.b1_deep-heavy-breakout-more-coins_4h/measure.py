import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3          # horizon in bars (the plan)
    BAND = 2.0     # min_allocation_change default (forecast points)
    PERIOD = 6     # breakout look-back (prior 6 bars' highest high)
    RAW = "debug_info.components.deep_heavy.last_history_value"

    def to_time(s):
        if np.issubdtype(s.dtype, np.number):
            v = s.astype(float)
            med = np.nanmedian(v.values) if len(v) else 0
            unit = "ms" if med > 1e11 else "s"
            return pd.to_datetime(v, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    # ---------------- 1. situation check ----------------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(d["close"], errors="coerce").values
            high = pd.to_numeric(d["high"], errors="coerce")
            prior_high = high.shift(1).rolling(PERIOD, min_periods=PERIOD).max().values
            raw = (pd.to_numeric(d[RAW], errors="coerce").values
                   if RAW in d.columns else np.full(len(d), np.nan))
            for i in range(len(d)):
                if fc[i] == 0:
                    continue
                if np.isfinite(prior_high[i]) and np.isfinite(close[i]):
                    sit = close[i] > prior_high[i]
                elif np.isfinite(raw[i]):
                    sit = raw[i] > 0
                else:
                    continue  # situation not computable on this bar
                n_active += 1
                if sit and fc[i] > 0:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading_check = ("Situation = close above the highest high of the 6 prior bars of the same window "
                     "(the component's raw value > 0 used only on a window's first 6 bars, bars where neither "
                     "is computable left out), expected side long (forecast > 0)")

    main_name = "mean unusual 3-bar move after long bets (return minus coin's normal 3-bar drift)"
    main_thr = "confirm: mean > 0 with day-clustered t >= 2; reject: mean < 0 with t <= -2"
    sup_name = "top-third minus bottom-third mean unusual move by signal-bar forecast (Welch t)"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are long bars where the close is above "
                           "the prior 6 bars' highest high, so the config does not trade the plan's situation and side."),
            "reading": reading_check + ".",
        }

    # ---------------- 2. criterion ----------------
    case_ret, case_fc, case_day, case_coin = [], [], [], []
    drift = {}
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(d["close"], errors="coerce").values
            ts = to_time(d["timestamp"])
            n = len(d)
            # normal drift grid
            for i in range(0, n - H, H):
                if np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0:
                    grid_rets.append(close[i + H] / close[i] - 1.0)
            # bets (long side)
            ref = 0.0
            bet = np.zeros(n, dtype=bool)
            for i in range(n):
                f = fc[i]
                if f <= 0:
                    ref = 0.0
                    continue
                if f - ref >= BAND:
                    bet[i] = True
                    ref = f
                else:
                    ref = min(ref, f)
            # once per grid cell: first bet in the cell
            for start in range(0, n, H):
                idx = np.where(bet[start:start + H])[0]
                if len(idx) == 0:
                    continue
                t = start + idx[0]
                if t + H >= n:
                    continue
                if not (np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] > 0):
                    continue
                coin_cases.append((close[t + H] / close[t] - 1.0, fc[t], ts.iloc[t].date()))
        drift[coin] = float(np.mean(grid_rets)) if grid_rets else np.nan
        for r, f, day in coin_cases:
            if np.isfinite(drift[coin]):
                case_ret.append(r - drift[coin])
                case_fc.append(f)
                case_day.append(day)
                case_coin.append(coin)

    x = np.asarray(case_ret, dtype=float)
    fcs = np.asarray(case_fc, dtype=float)
    n_cases = int(len(x))
    days = pd.Series(case_day)
    n_days = int(days.nunique()) if n_cases else 0

    mean_u = float(np.mean(x)) if n_cases else None
    t_main = None
    if n_cases >= 2 and n_days >= 2:
        dev = pd.Series(x - mean_u).groupby(days.values).sum().values
        D = len(dev)
        se = np.sqrt(D / (D - 1) * np.sum(dev ** 2)) / n_cases
        t_main = float(mean_u / se) if se > 0 else None

    diff, t_sup = None, None
    if n_cases >= 6:
        order = np.argsort(fcs, kind="mergesort")
        k = n_cases // 3
        bot = x[order[:k]]
        top = x[order[n_cases - k:]]
        diff = float(np.mean(top) - np.mean(bot))
        if k >= 2:
            tt = stats.ttest_ind(top, bot, equal_var=False)
            t_sup = float(tt.statistic) if np.isfinite(tt.statistic) else None

    counts = {"cases": n_cases, "distinct days": n_days}
    reading = (reading_check + "; a case is the first bet (forecast rise of >= 2 points above its lowest level since "
               "the last bet, from 0 after a flat) in each 3-bar grid cell of a window, the drift is the mean "
               "non-overlapping 3-bar return of the coin over all its windows, the day-clustered t uses the "
               "per-day sums of deviations with a D/(D-1) correction, thirds are floor(n/3) cases by sorted "
               "forecast, and fewer than 100 cases or 100 days gives 'not observable'.")

    sup_passed = None
    if diff is not None and t_sup is not None:
        sup_passed = bool(diff > 0 and t_sup >= 1)

    if n_cases < 100 or n_days < 100:
        status = "not observable"
        decided = (f"The plan's minimum of 100 cases on 100 distinct days is not reached "
                   f"({n_cases} cases on {n_days} days).")
    else:
        rej_main = mean_u is not None and t_main is not None and mean_u < 0 and t_main <= -2
        rej_sup = t_sup is not None and t_sup <= -2
        conf_main = mean_u is not None and t_main is not None and mean_u > 0 and t_main >= 2
        if rej_main or rej_sup:
            status = "rejected"
            decided = ("Reject: the mean unusual move is below 0 with t <= -2." if rej_main else
                       "Reject: the top-third minus bottom-third difference has t <= -2.")
        elif conf_main and sup_passed:
            status = "confirmed"
            decided = ("Confirm: the mean unusual move is above 0 with t >= 2 and the top-third minus "
                       "bottom-third difference is above 0 with t >= 1.")
        else:
            status = "inconclusive"
            if conf_main:
                decided = ("Inconclusive: the main measure passes but the top-third minus bottom-third check "
                           "fails without reaching t <= -2.")
            else:
                decided = "Inconclusive: the mean unusual move's t lies between -2 and 2 and no reject rule is met."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_u,
            "statistic": None if t_main is None else {"name": "t of the mean, cases grouped by day", "value": t_main},
            "threshold": main_thr,
        },
        "supporting_check": {"name": sup_name, "value": diff, "passed": sup_passed},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
