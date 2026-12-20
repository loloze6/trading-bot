import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.crowd_burst_reversal.last_history_value"
    H = 2
    BAND = 2.0
    MIN_CASES = 100
    MIN_DAYS = 60

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            raw = pd.to_numeric(d[RAW], errors="coerce") if RAW in d.columns else pd.Series(np.nan, index=d.index)
            day_ret = close / close.shift(1) - 1.0  # inside the window only
            active = fc != 0
            # bars whose day's move cannot be read inside the window are left out
            usable = active & day_ret.notna()
            in_sit = raw.notna() & (raw != 0)
            expected_side = -np.sign(day_ret)  # against the day's move
            agree = usable & in_sit & (np.sign(fc) == expected_side) & (expected_side != 0)
            n_active += int(usable.sum())
            n_agree += int(agree.sum())

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": "mean directed 2-bar excess return of cases", "value": None,
                             "statistic": None,
                             "threshold": "confirm: mean > 0 with t >= 2 (and corr > 0); reject: mean < 0 with t <= -2"},
            "supporting_check": {"name": "corr(|forecast|, directed excess return) > 0", "value": None, "passed": None},
            "counts": {"cases": 0, "distinct days": 0},
            "decided_by": "No bar has a non-zero forecast, so the minimum of 100 cases over 60 distinct days is not reached.",
            "reading": "none",
        }

    agreement = n_agree / n_active
    passed = agreement >= 0.90
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": "mean directed 2-bar excess return of cases", "value": None,
                             "statistic": None,
                             "threshold": "confirm: mean > 0 with t >= 2 (and corr > 0); reject: mean < 0 with t <= -2"},
            "supporting_check": None,
            "counts": {},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are bars where the raw component is non-zero "
                           "(count above its norm and trade size below it) with the forecast against the day's move."),
            "reading": ("Situation = raw component non-zero; expected side = minus the sign of the close-to-close day's return "
                        "inside the window; a window's first bar (no prior close) is left out of the check."),
        }

    # ---------- 2. Coin's mean 2-bar return over all windows (non-overlapping grid) ----------
    coin_mu = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] != 0:
                    rets.append(c[p + H] / c[p] - 1.0)
        coin_mu[coin] = float(np.mean(rets)) if len(rets) else np.nan

    # ---------- 3. Cases ----------
    case_x = []
    case_abs = []
    case_day = []
    for coin, wins in bars.items():
        mu = coin_mu.get(coin, np.nan)
        if not np.isfinite(mu):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            c = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            n = len(d)
            # bets: a rise of |forecast| on its side of >= BAND from its lowest level on that side since last bet
            side = 0
            trough = 0.0
            is_bet = np.zeros(n, dtype=bool)
            for i in range(n):
                f = fc[i]
                s = int(np.sign(f))
                if s == 0:
                    side = 0
                    trough = 0.0
                    continue
                if s != side:
                    side = s
                    trough = 0.0
                a = abs(f)
                if a - trough >= BAND:
                    is_bet[i] = True
                    trough = a
                else:
                    trough = min(trough, a)
            # once per cell of the 2-bar grid
            for start in range(0, n, H):
                idx = [i for i in range(start, min(start + H, n)) if is_bet[i]]
                if not idx:
                    continue
                i = idx[0]
                if i + H >= n:
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] != 0):
                    continue
                if pd.isna(ts.iloc[i]):
                    continue
                r = c[i + H] / c[i] - 1.0
                x = np.sign(fc[i]) * (r - mu)
                case_x.append(float(x))
                case_abs.append(float(abs(fc[i])))
                case_day.append(ts.iloc[i].normalize())

    n_cases = len(case_x)
    n_days = len(set(case_day))
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    mean_x = None
    t_val = None
    corr = None
    if n_cases > 0:
        x = np.asarray(case_x)
        mean_x = float(x.mean())
        cdf = pd.DataFrame({"x": x, "day": case_day})
        g = cdf.groupby("day")["x"].agg(["sum", "count"])
        D = len(g)
        if D > 1:
            resid = g["sum"].to_numpy() - g["count"].to_numpy() * mean_x
            var = (D / (D - 1)) * np.sum(resid ** 2) / (n_cases ** 2)
            se = np.sqrt(var)
            if se > 0:
                t_val = float(mean_x / se)
        if n_cases > 2:
            a = np.asarray(case_abs)
            if np.std(a) > 0 and np.std(x) > 0:
                corr = float(np.corrcoef(a, x)[0, 1])

    corr_pass = None if corr is None else bool(corr > 0)

    main = {
        "name": "mean directed 2-bar excess return of cases",
        "value": mean_x,
        "statistic": None if t_val is None else {"name": "t of the mean, cases of one day summed", "value": t_val},
        "threshold": "confirm: mean > 0 with t >= 2 and corr > 0; reject: mean < 0 with t <= -2; else inconclusive",
    }
    supp = {"name": "corr(|forecast|, directed excess return) > 0", "value": corr, "passed": corr_pass}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"The minimum of {MIN_CASES} cases over {MIN_DAYS} distinct days is not reached "
                   f"({n_cases} cases, {n_days} days).")
    elif t_val is None:
        status = "inconclusive"
        decided = "The t of the mean cannot be computed, so neither the confirm nor the reject rule is met."
    elif mean_x > 0 and t_val >= 2 and corr_pass:
        status = "confirmed"
        decided = "The mean directed excess return is above 0 with t >= 2 and the correlation is above 0."
    elif mean_x > 0 and t_val >= 2:
        status = "inconclusive"
        decided = "t >= 2 together with a correlation <= 0 (or not computable) is inconclusive."
    elif mean_x < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean directed excess return is below 0 with t <= -2: the moves continue."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    reading = ("Situation = raw component non-zero with the forecast against the close-to-close day's move (windows' first "
               "bars left out); cases = the first bet in each 2-bar grid cell from each window's first row, the coin's mean "
               "2-bar return from that grid pooled over its windows; t uses a standard error from per-day sums of "
               "deviations; the plan's 'inconclusive with too few cases' is reported as 'not observable'.")

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
