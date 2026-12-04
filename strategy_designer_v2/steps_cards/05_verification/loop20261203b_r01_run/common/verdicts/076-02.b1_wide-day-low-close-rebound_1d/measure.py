import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    LONG_PERIOD = 20
    MIN_CASES = 100
    MIN_DAYS = 50

    # ---------- 1. situation check: does the forecast hold longs on the Fidelity's days? ----------
    n_active = 0
    n_active_eval = 0
    n_agree = 0
    n_unevaluable = 0

    # ---------- 2. data for the criterion ----------
    case_rows = []  # (day, excess, forecast)

    for coin, windows in bars.items():
        # the coin's mean daily return over all windows together (holding)
        all_rets = []
        prepared = {}
        for w, df in windows.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy()
            d["timestamp"] = pd.to_datetime(d["timestamp"], utc=True)
            d = d.sort_values("timestamp").reset_index(drop=True)
            for c in ["open", "high", "low", "close", "forecast"]:
                d[c] = pd.to_numeric(d[c], errors="coerce")
            d["ret1"] = d["close"].shift(-1) / d["close"] - 1.0  # inside the window only
            all_rets.append(d["ret1"].dropna().values)
            prepared[w] = d
        if not prepared:
            continue
        cat = np.concatenate(all_rets) if all_rets else np.array([])
        coin_mean = float(np.mean(cat)) if len(cat) > 0 else np.nan

        for w, d in prepared.items():
            hi, lo, cl = d["high"], d["low"], d["close"]
            rngabs = hi - lo
            # close location from the low: (close - low) / (high - low)
            cloc = (cl - lo) / rngabs.replace(0, np.nan)
            # relative range expansion: (range/close) over its 20-bar mean (current bar included) minus 1
            relr = rngabs / cl
            long_mean = relr.rolling(LONG_PERIOD, min_periods=LONG_PERIOD).mean()
            expansion = relr / long_mean - 1.0
            evaluable = cloc.notna() & expansion.notna()
            situation = (cloc < 0.5) & (expansion > 0.0)

            fc = d["forecast"]
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            ev_act = active & evaluable
            n_unevaluable += int((active & ~evaluable).sum())
            n_active_eval += int(ev_act.sum())
            n_agree += int((ev_act & situation & (fc > 0)).sum())

            # cases: forecast above 0, next-day return inside the window
            cmask = fc.notna() & (fc > 0) & d["ret1"].notna()
            if np.isfinite(coin_mean):
                for _, r in d.loc[cmask].iterrows():
                    case_rows.append((r["timestamp"].floor("D"),
                                      float(r["ret1"] - coin_mean),
                                      float(r["forecast"])))

    agreement = (n_agree / n_active_eval) if n_active_eval > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading_sit = ("the situation is rebuilt from prices as close location (close-low)/(high-low) < 0.5 and "
                   "(range/close) over its 20-bar in-window mean including the current bar minus 1 > 0, active bars "
                   "in a window's first 19 rows (no 20-bar history in the record) are left out of the agreement share")
    reading_main = ("the one-bar grid takes every bar, holding is each coin's mean one-bar return over all its windows, "
                    "and the day-clustered t sums the cases' deviations per UTC day with a G/(G-1) correction "
                    "(the ordinary t when each day has one case)")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars evaluable": n_active_eval,
                       "active bars not evaluable": n_unevaluable},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are long bars on days that close "
                           "below mid-range with a range wider than its 20-day mean, as the Fidelity's situation states."),
            "reading": reading_sit + ".",
        }

    # ---------- criterion ----------
    n_cases = len(case_rows)
    if n_cases > 0:
        cdf = pd.DataFrame(case_rows, columns=["day", "excess", "forecast"])
    else:
        cdf = pd.DataFrame(columns=["day", "excess", "forecast"])
    n_days = int(cdf["day"].nunique()) if n_cases > 0 else 0

    mean_ex = float(cdf["excess"].mean()) if n_cases > 0 else None
    t_val = None
    if n_cases > 1 and n_days > 1:
        dev = cdf["excess"] - mean_ex
        S = dev.groupby(cdf["day"]).sum()
        G = len(S)
        var_mean = (G / (G - 1.0)) * float((S ** 2).sum()) / (n_cases ** 2)
        if var_mean > 0:
            t_val = float(mean_ex / np.sqrt(var_mean))

    slope = None
    if n_cases > 2 and cdf["forecast"].nunique() > 1:
        slope = float(stats.linregress(cdf["forecast"].astype(float).values,
                                       cdf["excess"].astype(float).values).slope)
    slope_pass = None if slope is None else bool(slope > 0)

    counts = {"cases": n_cases, "distinct days": n_days}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided_by = (f"The plan needs at least {MIN_CASES} cases on at least {MIN_DAYS} distinct days; "
                      f"the record has {n_cases} cases on {n_days} days.")
    elif t_val is None:
        status = "inconclusive"
        decided_by = "The t of the mean excess return cannot be computed, so neither the confirm nor the reject rule is met."
    elif mean_ex > 0 and t_val >= 2:
        if slope_pass:
            status = "confirmed"
            decided_by = "The mean excess return is positive with a t of 2 or more and the slope on the forecast is above 0."
        else:
            status = "inconclusive"
            decided_by = "A confirming t (2 or more) with a slope of the excess return on the forecast at or below 0 is inconclusive."
    elif mean_ex < 0 and t_val <= -2:
        status = "rejected"
        decided_by = "The mean excess return is negative with a t of -2 or less."
    else:
        status = "inconclusive"
        decided_by = "The t of the mean excess return lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": "mean next-day excess return over holding, forecast > 0",
            "value": mean_ex,
            "statistic": None if t_val is None else {"name": "t of the mean, cases of one day together", "value": t_val},
            "threshold": "confirm: mean > 0 with t >= 2 (and slope > 0); reject: mean < 0 with t <= -2",
        },
        "supporting_check": {"name": "OLS slope of next-day excess return on forecast > 0",
                             "value": slope, "passed": slope_pass},
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading_sit + "; " + reading_main + ".",
    }
