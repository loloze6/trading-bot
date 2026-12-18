import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RISE = "debug_info.components.rise.last_history_value"
    LONE = "debug_info.components.lone.last_history_value"

    def _recompute_rise(df):
        c = pd.to_numeric(df["close"], errors="coerce")
        return c / c.shift(3) - 1.0

    def _recompute_breadth(df):
        cols = ["close"] + [k for k in df.columns if k.startswith("other_close_")]
        closes = df[cols].apply(pd.to_numeric, errors="coerce")
        ch = closes.diff()
        rose = (ch > 0).sum(axis=1)
        fell = (ch < 0).sum(axis=1)
        counted = ch.notna().sum(axis=1)
        daily = (rose - fell) / counted.replace(0, np.nan)
        return daily.rolling(3, min_periods=3).mean()

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            rise = pd.to_numeric(df[RISE], errors="coerce") if RISE in df.columns else pd.Series(np.nan, index=df.index)
            lone = pd.to_numeric(df[LONE], errors="coerce") if LONE in df.columns else pd.Series(np.nan, index=df.index)
            rise = rise.where(rise.notna(), _recompute_rise(df))
            lone = lone.where(lone.notna(), _recompute_breadth(df))
            active = fc != 0
            situ = (rise > 0) & (lone <= 0)
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc > 0)).sum())

    threshold_words = ("confirm: mean excess > 0 with t >= 2 and upper half beats lower half; "
                       "reject: mean excess < 0 with t <= -2; else inconclusive; needs >= 100 cases on >= 60 days")
    reading = ("Situation raw values are the recorded rise/lone last_history_value (recomputed from closes only where "
               "missing); cases are grid bars (positions 0,5,10,... per window) with forecast > 0 and a close 5 bars later "
               "in the same window; the coin's drift is the mean 5-bar return over all grid bars of all its windows; the t "
               "sums each UTC day's deviations into one (clustered standard error with D/(D-1) correction); the upper half "
               "is forecast strictly above the median, the lower half at or below it; too few cases gives 'not observable' "
               "as the workflow requires.")

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": "mean excess 5-bar return on cases", "value": None,
                             "statistic": None, "threshold": threshold_words},
            "supporting_check": {"name": "upper-half minus lower-half mean excess return", "value": None, "passed": None},
            "counts": {"cases": 0, "distinct days": 0},
            "decided_by": "The strategy held no position, so the minimum of 100 cases on 60 days is not reached.",
            "reading": reading,
        }

    agreement = n_agree / n_active
    if agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": "mean excess 5-bar return on cases", "value": None,
                             "statistic": None, "threshold": threshold_words},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": (f"Only {agreement:.1%} of active bars are long on bars where the 3-day return is above 0 and "
                           "the 3-day breadth is at or below 0, below the 90 % the Fidelity requires."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                r = c[i + H] / c[i] - 1.0
                grid_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] > 0:
                    coin_cases.append((r, float(fc[i]), ts.iloc[i].normalize()))
        if not grid_rets:
            continue
        drift = float(np.mean(grid_rets))
        for r, f, d in coin_cases:
            rows.append({"excess": r - drift, "forecast": f, "day": d})

    cases = pd.DataFrame(rows, columns=["excess", "forecast", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    mean_ex = float(cases["excess"].mean()) if n_cases else None
    t = None
    if n_cases > 0 and n_days > 1:
        dev = cases["excess"] - mean_ex
        s = dev.groupby(cases["day"]).sum().values
        var = (s ** 2).sum() * n_days / (n_days - 1) / (n_cases ** 2)
        se = np.sqrt(var)
        if se > 0:
            t = float(mean_ex / se)

    supp_val, supp_pass = None, None
    if n_cases > 1:
        med = cases["forecast"].median()
        up = cases.loc[cases["forecast"] > med, "excess"]
        lo = cases.loc[cases["forecast"] <= med, "excess"]
        if len(up) > 0 and len(lo) > 0:
            supp_val = float(up.mean() - lo.mean())
            supp_pass = bool(supp_val > 0)

    main = {"name": "mean excess 5-bar return on cases", "value": mean_ex,
            "statistic": {"name": "t of the mean, cases of a day summed into one", "value": t} if t is not None else None,
            "threshold": threshold_words}
    supporting = {"name": "upper-half minus lower-half mean excess return", "value": supp_val, "passed": supp_pass}

    if n_cases < 100 or n_days < 60:
        status = "not observable"
        decided = (f"The minimum of 100 cases on at least 60 distinct days is not reached "
                   f"({n_cases} cases on {n_days} days).")
    elif t is None:
        status = "inconclusive"
        decided = "The t-statistic could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_ex > 0 and t >= 2 and supp_pass:
        status = "confirmed"
        decided = "The mean excess return is above 0 with t >= 2 and the upper half beats the lower half."
    elif mean_ex > 0 and t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the upper half fails to beat the lower half, which the plan calls inconclusive."
    elif mean_ex < 0 and t <= -2:
        status = "rejected"
        decided = "The mean excess return is below 0 with t <= -2: lone rises reverse."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
