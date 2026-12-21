import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    BAND = 2.0
    MIN_CASES = 30
    MIN_DAYS = 20
    TC_COL = "debug_info.components.count_excess.last_history_value"
    TS_COL = "debug_info.components.size_shortfall.last_history_value"

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    n_active_undetermined = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = d["close"].astype(float)
            # rise3 recomputed from closes, inside the window only
            rise3 = close / close.shift(3) - 1.0
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            tc = pd.to_numeric(d[TC_COL], errors="coerce") if TC_COL in d.columns else pd.Series(np.nan, index=d.index)
            ts = pd.to_numeric(d[TS_COL], errors="coerce") if TS_COL in d.columns else pd.Series(np.nan, index=d.index)
            active = fc != 0
            for i in np.where(active.values)[0]:
                r = rise3.iloc[i]
                if pd.isna(r):
                    # 3-day return not computable inside the window: left out of the check
                    n_active_undetermined += 1
                    continue
                n_active += 1
                situ = (r > 0) and pd.notna(tc.iloc[i]) and (tc.iloc[i] > 0) \
                    and pd.notna(ts.iloc[i]) and (ts.iloc[i] < 0)
                if situ and fc.iloc[i] > 0:
                    n_agree += 1

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "mean 10-bar return after each case minus the coin's normal 10-bar drift"
    threshold = "confirm: mean > 0 with t >= 2 and Spearman > 0; reject: mean < 0 with t <= -2"
    reading_check = ("rise3 is recomputed as close[t]/close[t-3]-1 inside each window and active bars "
                     "whose first 3 bars lack it are left out of the agreement")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars of the plan's "
                           "situation (3-day rise > 0, trade count ratio > 0, average trade size < 0); "
                           f"agreement {agreement} over {n_active} active bars."),
            "reading": reading_check + ".",
        }

    # ---------- 2. criterion ----------
    # normal drift per coin: mean 10-bar return on the grid of all windows
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = df.sort_values("timestamp")["close"].astype(float).values
            for p in range(0, len(c) - H, H):
                if c[p] > 0 and np.isfinite(c[p]) and np.isfinite(c[p + H]):
                    rets.append(c[p + H] / c[p] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []  # (day, excess, forecast)
    for coin, wins in bars.items():
        if not np.isfinite(drift.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            c = d["close"].astype(float).values
            f = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            tsp = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            # bets: rise of the long forecast of at least the band from its low since last bet
            bet = np.zeros(n, dtype=bool)
            low = 0.0
            on_long = False
            for i in range(n):
                if f[i] > 0:
                    if not on_long:
                        low = 0.0
                        on_long = True
                    if f[i] - low >= BAND:
                        bet[i] = True
                        low = f[i]
                    else:
                        low = min(low, f[i])
                else:
                    on_long = False
                    low = 0.0
            for start in range(0, n, H):
                idx = np.where(bet[start:min(start + H, n)])[0]
                if len(idx) == 0:
                    continue
                t = start + idx[0]
                if t + H >= n or not (c[t] > 0):
                    continue
                r = c[t + H] / c[t] - 1.0
                if not np.isfinite(r):
                    continue
                cases.append((tsp.iloc[t].date().isoformat(), r - drift[coin], float(f[t])))

    n_cases = len(cases)
    days = sorted(set(x[0] for x in cases))
    n_days = len(days)
    counts = {"cases": n_cases, "distinct days": n_days}

    mean_ex = None
    t_val = None
    rho = None
    if n_cases > 0:
        ex = np.array([x[1] for x in cases])
        mean_ex = float(ex.mean())
        if n_days > 1:
            dev = pd.Series(ex - mean_ex).groupby([x[0] for x in cases]).sum().values
            var = (n_days / (n_days - 1.0)) * np.sum(dev ** 2) / (n_cases ** 2)
            if var > 0:
                t_val = float(mean_ex / np.sqrt(var))
        if n_cases > 2:
            fcs = np.array([x[2] for x in cases])
            r_, _ = stats.spearmanr(fcs, ex)
            rho = float(r_) if np.isfinite(r_) else None

    sup_pass = (rho is not None and rho > 0)
    reading = (reading_check + "; a case is the first bet (long forecast rising >= 2 points from its low since "
               "the last bet) in each 10-bar grid cell of a window, its 10-bar return minus the coin's mean "
               "10-bar grid return over all windows, with t from day-clustered errors (deviations summed per "
               "UTC day) and a missing minimum count read as not observable.")

    result = {
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": mean_ex,
                         "statistic": {"name": "t of the mean, same-day cases as one", "value": t_val}
                         if t_val is not None else None,
                         "threshold": threshold},
        "supporting_check": {"name": "Spearman(forecast, 10-bar excess return) > 0",
                             "value": rho, "passed": sup_pass if n_cases > 2 else None},
        "counts": counts,
        "reading": reading,
    }

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        result["status"] = "not observable"
        result["decided_by"] = (f"The minimum of 30 cases on at least 20 distinct days is not reached "
                                f"({n_cases} cases on {n_days} days).")
        return result

    if t_val is None:
        result["status"] = "inconclusive"
        result["decided_by"] = "The t-statistic could not be computed, so neither confirm nor reject is met."
        return result

    if mean_ex > 0 and t_val >= 2:
        if sup_pass:
            result["status"] = "confirmed"
            result["decided_by"] = "The mean excess return is positive with t >= 2 and the Spearman correlation is above 0."
        else:
            result["status"] = "inconclusive"
            result["decided_by"] = "t >= 2 but the Spearman correlation is at or below 0, which the plan calls inconclusive."
    elif mean_ex < 0 and t_val <= -2:
        result["status"] = "rejected"
        result["decided_by"] = "The mean excess return is negative with t <= -2."
    else:
        result["status"] = "inconclusive"
        result["decided_by"] = "t lies between -2 and 2, which the plan calls inconclusive."
    return result
