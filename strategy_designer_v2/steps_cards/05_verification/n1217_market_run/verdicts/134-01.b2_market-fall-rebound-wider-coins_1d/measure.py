import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    RAW = "debug_info.components.market_fall.last_history_value"

    def _f(x):
        if x is None:
            return None
        try:
            x = float(x)
        except Exception:
            return None
        return x if np.isfinite(x) else None

    # ---------- 1. situation check: market fell that day -> long ----------
    n_active = 0
    n_agree = 0
    rows = []  # (coin, day, forecast, excess next-day return)

    for coin, wins in bars.items():
        # coin's mean daily return over all windows together
        all_rets = []
        prepared = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy()
            d["_ts"] = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            d = d.sort_values("_ts").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            nxt = close.shift(-1) / close - 1.0  # inside this window only
            d["_next"] = nxt
            all_rets.append(nxt.dropna().values)
            prepared.append(d)
        if not prepared:
            continue
        allr = np.concatenate(all_rets) if all_rets else np.array([])
        allr = allr[np.isfinite(allr)]
        coin_mean = float(np.mean(allr)) if allr.size else np.nan

        for d in prepared:
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)
            if "market_return" in d.columns:
                raw = raw.fillna(pd.to_numeric(d["market_return"], errors="coerce"))

            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw < 0) & (fc > 0)
            n_agree += int(agree.sum())

            sel = (fc > 0) & d["_next"].notna() & np.isfinite(d["_next"])
            if np.isfinite(coin_mean):
                for i in np.where(sel.values)[0]:
                    rows.append((coin, d["_ts"].iloc[i].floor("D"),
                                 float(fc.iloc[i]),
                                 float(d["_next"].iloc[i]) - coin_mean))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.90)

    main_name = "forecast-weighted mean next-day excess return, forecast > 0, pooled over coins"
    main_thr = "confirm: mean > 0 with day-clustered t >= 2 (and top-minus-bottom third > 0); reject: mean < 0 with t <= -2"
    sup_name = "mean next-day excess, top third of forecasts minus bottom third (t by day)"
    reading = ("Situation = raw market_fall log move < 0 with forecast > 0; the main t sums each day's "
               "forecast-weighted deviations into one case (cluster-by-day t of the weighted mean); thirds are "
               "pooled forecast terciles (top: forecast >= 2/3 quantile, bottom: <= 1/3 quantile), unweighted means, "
               "with t a Welch t on per-day means of each third; the 100-day minimum counts distinct UTC days "
               "holding a measured bar with forecast > 0, and a shortfall is reported as not observable.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": _f(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"distinct market-fall days with a positive forecast": None,
                       "active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are market down days held long "
                           "(agreement %.3f): the config does not trade the plan's situation on its side." %
                           (agreement if agreement is not None else float("nan"))),
            "reading": reading,
        }

    # ---------- 2. main measure ----------
    df = pd.DataFrame(rows, columns=["coin", "day", "f", "x"])
    n_days = int(df["day"].nunique()) if len(df) else 0
    n_cases = int(len(df))

    m = None
    t = None
    if n_cases > 0 and df["f"].sum() > 0:
        W = df["f"].sum()
        m = float((df["f"] * df["x"]).sum() / W)
        df["_e"] = df["f"] * (df["x"] - m)
        e_d = df.groupby("day")["_e"].sum().values
        D = len(e_d)
        if D > 1:
            var = (e_d ** 2).sum() / (W ** 2) * D / (D - 1)
            se = np.sqrt(var)
            t = float(m / se) if se > 0 else None

    # ---------- supporting check ----------
    sup_val = None
    sup_t = None
    sup_pass = None
    if n_cases > 0:
        q1 = df["f"].quantile(1.0 / 3.0)
        q2 = df["f"].quantile(2.0 / 3.0)
        top = df[df["f"] >= q2]
        bot = df[df["f"] <= q1]
        if len(top) and len(bot):
            sup_val = float(top["x"].mean() - bot["x"].mean())
            sup_pass = bool(sup_val > 0)
            td = top.groupby("day")["x"].mean().values
            bd = bot.groupby("day")["x"].mean().values
            if len(td) > 1 and len(bd) > 1:
                tt = stats.ttest_ind(td, bd, equal_var=False).statistic
                sup_t = _f(tt)

    counts = {"distinct market-fall days with a positive forecast": n_days,
              "bars with forecast > 0 measured": n_cases}

    if n_days < 100:
        status = "not observable"
        decided = "Only %d distinct market-fall days with a positive forecast, below the plan's minimum of 100." % n_days
    elif m is None or t is None:
        status = "inconclusive"
        decided = "The weighted mean or its day-clustered t could not be computed."
    elif m > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        decided = "Weighted mean excess return is positive with t >= 2 and top-minus-bottom third is above 0."
    elif m < 0 and t <= -2:
        status = "rejected"
        decided = "Weighted mean excess return is negative with t <= -2."
    elif m > 0 and t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the top-minus-bottom third difference is not above 0, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The day-clustered t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": _f(agreement), "passed": True},
        "main_measure": {"name": main_name,
                         "value": _f(m),
                         "statistic": ({"name": "t of weighted mean, days as cases", "value": _f(t)}
                                       if t is not None else None),
                         "threshold": main_thr},
        "supporting_check": {"name": sup_name, "value": _f(sup_val), "passed": sup_pass,
                             "t_by_day": _f(sup_t)},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
