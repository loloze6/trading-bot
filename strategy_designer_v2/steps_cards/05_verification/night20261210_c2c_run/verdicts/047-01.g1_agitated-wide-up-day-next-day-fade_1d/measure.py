import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    FC = "forecast"
    POS = "postRebalance_current_allocation"

    # ---------- gather per-bar data, window by window (never across windows) ----------
    frames = []
    all_rets = {}
    for coin, wins in bars.items():
        coin_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy().reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            prev_ret = close / close.shift(1) - 1.0          # 1-day return (detector rule: > 0)
            next_ret = close.shift(-1) / close - 1.0         # horizon 1 bar, inside the window
            coin_rets.append(next_ret.dropna().values)
            out = pd.DataFrame({
                "coin": coin,
                "window": w,
                "ts": pd.to_datetime(d["timestamp"], utc=True, errors="coerce"),
                "forecast": pd.to_numeric(d[FC], errors="coerce"),
                "pos": pd.to_numeric(d[POS], errors="coerce") if POS in d.columns else np.nan,
                "prev_ret": prev_ret,
                "next_ret": next_ret,
                "trend": d["regime_trend"].astype(str) if "regime_trend" in d.columns else "unknown",
                "agit": d["regime_agitation"].astype(str) if "regime_agitation" in d.columns else "unknown",
            })
            frames.append(out)
        if coin_rets:
            r = np.concatenate(coin_rets)
            all_rets[coin] = float(np.mean(r)) if len(r) else np.nan

    reading = ("Up day = close above the prior close inside the same window (a window's first bar, with no prior "
               "close, is left out of the situation check and the cases); cases = bars with regime_trend 'falling' and "
               "regime_agitation 'agitated', an up day, a nonzero position held after the bar and a next close in the window; "
               "the minimum of 30 is applied to these cases; the main t clusters cases by UTC day (deviations summed per day); "
               "the supporting split puts |forecast| above the median in the larger half and the rest in the smaller half.")

    if not frames:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": "drift-adjusted next-day gain of the position", "value": None,
                             "statistic": None, "threshold": "mean > 0 with t >= 2 to confirm; mean < 0 with t <= -2 to reject"},
            "supporting_check": None,
            "counts": {"in-regime up-day cases": 0},
            "decided_by": "No bars in the record, so fewer than 30 in-regime up-day cases.",
            "reading": reading,
        }

    allb = pd.concat(frames, ignore_index=True)

    # ---------- situation check: active bars should be up days, on the short side ----------
    active = allb[allb["forecast"].fillna(0) != 0]
    active_known = active[active["prev_ret"].notna()]
    n_active = int(len(active_known))
    if n_active > 0:
        agree = (active_known["prev_ret"] > 0) & (active_known["forecast"] < 0)
        agreement = float(agree.mean())
    else:
        agreement = None
    passed = bool(agreement is not None and agreement >= 0.90)

    if agreement is not None and not passed:
        n_not_up = int((active_known["prev_ret"] <= 0).sum())
        n_long = int((active_known["forecast"] > 0).sum())
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": (f"Only {agreement:.1%} of the {n_active} active bars are up days with a short forecast "
                           f"({n_not_up} active bars are not up days, {n_long} are long), below the 90 % the plan's "
                           "situation (a short on up days) requires."),
            "reading": reading,
        }

    # ---------- cases ----------
    allb["drift"] = allb["coin"].map(all_rets)
    in_regime = (allb["trend"] == "falling") & (allb["agit"] == "agitated")
    up = allb["prev_ret"] > 0
    pos_nz = allb["pos"].notna() & (allb["pos"] != 0)
    valid = allb["next_ret"].notna() & allb["drift"].notna()
    cases = allb[in_regime & up & pos_nz & valid].copy()
    cases["adj"] = cases["next_ret"] - cases["drift"]
    cases["gain"] = cases["pos"] * cases["adj"]
    cases["day"] = cases["ts"].dt.floor("D")

    n = int(len(cases))
    n_days = int(cases["day"].nunique()) if n else 0

    # ---------- main measure: mean gain, t with the cases of one day summed together ----------
    mean_gain = float(cases["gain"].mean()) if n else None
    t_main = None
    if n >= 2 and n_days >= 2:
        dev = cases["gain"] - mean_gain
        per_day = dev.groupby(cases["day"]).sum().values
        G = len(per_day)
        var = (G / (G - 1.0)) * float(np.sum(per_day ** 2)) / (n ** 2)
        se = np.sqrt(var)
        if se > 0:
            t_main = float(mean_gain / se)

    # ---------- supporting check: larger |forecast| half minus smaller half ----------
    sup_val, sup_t, sup_pass = None, None, None
    if n >= 4:
        af = cases["forecast"].abs()
        med = float(af.median())
        big = cases.loc[af > med, "adj"].values
        small = cases.loc[af <= med, "adj"].values
        if len(big) >= 2 and len(small) >= 2:
            sup_val = float(np.mean(big) - np.mean(small))
            tt = stats.ttest_ind(big, small, equal_var=False)
            sup_t = float(tt.statistic) if np.isfinite(tt.statistic) else None
            sup_pass = bool(sup_val < 0 and sup_t is not None and sup_t <= -1)
        else:
            sup_pass = False

    counts = {"in-regime up-day cases": n, "days the cases fall on": n_days}
    main = {
        "name": "drift-adjusted next-day gain of the position (pos x (next return - coin mean daily return))",
        "value": mean_gain,
        "statistic": {"name": "t of the mean, cases of one day summed", "value": t_main} if t_main is not None else None,
        "threshold": "confirm: mean > 0 with t >= 2 and supporting check passed; reject: mean < 0 with t <= -2; at least 30 cases",
    }
    support = {
        "name": "mean drift-adjusted next-day return, larger |forecast| half minus smaller half (negative, Welch t <= -1)",
        "value": sup_val,
        "passed": sup_pass,
        "welch_t": sup_t,
    }

    # ---------- decision ----------
    if n < 30:
        status = "not observable"
        decided = f"Only {n} in-regime up-day cases across all coins and windows, below the plan's minimum of 30."
    elif t_main is None:
        status = "inconclusive"
        decided = "The main t could not be computed (no spread across days), so neither rule is met."
    elif mean_gain > 0 and t_main >= 2:
        if sup_pass:
            status = "confirmed"
            decided = (f"The main measure's mean is positive with t = {t_main:.2f} >= 2 on {n} cases, "
                       "and the supporting check passes.")
        else:
            status = "inconclusive"
            decided = (f"The main t = {t_main:.2f} is >= 2 but the supporting check fails "
                       "(the larger-forecast half does not fall more with Welch t <= -1).")
    elif mean_gain < 0 and t_main <= -2:
        status = "rejected"
        decided = f"The main measure's mean is negative with t = {t_main:.2f} <= -2 on {n} cases."
    else:
        status = "inconclusive"
        decided = f"The main t = {t_main:.2f} lies between -2 and 2 on {n} cases."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
