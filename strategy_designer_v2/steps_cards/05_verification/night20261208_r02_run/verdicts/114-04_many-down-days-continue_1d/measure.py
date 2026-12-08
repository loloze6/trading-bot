import numpy as np
import pandas as pd


def measure(bars):
    H = 14
    LB = 28
    LS_COL = "debug_info.components.loss_spread.last_history_value"

    # ---------- 1. Situation check: 28-day return < 0, side short ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            ls = (pd.to_numeric(d[LS_COL], errors="coerce").values
                  if LS_COL in d.columns else np.full(len(d), np.nan))
            for i in range(len(d)):
                if fc[i] == 0:
                    continue
                n_active += 1
                in_sit = False
                if i >= LB and np.isfinite(close[i]) and np.isfinite(close[i - LB]) and close[i - LB] > 0:
                    in_sit = (close[i] / close[i - LB] - 1.0) < 0
                elif np.isfinite(ls[i]):
                    # fallback on the first 28 bars of a window: the recorded loss-spread
                    # component is negative exactly over a net 28-day fall
                    in_sit = ls[i] < 0
                if in_sit and fc[i] < 0:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading_sit = ("Situation is a negative 28-bar close-to-close return inside the window (short side), falling back "
                   "on the recorded loss_spread raw value being negative for the first 28 bars of a window")

    if n_active > 0 and not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": "mean excess short 14-bar return on grid cases",
                             "value": None, "statistic": None,
                             "threshold": "above 0 with t >= 2 (confirm); below 0 with t <= -2 (reject)"},
            "supporting_check": None,
            "counts": {"distinct days with a case": None},
            "decided_by": (f"Only {agreement:.3f} of the {n_active} bars with a non-zero forecast are short bars "
                           "with a negative 28-day return, under the 90 % the plan's situation requires."),
            "reading": reading_sit + ".",
        }

    # ---------- 2. Criterion ----------
    # coin mean 14-bar return over all its windows (grid 0, 14, 28, ...)
    coin_mean = {}
    cases = []  # (coin, day, fwd_ret, forecast)
    for coin, wins in bars.items():
        all_r = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            for i in range(0, len(d) - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                all_r.append(r)
                if np.isfinite(fc[i]) and fc[i] < 0 and not pd.isna(ts.iloc[i]):
                    coin_cases.append((ts.iloc[i].normalize(), r, float(fc[i])))
        if len(all_r) == 0:
            continue
        m = float(np.mean(all_r))
        coin_mean[coin] = m
        for day, r, f in coin_cases:
            cases.append((coin, day, -(r - m), abs(f)))

    n_cases = len(cases)
    days = sorted(set(c[1] for c in cases))
    n_days = len(days)

    mean_x = None
    t_stat = None
    slope = None
    if n_cases > 0:
        x = np.array([c[2] for c in cases], dtype=float)
        a = np.array([c[3] for c in cases], dtype=float)
        dkeys = [c[1] for c in cases]
        mean_x = float(np.mean(x))
        dev = pd.Series(x - mean_x).groupby(pd.Series(dkeys)).sum().values
        D = len(dev)
        if D > 1:
            var_mean = (D / (D - 1.0)) * np.sum(dev ** 2) / (n_cases ** 2)
            if var_mean > 0:
                t_stat = float(mean_x / np.sqrt(var_mean))
        # WLS slope: each case weighted 1 / (number of cases that day), so each day counts once
        cnt = pd.Series(dkeys).map(pd.Series(dkeys).value_counts()).values.astype(float)
        wts = 1.0 / cnt
        if n_cases > 1:
            am = np.sum(wts * a) / np.sum(wts)
            xm = np.sum(wts * x) / np.sum(wts)
            sxx = np.sum(wts * (a - am) ** 2)
            if sxx > 0:
                slope = float(np.sum(wts * (a - am) * (x - xm)) / sxx)

    slope_pass = None if slope is None else bool(slope > 0)

    if n_days < 30:
        status = "not observable"
        decided = (f"Only {n_days} distinct days carry a case, under the plan's minimum of 30 distinct days "
                   "(which the plan calls inconclusive; reported as not observable per the workflow).")
    elif t_stat is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_x > 0 and t_stat >= 2 and slope_pass:
        status = "confirmed"
        decided = "The mean excess short return is above 0 with t >= 2 and the WLS slope on |forecast| is above 0."
    elif mean_x < 0 and t_stat <= -2:
        status = "rejected"
        decided = "The mean excess short return is below 0 with t <= -2: the coin rose more than its drift after the fall."
    elif mean_x > 0 and t_stat >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the slope of the excess short return on |forecast| is not above 0."
    else:
        status = "inconclusive"
        decided = "t lies between -2 and 2, so neither the confirm nor the reject rule is met."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement),
                            "passed": bool(passed or n_active == 0)},
        "main_measure": {"name": "mean excess short 14-bar return on grid cases (forecast < 0)",
                         "value": mean_x,
                         "statistic": None if t_stat is None else {"name": "t of the mean, cases of one day summed",
                                                                   "value": t_stat},
                         "threshold": "above 0 with t >= 2 (confirm); below 0 with t <= -2 (reject)"},
        "supporting_check": {"name": "WLS slope of excess short return on |forecast|",
                             "value": slope, "passed": slope_pass},
        "counts": {"distinct days with a case": int(n_days), "cases": int(n_cases)},
        "decided_by": decided,
        "reading": (reading_sit + "; the WLS weights each case by 1 / (number of cases on its day) so each day counts "
                    "once, the day-clustered t uses the D/(D-1) correction, and the plan's minimum of 30 distinct days "
                    "is applied as a minimum count (not observable)."),
    }
