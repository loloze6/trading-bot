import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    MIN_CASES = 30

    # ---------- 1. Situation check: 3-day return < 0, side short ----------
    n_active = 0
    n_agree = 0
    n_active_uncomputable = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").astype(float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").astype(float)
            fall3 = close / close.shift(3) - 1.0  # inside the window only
            active = fc.notna() & (fc != 0)
            computable = fall3.notna()
            n_active_uncomputable += int((active & ~computable).sum())
            act = active & computable
            n_active += int(act.sum())
            n_agree += int((act & (fall3 < 0) & (fc < 0)).sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {
                "name": "mean short-direction 10-day excess return",
                "value": None,
                "statistic": None,
                "threshold": "t >= 2 to confirm, t <= -2 to reject, over at least 30 cases",
            },
            "supporting_check": None,
            "counts": {"cases": None},
            "decided_by": (
                f"Only {agreement:.1%} of the bars with a non-zero forecast are bars where the coin's "
                "3-day return is below 0 with a short forecast, under the 90% required: the config does "
                "not trade the plan's situation on its side."
            ),
            "reading": "Bars whose 3-day return cannot be computed inside their window (first 3 rows) are left out of the check.",
        }

    # ---------- 2. Criterion ----------
    case_rows = []  # (coin, day, fwd_ret, forecast)
    coin_grid_rets = {}
    for coin, wins in bars.items():
        rets_all = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").astype(float).values
            fc = pd.to_numeric(d["forecast"], errors="coerce").astype(float).values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                rets_all.append(r)
                if np.isfinite(fc[i]) and fc[i] < 0:
                    case_rows.append((coin, ts.iloc[i].floor("D"), r, fc[i]))
        coin_grid_rets[coin] = rets_all

    coin_mean = {c: (float(np.mean(v)) if len(v) else np.nan) for c, v in coin_grid_rets.items()}

    vals, days, absf = [], [], []
    for coin, day, r, f in case_rows:
        m = coin_mean.get(coin, np.nan)
        if not np.isfinite(m):
            continue
        vals.append(-(r - m))
        days.append(day)
        absf.append(abs(f))
    vals = np.array(vals, dtype=float)
    absf = np.array(absf, dtype=float)
    n_cases = int(len(vals))
    n_days = int(len(set(days))) if n_cases else 0

    mean_val = float(np.mean(vals)) if n_cases else None
    t_val = None
    if n_cases >= 2 and n_days >= 2:
        dev = pd.Series(vals - mean_val, index=pd.Index(days))
        day_sums = dev.groupby(level=0).sum().values
        var_mean = (day_sums ** 2).sum() / (n_cases ** 2) * (n_days / (n_days - 1))
        if var_mean > 0:
            t_val = float(mean_val / np.sqrt(var_mean))

    # Supporting check
    sup_val = None
    sup_pass = None
    if n_cases > 0:
        med = float(np.median(absf))
        upper = vals[absf > med]
        lower = vals[absf <= med]
        if len(upper) > 0 and len(lower) > 0:
            sup_val = float(np.mean(upper) - np.mean(lower))
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    threshold = "confirm: t >= 2 over at least 30 cases with the check above 0; reject: t <= -2 over at least 30 cases"

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_cases} cases, under the plan's minimum of 30 cases."
    elif t_val is None:
        status = "inconclusive"
        decided = "The t could not be computed (no spread across days), so neither the confirm nor the reject rule is met."
    elif t_val >= 2 and sup_pass:
        status = "confirmed"
        decided = "The mean short-direction excess return has t >= 2 over at least 30 cases and the upper-minus-lower |forecast| check is above 0."
    elif t_val <= -2:
        status = "rejected"
        decided = "The mean short-direction excess return has t <= -2 over at least 30 cases: the coin rebounds against the short beyond its drift."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "A t >= 2 with the supporting check at or below 0 is inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {
            "agreement": (float(agreement) if agreement is not None else None),
            "passed": bool(passed),
        },
        "main_measure": {
            "name": "mean short-direction 10-day excess return",
            "value": mean_val,
            "statistic": ({"name": "t of the mean, cases of one day summed", "value": t_val}
                          if t_val is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "upper minus lower half of |forecast|, mean short-direction excess return",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": {"cases": n_cases, "days": n_days},
        "decided_by": decided,
        "reading": (
            "The 3-day return is close[t]/close[t-3]-1 inside the window, so the first 3 rows of each window are left out "
            "of the situation check; the coin's mean 10-day return is the mean over all its windows' non-overlapping grid "
            "returns; the t sums deviations per UTC day with a D/(D-1) correction; the upper half is |forecast| above the "
            "median and the lower half at or below it; fewer than 30 cases is reported as not observable."
        ),
    }
