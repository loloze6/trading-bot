import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    RAW = "debug_info.components.fall3.last_history_value"

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = df["close"].astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            ret3_px = close / close.shift(H) - 1.0
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
                raw = raw.where(raw.notna(), ret3_px)
            else:
                raw = ret3_px
            trend = df["regime_trend"].astype(str)
            agit = df["regime_agitation"].astype(str)
            situation = (trend == "falling") & (agit == "calm") & (raw < 0)
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean excess short return over 3 bars (net of coin drift), forecast < 0, non-overlapping grid"
    main_thr = "confirm: mean > 0 with t >= 2 (day-clustered); reject: t <= -2"
    sup_name = "larger-half minus smaller-half mean excess short return, split at median |forecast|"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"independent case-days": None},
            "decided_by": ("Fewer than 90% of the active bars are short bars in the falling calm regime "
                           "with a negative 3-day return, as the Fidelity requires"
                           if n_active > 0 else "The record has no active bar to compare with the plan's situation."),
            "reading": "The situation is regime_trend == falling, regime_agitation == calm and the raw 3-day return < 0 (recomputed from closes where not recorded), side short.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for t in range(0, n, H):
                if t + H >= n:
                    break
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_grid_rets.append(r)
                if fc[t] < 0:
                    coin_cases.append((r, fc[t], ts.iloc[t].normalize()))
        if not coin_grid_rets:
            continue
        mu = float(np.mean(coin_grid_rets))
        for r, f, d in coin_cases:
            rows.append({"x": -(r - mu), "size": abs(f), "day": d})

    cases = pd.DataFrame(rows, columns=["x", "size", "day"])
    n_cases = len(cases)
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"independent case-days": n_days, "cases": n_cases}

    reading = ("Cases are grid bars (positions 0,3,6,... of each window, with t+3 inside the window) where forecast < 0; "
               "the drift is the coin's mean 3-bar return on that grid over all its windows; t clusters deviations by UTC day; "
               "the larger half is |forecast| strictly above the median, the smaller half at or below it; "
               "the plan's 30 case-day minimum, if not reached, gives 'not observable'.")

    def clustered_t(df_):
        m = float(df_["x"].mean())
        dev = df_["x"] - m
        per_day = dev.groupby(df_["day"]).sum().values
        k = len(per_day)
        if k < 2:
            return m, None
        se = np.sqrt(np.sum(per_day ** 2) * k / (k - 1)) / len(df_)
        if se == 0:
            return m, None
        return m, float(m / se)

    if n_days < 30:
        main_val = float(cases["x"].mean()) if n_cases else None
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": main_val, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": counts,
            "decided_by": f"The plan's minimum of 30 independent case-days is not reached ({n_days}).",
            "reading": reading,
        }

    m, t_main = clustered_t(cases)

    med = float(cases["size"].median())
    large = cases.loc[cases["size"] > med, "x"].values
    small = cases.loc[cases["size"] <= med, "x"].values
    diff, welch_t = None, None
    if len(large) >= 1 and len(small) >= 1:
        diff = float(np.mean(large) - np.mean(small))
    if len(large) >= 2 and len(small) >= 2:
        tt = stats.ttest_ind(large, small, equal_var=False)
        if np.isfinite(tt.statistic):
            welch_t = float(tt.statistic)
    sup_pass = bool(diff is not None and diff > 0)

    if (t_main is not None and t_main <= -2):
        status = "rejected"
        decided = f"Reject: the main mean has t = {t_main:.2f} <= -2 (falls rebound against drift)."
    elif welch_t is not None and welch_t <= -2:
        status = "rejected"
        decided = f"Reject: the supporting check's difference has Welch t = {welch_t:.2f} <= -2 (larger falls followed by less decline)."
    elif m > 0 and t_main is not None and t_main >= 2 and sup_pass:
        status = "confirmed"
        decided = f"Confirm: main mean > 0 with t = {t_main:.2f} >= 2 and the supporting difference {diff:.4f} > 0."
    else:
        status = "inconclusive"
        if m > 0 and t_main is not None and t_main >= 2:
            decided = "Inconclusive: the main measure confirms but the supporting difference is not positive, with Welch t above -2."
        else:
            decided = "Inconclusive: the main t is between -2 and 2 (or undefined) and no reject rule is met."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": m,
                         "statistic": ({"name": "t of the mean, cases summed per day", "value": t_main}
                                       if t_main is not None else None),
                         "threshold": main_thr},
        "supporting_check": {"name": sup_name, "value": diff, "passed": sup_pass,
                             "welch_t": welch_t, "n_larger": int(len(large)), "n_smaller": int(len(small))},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
