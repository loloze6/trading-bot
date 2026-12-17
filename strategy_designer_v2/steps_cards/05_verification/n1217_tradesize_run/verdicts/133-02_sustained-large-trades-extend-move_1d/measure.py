import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.large_trade_run.last_history_value"

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            close = pd.to_numeric(d["close"], errors="coerce")
            raw = pd.to_numeric(d[RAW], errors="coerce") if RAW in d.columns else pd.Series(np.nan, index=d.index)
            ret3 = close / close.shift(3) - 1.0  # within the window only
            active = fc.notna() & (fc != 0) & ret3.notna()
            if not active.any():
                continue
            situation = raw.notna() & (raw != 0)
            side_ok = np.sign(fc) == np.sign(ret3)
            n_active += int(active.sum())
            n_agree += int((active & situation & side_ok).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "mean signed 5-day return minus the coin's normal drift (non-overlapping grid, before costs)"
    threshold = "confirm: mean > 0 with day-clustered t >= 2 and slope > 0; reject: mean < 0 with t <= -2"
    reading = ("The situation is a non-zero recorded raw component value and the expected side is the sign of the "
               "close-to-close 3-bar return inside the window (active bars in a window's first 3 bars are left out of "
               "the check); the drift is the coin's mean 5-bar return on the same per-window grid over all its windows; "
               "the t sums each day's deviations into one piece of evidence; the slope is an OLS slope of the signed "
               "excess on |forecast| over the cases; the plan's minimum of 100 cases on 50 days gives 'not observable' "
               "when not met.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are bars with a run of at least 3 "
                           "above-norm trade-size days on the side of the 3-day move (agreement "
                           f"{agreement if agreement is None else round(agreement, 4)})."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    # Drift per coin: mean 5-bar return over all windows on the non-overlapping grid
    drift = {}
    grid_data = {}
    for coin, wins in bars.items():
        rets_all = []
        rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                rets_all.append(r)
                f = fc[i]
                if np.isfinite(f) and f != 0:
                    rows.append((ts.iloc[i].floor("D"), f, r))
        drift[coin] = float(np.mean(rets_all)) if rets_all else np.nan
        grid_data[coin] = rows

    cases = []
    for coin, rows in grid_data.items():
        dr = drift[coin]
        if not np.isfinite(dr):
            continue
        for day, f, r in rows:
            cases.append((day, float(np.sign(f)) * (r - dr), abs(f)))

    n_cases = len(cases)
    days = [c[0] for c in cases]
    n_days = len(set(days))
    counts = {"cases": n_cases, "distinct days": n_days}

    mean_val = None
    t_val = None
    slope = None
    if n_cases > 0:
        x = np.array([c[1] for c in cases])
        a = np.array([c[2] for c in cases])
        mean_val = float(np.mean(x))
        dev = pd.Series(x - mean_val, index=pd.Index(days)).groupby(level=0).sum().values
        D = len(dev)
        if D > 1:
            var = (D / (D - 1)) * np.sum(dev ** 2) / (n_cases ** 2)
            se = np.sqrt(var)
            t_val = float(mean_val / se) if se > 0 else None
        if n_cases > 1 and np.var(a) > 0:
            slope = float(np.cov(a, x, ddof=1)[0, 1] / np.var(a, ddof=1))

    slope_pass = None if slope is None else bool(slope > 0)
    main = {
        "name": main_name,
        "value": mean_val,
        "statistic": None if t_val is None else {"name": "t of the mean, cases of one day summed", "value": t_val},
        "threshold": threshold,
    }
    support = {"name": "OLS slope of signed excess return on |forecast|", "value": slope, "passed": slope_pass}

    if n_cases < 100 or n_days < 50:
        status = "not observable"
        decided = (f"The plan's minimum of 100 cases on 50 distinct days is not reached "
                   f"({n_cases} cases on {n_days} days).")
    elif t_val is None:
        status = "inconclusive"
        decided = "The t of the mean could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_val > 0 and t_val >= 2 and slope_pass:
        status = "confirmed"
        decided = "The mean signed excess return is above 0 with t >= 2 and the supporting slope is positive."
    elif mean_val < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean signed excess return is below 0 with t <= -2."
    elif mean_val > 0 and t_val >= 2:
        status = "inconclusive"
        decided = "The main t is >= 2 but the slope on |forecast| is not positive, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The main t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
