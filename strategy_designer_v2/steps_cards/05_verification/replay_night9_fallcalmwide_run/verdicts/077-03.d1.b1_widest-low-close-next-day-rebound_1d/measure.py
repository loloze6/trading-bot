import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    LOC_MIN = 0.75     # Fidelity: "lower-quarter close" (the config's 0.8 is inside it)
    WIDE_MIN = 2.0     # Fidelity: range of at least 2 30-day return standard deviations
    WIDE_TOL = 0.95    # tolerance on the recomputed width (std convention unknown)
    VOL_N = 30
    MIN_DAYS = 30

    # ---------- per coin: mean daily return over all windows ----------
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) < 2:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            r = c[1:] / c[:-1] - 1.0
            rets.append(r[np.isfinite(r)])
        allr = np.concatenate(rets) if rets else np.array([])
        coin_mean[coin] = float(np.mean(allr)) if allr.size else np.nan

    # ---------- situation check + collect cases ----------
    n_active = 0
    n_agree = 0
    n_active_checkable = 0
    case_rows = []

    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            o_high = pd.to_numeric(df["high"], errors="coerce").astype(float)
            o_low = pd.to_numeric(df["low"], errors="coerce").astype(float)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float).fillna(0.0)
            alloc = pd.to_numeric(df["postRebalance_current_allocation"], errors="coerce").astype(float)

            rng = o_high - o_low
            loc = (o_high - close) / rng.replace(0, np.nan)
            ret = close.pct_change()
            sd = ret.rolling(VOL_N, min_periods=20).std(ddof=1)
            wide = (rng / close) / sd.replace(0, np.nan)

            active = fc != 0
            for i in np.where(active.values)[0]:
                n_active += 1
                l, wd = loc.iloc[i], wide.iloc[i]
                if not (np.isfinite(l) and np.isfinite(wd)):
                    continue
                n_active_checkable += 1
                if l >= LOC_MIN and wd >= WIDE_MIN * WIDE_TOL and fc.iloc[i] > 0:
                    n_agree += 1

            # cases: position above 0, next-day return inside the window
            nxt = close.shift(-1)
            fwd = nxt / close - 1.0
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            for i in range(len(df)):
                a = alloc.iloc[i]
                if not (np.isfinite(a) and a > 0):
                    continue
                r = fwd.iloc[i]
                if not np.isfinite(r) or not np.isfinite(coin_mean[coin]):
                    continue
                case_rows.append({
                    "day": ts.iloc[i].normalize() if pd.notna(ts.iloc[i]) else None,
                    "x": float(r - coin_mean[coin]),
                    "fc": float(fc.iloc[i]),
                })

    agreement = (n_agree / n_active_checkable) if n_active_checkable > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading = ("Situation checked with the Fidelity's lower-quarter close (CloseLocationInRange 'high' = (high-close)/(high-low) >= 0.75) "
               "and range/close over the std (ddof 1, at least 20 of the last 30 in-window returns) >= 2 with a 5% tolerance, on active bars "
               "where it can be recomputed; 'position above 0' read as postRebalance_current_allocation > 0; the t clusters cases by UTC day "
               "(deviations summed per day); the median split puts forecasts above the median in the upper half, the rest in the lower.")

    main_name = "mean excess next-day return (vs coin's all-window mean), on long bars"
    threshold = "confirm: mean > 0 with t >= 2 and upper-minus-lower > 0; reject: mean < 0 with t <= -2; fewer than 30 days: inconclusive"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars checkable": int(n_active_checkable)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars of a wide (>= 2 return std) "
                           "lower-quarter close, as the Fidelity's situation requires."),
            "reading": reading,
        }

    cases = pd.DataFrame(case_rows)
    n_cases = int(len(cases))
    if n_cases > 0:
        cases = cases.dropna(subset=["day"])
        n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases > 0 else 0

    mean_x = None
    t_val = None
    if n_cases > 0:
        mean_x = float(cases["x"].mean())
        dev = cases["x"] - mean_x
        dsum = dev.groupby(cases["day"]).sum().values
        if n_days > 1:
            se = np.sqrt(np.sum(dsum ** 2) * n_days / (n_days - 1)) / n_cases
            t_val = float(mean_x / se) if se > 0 else None

    # supporting check
    diff = None
    welch_t = None
    sup_pass = None
    if n_cases > 0:
        med = cases["fc"].median()
        up = cases.loc[cases["fc"] > med, "x"].values
        lo = cases.loc[cases["fc"] <= med, "x"].values
        if len(up) > 0 and len(lo) > 0:
            diff = float(np.mean(up) - np.mean(lo))
            if len(up) > 1 and len(lo) > 1:
                tt = stats.ttest_ind(up, lo, equal_var=False)
                welch_t = float(tt.statistic) if np.isfinite(tt.statistic) else None
            sup_pass = bool(diff > 0)

    counts = {"cases": n_cases, "independent days": n_days}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Fewer than 30 cases (independent days): {n_days} days."
    elif mean_x is not None and t_val is not None and mean_x > 0 and t_val >= 2 and sup_pass:
        status = "confirmed"
        decided = "The mean excess next-day return is above 0 with t >= 2 and the upper-minus-lower difference is above 0."
    elif mean_x is not None and t_val is not None and mean_x < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean excess next-day return is below 0 with t <= -2."
    elif t_val is not None and t_val >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the upper-minus-lower difference is not above 0, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_x,
            "statistic": ({"name": "t of the mean, cases of one day summed", "value": t_val} if t_val is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "upper-half minus lower-half (median forecast) mean excess return, Welch",
            "value": diff,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
