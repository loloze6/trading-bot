import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    UP = "debug_info.components.shock_up.last_history_value"
    DN = "debug_info.components.shock_down.last_history_value"

    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy()
            d["timestamp"] = pd.to_datetime(d["timestamp"], utc=True)
            d = d.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            up = pd.to_numeric(d[UP], errors="coerce") if UP in d.columns else pd.Series(np.nan, index=d.index)
            dn = pd.to_numeric(d[DN], errors="coerce") if DN in d.columns else pd.Series(np.nan, index=d.index)
            prev_ret = close / close.shift(1) - 1.0  # inside the window only
            next_ret = close.shift(-1) / close - 1.0  # inside the window only
            out = pd.DataFrame({
                "coin": coin,
                "window": w,
                "day": d["timestamp"].dt.floor("D"),
                "forecast": fc,
                "up": up,
                "dn": dn,
                "prev_ret": prev_ret,
                "next_ret": next_ret,
            })
            rows.append(out)

    if not rows:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": None, "supporting_check": None, "counts": {},
            "decided_by": "The record holds no bars.", "reading": "none",
        }

    allb = pd.concat(rows, ignore_index=True)

    # ---- Day direction and shock existence: from raw components, fall back to prices
    au = allb["up"].abs()
    ad = allb["dn"].abs()
    comp_known = au.notna() & ad.notna()
    shock_comp = (au.fillna(0) + ad.fillna(0)) > 0
    shock_price = allb["prev_ret"].fillna(0) != 0
    allb["shock"] = np.where(comp_known, shock_comp, shock_price)
    up_comp = au.fillna(0) > ad.fillna(0)
    dn_comp = ad.fillna(0) > au.fillna(0)
    allb["is_up"] = np.where(comp_known, up_comp, allb["prev_ret"] > 0)
    allb["is_dn"] = np.where(comp_known, dn_comp, allb["prev_ret"] < 0)

    # ---- Situation check: a shock of either sign (non-flat day), expected side long
    active = allb["forecast"].notna() & (allb["forecast"] != 0)
    n_active = int(active.sum())
    if n_active == 0:
        agreement = 0.0
    else:
        ok = active & allb["shock"].astype(bool) & (allb["forecast"] > 0)
        agreement = float(ok.sum()) / n_active
    passed = agreement >= 0.90
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None, "supporting_check": None, "counts": {"active bars": n_active},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are long bars after a non-flat day "
                          "(a shock of either sign), which the plan's Fidelity requires.",
            "reading": "The situation is a non-flat day read from the raw shock components (prices where missing), on the long side.",
        }

    # ---- Next-day excess return: minus the coin's mean daily return over all its windows
    coin_mean = allb.groupby("coin")["next_ret"].mean()
    allb["excess"] = allb["next_ret"] - allb["coin"].map(coin_mean)

    reg = allb.dropna(subset=["excess", "forecast"]).copy()
    n_obs = len(reg)
    n_days = int(reg["day"].nunique())

    slope = None
    t_slope = None
    if n_obs >= 3 and reg["forecast"].var() > 0:
        x = reg["forecast"].values.astype(float)
        y = reg["excess"].values.astype(float)
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        b = float(np.sum(xc * (y - y.mean())) / sxx)
        a = y.mean() - b * x.mean()
        e = y - a - b * x
        score = pd.Series(xc * e).groupby(reg["day"].values).sum()
        G = len(score)
        var_b = float(np.sum(score.values ** 2)) / sxx ** 2
        if G > 1:
            var_b *= G / (G - 1) * (n_obs - 1) / (n_obs - 2)
        se = np.sqrt(var_b) if var_b > 0 else np.nan
        slope = b
        t_slope = float(b / se) if se and np.isfinite(se) else None

    # ---- Supporting check: top 20% of each coin's forecasts, up days vs down days
    q80 = allb.groupby("coin")["forecast"].quantile(0.8)
    top = reg[reg["forecast"] >= reg["coin"].map(q80)]
    top_up = top.loc[top["is_up"].astype(bool), "excess"].dropna()
    top_dn = top.loc[top["is_dn"].astype(bool), "excess"].dropna()
    n_up = int(len(top_up))
    n_dn = int(len(top_dn))
    up_mean = float(top_up.mean()) if n_up > 0 else None
    up_t = None
    if n_up >= 2 and top_up.std(ddof=1) > 0:
        up_t = float(top_up.mean() / (top_up.std(ddof=1) / np.sqrt(n_up)))
    diff = None
    diff_t = None
    if n_up >= 2 and n_dn >= 2:
        diff = float(top_up.mean() - top_dn.mean())
        tt = stats.ttest_ind(top_up.values, top_dn.values, equal_var=False)
        diff_t = float(tt.statistic) if np.isfinite(tt.statistic) else None
    if up_mean is None or up_t is None:
        check_passed = None
    else:
        check_passed = not (up_mean < 0 and up_t <= -2)

    counts = {
        "independent days": n_days,
        "top-20% up-day cases": n_up,
        "top-20% down-day cases": n_dn,
        "coin-days in the regression": n_obs,
    }

    main = {
        "name": "slope of next-day excess return on forecast (day-clustered)",
        "value": slope,
        "statistic": {"name": "slope t, coin-days of one calendar day summed as one case",
                      "value": t_slope} if t_slope is not None else None,
        "threshold": "confirm: slope positive with t >= 2 and the up-day check passes; reject: t <= -2, or a confirming slope with top-20% up days' mean negative with t <= -2",
    }
    supp = {
        "name": "mean next-day excess return after top-20% up days (t of the mean)",
        "value": up_mean,
        "passed": check_passed,
        "t": up_t,
        "up_minus_down": diff,
        "up_minus_down_welch_t": diff_t,
    }

    reading = ("The slope's t uses OLS with intercept on all coin-days and a cluster-robust error with the scores of each "
               "calendar day summed; top 20% is forecast at or above each coin's 80th percentile, an up day is a bar whose "
               "shock_up raw value exceeds shock_down's (prices where missing), the up-day t is the ordinary t of the mean, "
               "and the plan's own reject rule is applied to a confirming slope whose up days give back.")

    if n_days < 1000 or n_up < 100:
        missing = []
        if n_days < 1000:
            missing.append(f"independent days {n_days} < 1000")
        if n_up < 100:
            missing.append(f"top-20% up-day cases {n_up} < 100")
        return {"status": "not observable",
                "situation_check": {"agreement": agreement, "passed": True},
                "main_measure": main, "supporting_check": supp, "counts": counts,
                "decided_by": "Minimum count not reached: " + "; ".join(missing) + ".",
                "reading": reading}

    if t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_slope <= -2:
        status = "rejected"
        decided = "Reject: the slope is negative with t <= -2."
    elif t_slope >= 2 and slope > 0:
        if check_passed is True:
            status = "confirmed"
            decided = "Confirm: the slope is positive with t >= 2 and the top-20% up days do not give back with t <= -2."
        elif check_passed is False:
            status = "rejected"
            decided = "Reject: the slope confirms but large up days give back (mean negative with t <= -2)."
        else:
            status = "inconclusive"
            decided = "Inconclusive: a confirming slope whose up-day check cannot be read."
    else:
        status = "inconclusive"
        decided = "Inconclusive: the slope's t lies between -2 and 2."

    return {"status": status,
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": main, "supporting_check": supp, "counts": counts,
            "decided_by": decided, "reading": reading}
