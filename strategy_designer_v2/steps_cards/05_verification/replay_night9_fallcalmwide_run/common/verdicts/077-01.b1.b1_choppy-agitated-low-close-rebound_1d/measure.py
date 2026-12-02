import numpy as np
import pandas as pd


def measure(bars):
    H = 1
    MIN_CASES = 100
    MIN_DAYS = 60

    # ---------- 1. Situation check (from prices; the detector's components are not recorded) ----------
    n_active = 0
    n_agree = 0
    n_active_uncomputable = 0

    case_rows = []  # (coin, day, excess, forecast)

    for coin, windows in bars.items():
        coin_rets = []
        per_window = []
        for w, df in windows.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy()
            d["timestamp"] = pd.to_datetime(d["timestamp"], utc=True)
            d = d.sort_values("timestamp").reset_index(drop=True)
            high = pd.to_numeric(d["high"], errors="coerce")
            low = pd.to_numeric(d["low"], errors="coerce")
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)

            rng = high - low
            # MeanBarRangeRatioComponent(long 20, short 1): mean range of the last 20 bars (current included) / today's range
            mean20 = rng.rolling(20, min_periods=20).mean()
            width = mean20 / rng.where(rng > 0)
            # CloseLocationInRangeComponent("high"): (high - close) / (high - low)
            loc = (high - close) / rng.where(rng > 0)

            computable = width.notna() & loc.notna()
            situation = (width <= 1.0 + 1e-9) & (loc > 0.5)

            active = fc != 0
            n_active += int(active.sum())
            unc = active & ~computable
            n_active_uncomputable += int(unc.sum())
            agree = active & computable & situation & (fc > 0)
            n_agree += int(agree.sum())

            # next-bar return inside the window (h = 1: every bar is on the grid)
            ret = close.shift(-H) / close - 1.0
            coin_rets.append(ret.dropna().values)
            per_window.append((d, ret, fc))

        if not per_window:
            continue
        allr = np.concatenate(coin_rets) if coin_rets else np.array([])
        coin_mean = float(np.mean(allr)) if len(allr) else np.nan

        for d, ret, fc in per_window:
            mask = (fc > 0) & ret.notna()
            if not mask.any() or not np.isfinite(coin_mean):
                continue
            days = d.loc[mask, "timestamp"].dt.floor("D")
            for day, r, f in zip(days.values, ret[mask].values, fc[mask].values):
                case_rows.append((coin, pd.Timestamp(day), float(r) - coin_mean, float(f)))

    denom = n_active - n_active_uncomputable
    if n_active == 0 or denom <= 0:
        agreement = None
        passed = True
    else:
        agreement = n_agree / denom
        passed = agreement >= 0.90

    reading = ("Situation recomputed from prices with range = high - low, the 20-day mean range including the current bar, "
               "close location = (high - close)/(high - low), active bars whose 20-bar mean cannot be computed inside the window "
               "left out of the agreement; cases are all bars with forecast > 0 and a next close in the same window (no extra regime "
               "filter), the coin's mean is over all its windows' 1-bar returns, the t sums deviations per UTC day "
               "(cluster standard error with G/(G-1)), and the median split drops cases equal to the median.")

    main_name = "mean excess next-day return (coin's next-day return minus its mean daily return) on bars with forecast > 0"
    threshold = "confirm: mean > 0 with t >= 2 and supporting difference > 0; reject: mean < 0 with t <= -2"
    sup_name = "Welch difference of excess return, forecast above median minus below median"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the active bars are long bars on wide days (range >= 20-day mean range) "
                           "closing in the lower half of the range, as the Fidelity's situation requires."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    cases = pd.DataFrame(case_rows, columns=["coin", "day", "excess", "forecast"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    mean_ex = None
    t_val = None
    if n_cases > 0:
        x = cases["excess"].values
        mean_ex = float(np.mean(x))
        if n_days >= 2:
            dev = cases.assign(dev=x - mean_ex).groupby("day")["dev"].sum().values
            G = len(dev)
            var = (G / (G - 1)) * np.sum(dev ** 2) / (n_cases ** 2)
            se = np.sqrt(var)
            t_val = float(mean_ex / se) if se > 0 else None

    # supporting check
    diff = None
    welch_t = None
    sup_passed = None
    if n_cases > 0:
        med = float(np.median(cases["forecast"].values))
        up = cases.loc[cases["forecast"] > med, "excess"].values
        lo = cases.loc[cases["forecast"] < med, "excess"].values
        if len(up) >= 1 and len(lo) >= 1:
            diff = float(np.mean(up) - np.mean(lo))
            if len(up) >= 2 and len(lo) >= 2:
                vu = np.var(up, ddof=1) / len(up)
                vl = np.var(lo, ddof=1) / len(lo)
                if vu + vl > 0:
                    welch_t = float(diff / np.sqrt(vu + vl))
            sup_passed = bool(diff > 0)
        counts["cases above median"] = int(len(up))
        counts["cases below median"] = int(len(lo))

    main = {
        "name": main_name,
        "value": mean_ex,
        "statistic": {"name": "t of the mean, cases of one day combined", "value": t_val} if t_val is not None else None,
        "threshold": threshold,
    }
    sup = {"name": sup_name + (f" (Welch t {welch_t:.3f})" if welch_t is not None else ""),
           "value": diff, "passed": sup_passed}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"The plan's minimum of 100 cases on 60 distinct days is not reached "
                   f"({n_cases} cases on {n_days} days).")
    elif mean_ex is None or t_val is None:
        status = "inconclusive"
        decided = "The t of the mean excess return cannot be computed, so neither the confirm nor the reject rule is met."
    elif mean_ex > 0 and t_val >= 2:
        if sup_passed is True:
            status = "confirmed"
            decided = "Mean excess next-day return > 0 with t >= 2 and the upper-minus-lower difference > 0 (confirm rule)."
        else:
            status = "inconclusive"
            decided = "t >= 2 but the supporting difference is at or below 0 (or not computable): inconclusive rule."
    elif mean_ex < 0 and t_val <= -2:
        status = "rejected"
        decided = "Mean excess next-day return < 0 with t <= -2 (reject rule)."
    else:
        status = "inconclusive"
        decided = "The t of the mean excess return lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
