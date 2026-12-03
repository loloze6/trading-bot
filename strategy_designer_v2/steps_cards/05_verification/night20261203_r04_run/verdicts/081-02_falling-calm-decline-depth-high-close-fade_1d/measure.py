import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    FC = "forecast"
    H = 1  # plan horizon: 1 bar

    # ---------- 1. Situation check: high close (close location > 0.5), short side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp")
            f = pd.to_numeric(d[FC], errors="coerce")
            hi = pd.to_numeric(d["high"], errors="coerce")
            lo = pd.to_numeric(d["low"], errors="coerce")
            cl = pd.to_numeric(d["close"], errors="coerce")
            rng = hi - lo
            closeloc = (cl - lo) / rng.where(rng > 0)
            active = f.notna() & (f != 0)
            situ = (closeloc > 0.5) & (f < 0)
            n_active += int(active.sum())
            n_agree += int((active & situ).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)
    threshold_txt = "confirm: mean > 0 with day-clustered t >= 2 over >= 100 case-days and check difference > 0; reject: mean < 0 with t <= -2, or check Welch t <= -2"
    main_name = "mean next-bar short-direction return minus the coin's mean daily return, over cases"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("No active (non-zero forecast) bars in the record." if n_active == 0 else
                           f"Only {agreement:.3f} of active bars are high-close (close location > 0.5) bars with a short forecast, below 0.9."),
            "reading": "Close location computed as (close - low) / (high - low) from the bar's prices; bars with high == low are not situation bars.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            cl = pd.to_numeric(d["close"], errors="coerce")
            f = pd.to_numeric(d[FC], errors="coerce")
            ret = cl.shift(-H) / cl - 1.0  # inside the window only
            grid = (np.arange(len(d)) % H) == 0
            ret_g = ret[grid]
            coin_rets.append(ret_g.dropna().values)
            ts = pd.to_datetime(d["timestamp"], utc=True)
            m = grid & (f < 0) & ret.notna()
            for i in np.where(m)[0]:
                coin_cases.append((ts.iloc[i].normalize(), float(ret.iloc[i]), float(f.iloc[i])))
        allr = np.concatenate(coin_rets) if coin_rets else np.array([])
        if len(allr) == 0:
            continue
        mu = float(np.mean(allr))
        for day, r, fc in coin_cases:
            rows.append({"day": day, "x": -(r - mu), "absf": abs(fc), "coin": coin})

    cases = pd.DataFrame(rows, columns=["day", "x", "absf", "coin"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"case-days": n_days, "cases": n_cases}

    mean_x = float(cases["x"].mean()) if n_cases else None
    t_main = None
    if n_cases >= 2 and n_days >= 2:
        dev = cases["x"] - mean_x
        S = dev.groupby(cases["day"]).sum().values
        var = (n_days / (n_days - 1.0)) * np.sum(S ** 2) / (n_cases ** 2)
        se = np.sqrt(var)
        t_main = float(mean_x / se) if se > 0 else None

    # Supporting check
    diff = None
    t_chk = None
    if n_cases >= 2:
        med = float(cases["absf"].median())
        deep = cases.loc[cases["absf"] > med, "x"].values
        shal = cases.loc[cases["absf"] <= med, "x"].values
        counts["deeper half cases"] = int(len(deep))
        counts["shallower half cases"] = int(len(shal))
        if len(deep) >= 1 and len(shal) >= 1:
            diff = float(np.mean(deep) - np.mean(shal))
        if len(deep) >= 2 and len(shal) >= 2:
            tt = stats.ttest_ind(deep, shal, equal_var=False)
            t_chk = float(tt.statistic) if np.isfinite(tt.statistic) else None
    chk_pass = None if diff is None else bool(diff > 0)

    reading = ("Close location = (close - low)/(high - low); cases are bars with forecast < 0 on the 1-bar grid (every bar) with a next close in the same window; "
               "the coin's mean daily return is the mean of all its 1-bar returns over all windows; the day-clustered t uses per-day summed deviations with a D/(D-1) correction; "
               "the median split puts |forecast| > median in the deeper half and <= median in the shallower half; the 100 case-day minimum is applied as 'not observable'.")

    def out(status, decided):
        return {
            "status": status,
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": mean_x,
                             "statistic": ({"name": "t (cases of one day summed)", "value": t_main} if t_main is not None else None),
                             "threshold": threshold_txt},
            "supporting_check": {"name": "deeper minus shallower half mean short excess return (Welch t = %s)" % (
                "nan" if t_chk is None else f"{t_chk:.3f}"), "value": diff, "passed": chk_pass},
            "counts": counts,
            "decided_by": decided,
            "reading": reading,
        }

    if n_days < 100:
        return out("not observable", f"Only {n_days} case-days, below the plan's minimum of 100.")
    if t_main is None:
        return out("inconclusive", "The main measure's t could not be computed.")

    if mean_x < 0 and t_main <= -2:
        return out("rejected", "Reject: the main measure is negative with t <= -2 (high closes are followed by next days stronger than the coin's drift).")
    if t_chk is not None and diff is not None and diff < 0 and t_chk <= -2:
        return out("rejected", "Reject: the supporting check's difference has Welch t <= -2 (deeper declines give smaller falls).")
    if mean_x > 0 and t_main >= 2:
        if chk_pass:
            return out("confirmed", "Confirm: the main measure is positive with t >= 2 over at least 100 case-days and the deeper-minus-shallower difference is positive.")
        return out("inconclusive", "Inconclusive: a confirming main measure whose check difference is not above 0 but not at t <= -2.")
    return out("inconclusive", "Inconclusive: the main t is between -2 and 2.")
