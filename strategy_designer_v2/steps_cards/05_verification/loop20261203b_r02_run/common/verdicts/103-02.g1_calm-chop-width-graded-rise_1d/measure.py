import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    WCOL = "debug_info.components.width.last_history_value"

    def width_from_prices(df):
        rng = (df["high"].astype(float) - df["low"].astype(float))
        mean20 = rng.rolling(20, min_periods=20).mean()
        with np.errstate(divide="ignore", invalid="ignore"):
            w = rng / mean20 - 1.0
        w = w.where(mean20 > 0)
        return w

    def raw_width(df):
        rec = pd.to_numeric(df[WCOL], errors="coerce") if WCOL in df.columns else pd.Series(np.nan, index=df.index)
        rec = rec.reset_index(drop=True)
        calc = width_from_prices(df.reset_index(drop=True))
        return rec.where(rec.notna(), calc)

    # ---------------- 1. situation check ----------------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for wname, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            w = raw_width(d)
            active = fc != 0
            n_active += int(active.sum())
            agree = active & (fc > 0) & (w > 0)
            n_agree += int(agree.sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "pooled slope of excess 5-bar forward return on raw width (regime bars, non-overlapping grid)"
    thr = "slope t >= 2 confirms (with widest-minus-narrowest fifth > 0); t <= -2 rejects; between is inconclusive"
    reading = ("Situation for the check is a raw width above 0 on the long side (the regime is left to code); "
               "widths missing from the record are recomputed from prices as range over its 20-bar mean (today included) minus 1; "
               "the coin's mean 5-bar return uses the non-overlapping grid of all its bars in all windows; "
               "the slope's t uses OLS with standard errors clustered by calendar day (UTC) without small-sample correction; "
               "the widest/narrowest fifths are cases with width at or above the 80th / at or below the 20th percentile; "
               "the plan's minimum of 100 cases on 60 days is treated as a minimum count, so missing it gives 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars with a raw width above 0 "
                           "(a day wider than its 20-day average), as the plan's situation requires."
                           if n_active > 0 else "No bar of the record has a non-zero forecast."),
            "reading": reading,
        }

    # ---------------- 2. criterion ----------------
    rows = []
    for coin, wins in bars.items():
        coin_all_rets = []
        coin_cases = []
        for wname, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            w = raw_width(d).values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            trend = d["regime_trend"].astype(str).values
            agit = d["regime_agitation"].astype(str).values
            n = len(d)
            for i in range(0, n - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                coin_all_rets.append(r)
                if trend[i] == "choppy" and agit[i] == "calm" and np.isfinite(w[i]):
                    coin_cases.append((r, float(w[i]), ts[i].floor("D")))
        if len(coin_all_rets) == 0:
            continue
        mu = float(np.mean(coin_all_rets))
        for r, wv, day in coin_cases:
            rows.append({"coin": coin, "excess": r - mu, "width": wv, "day": day})

    cases = pd.DataFrame(rows, columns=["coin", "excess", "width", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"non-overlapping cases": n_cases, "distinct days": n_days}

    slope = None
    t = None
    diff = None
    if n_cases >= 3 and cases["width"].nunique() > 1:
        x = cases["width"].values.astype(float)
        y = cases["excess"].values.astype(float)
        xm, ym = x.mean(), y.mean()
        sxx = float(np.sum((x - xm) ** 2))
        b = float(np.sum((x - xm) * (y - ym)) / sxx)
        a = ym - b * xm
        e = y - a - b * x
        score = pd.Series((x - xm) * e).groupby(cases["day"].values).sum().values
        var_b = float(np.sum(score ** 2)) / sxx ** 2
        slope = b
        t = float(b / np.sqrt(var_b)) if var_b > 0 else None

        q20, q80 = np.quantile(x, 0.2), np.quantile(x, 0.8)
        top = y[x >= q80]
        bot = y[x <= q20]
        if len(top) and len(bot):
            diff = float(top.mean() - bot.mean())

    sup_passed = None if diff is None else bool(diff > 0)
    supporting = {"name": "mean excess 5-bar return, widest fifth minus narrowest fifth",
                  "value": diff, "passed": sup_passed}
    main = {"name": main_name, "value": slope,
            "statistic": None if t is None else {"name": "slope t (day-clustered)", "value": t},
            "threshold": thr}

    if n_cases < 100 or n_days < 60:
        status = "not observable"
        decided = (f"The plan needs at least 100 non-overlapping cases on at least 60 distinct days; "
                   f"the record gives {n_cases} cases on {n_days} days.")
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t >= 2 and sup_passed:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the widest-minus-narrowest difference is above 0 (confirm rule)."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less (reject rule)."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the widest-minus-narrowest difference is at or below 0 (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
