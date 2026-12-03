import numpy as np
import pandas as pd


def measure(bars):
    H = 2
    FC = "forecast"

    # ---------- 1. Situation check: up day (close > prior close), short side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d[FC], errors="coerce").values
            prev = np.r_[np.nan, close[:-1]]
            # The first row of a window has no prior close in the record, so it is not judged.
            ok = ~np.isnan(fc) & (fc != 0) & ~np.isnan(prev) & ~np.isnan(close)
            up = close > prev
            n_active += int(ok.sum())
            n_agree += int((ok & up & (fc < 0)).sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean short-direction 2-bar return minus coin's normal 2-bar drift, per case"
    thr = "confirm: mean > 0 with t >= 2 (and check passes); reject: mean < 0 with t <= -2"
    reading = ("Situation = close above the prior close with forecast < 0 (first row of each window not judged); "
               "normal drift = coin's mean 2-bar return on the non-overlapping grid of all its windows; "
               "t = mean / SE with per-day summed deviations (N/(N-1) correction); "
               "top half = |forecast| strictly above the median, bottom half = at or below; "
               "the plan's 'otherwise inconclusive' for too few cases is reported as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a nonzero forecast are up days (close above prior close) "
                           "with a short (negative) forecast, as the Fidelity's situation and side require."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d[FC], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if np.isnan(c0) or np.isnan(c1) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                if not np.isnan(fc[i]) and fc[i] < 0:
                    coin_cases.append((ts.iloc[i].strftime("%Y-%m-%d"), r, float(fc[i])))
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))
        for day, r, f in coin_cases:
            rows.append({"day": day, "x": -(r - drift), "absf": abs(f)})

    cases = pd.DataFrame(rows, columns=["day", "x", "absf"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    mean = float(cases["x"].mean()) if n_cases else None
    t = None
    if n_cases >= 2 and n_days >= 2:
        dev = cases["x"] - mean
        S = dev.groupby(cases["day"]).sum()
        var_sum = float((S ** 2).sum()) * n_days / (n_days - 1)
        se = np.sqrt(var_sum) / n_cases
        if se > 0:
            t = float(mean / se)

    sup_val = None
    sup_pass = None
    if n_cases >= 2:
        med = float(cases["absf"].median())
        top = cases.loc[cases["absf"] > med, "x"]
        bot = cases.loc[cases["absf"] <= med, "x"]
        if len(top) > 0 and len(bot) > 0:
            sup_val = float(top.mean() - bot.mean())
            sup_pass = bool(sup_val > 0)

    main = {"name": main_name, "value": mean,
            "statistic": ({"name": "t of the mean, same-day cases pooled", "value": t} if t is not None else None),
            "threshold": thr}
    support = {"name": "top-half minus bottom-half |forecast| mean excess return", "value": sup_val,
               "passed": sup_pass}

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided = (f"Minimum not reached: {n_cases} cases on {n_days} distinct days, "
                   "the plan requires at least 30 cases on at least 30 distinct days.")
    elif t is None or mean is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean > 0 and t >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "Mean short-direction excess return above 0 with t >= 2 and top half minus bottom half > 0."
        else:
            status = "inconclusive"
            decided = "The main measure confirms (mean > 0, t >= 2) but the supporting check fails."
    elif mean < 0 and t <= -2:
        status = "rejected"
        decided = "Mean short-direction excess return below 0 with t <= -2: up days closing high rise more than drift."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, meeting neither the confirm nor the reject rule."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
