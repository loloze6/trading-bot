import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    PUSH_COL = "debug_info.components.push.last_history_value"
    TOL = 1e-9

    def _push_from_prices(close):
        close = close.astype(float)
        prior_low = close.shift(1).rolling(3, min_periods=3).min()
        rets = close.pct_change()
        vol = rets.rolling(30, min_periods=30).std()
        return (close - prior_low) / prior_low / vol

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            if PUSH_COL in df.columns:
                push = pd.to_numeric(df[PUSH_COL], errors="coerce")
            else:
                push = pd.Series(np.nan, index=df.index)
            recomputed = _push_from_prices(pd.to_numeric(df["close"], errors="coerce"))
            push = push.where(push.notna(), recomputed)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            situation = (push >= 2.0 - TOL) & (fc > 0)
            n_agree += int((active & situation).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)
    situation_check = {"agreement": agreement, "passed": passed}

    main_name = "mean excess 3-bar return over coin's holding mean, on grid bars with forecast > 0 (t with same-day cases summed)"
    threshold = "confirm: mean > 0 with t >= 2 over >= 30 independent days; reject: t <= -2 over >= 30 days"
    reading = ("The situation is checked as push (recorded last_history_value, recomputed from closes where missing) >= 2 "
               "usual moves with a positive forecast, the regime left to code; the main t uses the per-case mean with a "
               "standard error from deviations summed per day; the slope t is the ordinary OLS t of excess on forecast "
               "over all cases; fewer than 30 days is reported as not observable per the workflow's minimum-count rule.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": situation_check,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active, "independent days": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars where the push off the "
                           "3-day low is at least 2 usual moves, as the Fidelity's situation requires."
                           if n_active > 0 else "No bar has a non-zero forecast, so the test cannot show the situation."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    cases = []  # (day, excess, forecast)
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] > 0:
                    coin_cases.append((ts.iloc[i].normalize(), r, float(fc[i])))
        if len(grid_rets) == 0:
            continue
        mu = float(np.mean(grid_rets))
        for d, r, f in coin_cases:
            cases.append((d, r - mu, f))

    n_cases = len(cases)
    if n_cases > 0:
        cdf = pd.DataFrame(cases, columns=["day", "excess", "forecast"])
        n_days = int(cdf["day"].nunique())
    else:
        cdf = None
        n_days = 0

    mean_ex = None
    t_main = None
    if n_cases > 0:
        mean_ex = float(cdf["excess"].mean())
        if n_days >= 2:
            dev = (cdf["excess"] - mean_ex).groupby(cdf["day"]).sum().values
            var = (dev ** 2).sum() * n_days / (n_days - 1) / (n_cases ** 2)
            se = np.sqrt(var)
            t_main = float(mean_ex / se) if se > 0 else None

    slope = None
    t_slope = None
    if n_cases >= 3 and cdf["forecast"].nunique() > 1:
        lr = stats.linregress(cdf["forecast"].values, cdf["excess"].values)
        slope = float(lr.slope)
        if lr.stderr is not None and lr.stderr > 0:
            t_slope = float(lr.slope / lr.stderr)

    support_passed = None if slope is None or t_slope is None else bool(slope > 0 and t_slope >= 1)

    main = {"name": main_name, "value": mean_ex,
            "statistic": ({"name": "t of the mean, same-day cases summed", "value": t_main} if t_main is not None else None),
            "threshold": threshold}
    supporting = {"name": "OLS slope of excess 3-bar return on forecast (t)",
                  "value": t_slope, "passed": support_passed}
    counts = {"independent days": n_days, "cases": n_cases}

    if n_days < 30:
        status = "not observable"
        decided = f"Only {n_days} independent days of cases, below the plan's minimum of 30."
    elif t_main is None:
        status = "inconclusive"
        decided = "The main t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_ex > 0 and t_main >= 2:
        if support_passed:
            status = "confirmed"
            decided = "The mean excess return is positive with t >= 2 over at least 30 days and the slope on the forecast is positive with t >= 1."
        elif t_slope is not None and t_slope <= -2:
            status = "rejected"
            decided = "The main measure confirms but the slope on the forecast has t <= -2."
        else:
            status = "inconclusive"
            decided = "The main measure confirms but the slope t falls between -2 and 1 (or the slope is not positive)."
    elif t_main <= -2:
        status = "rejected"
        decided = "The mean excess return has t <= -2 over at least 30 days."
    else:
        status = "inconclusive"
        decided = "The main t lies between -2 and 2 over at least 30 days."

    return {
        "status": status,
        "situation_check": situation_check,
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
