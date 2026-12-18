import numpy as np
import pandas as pd


def measure(bars):
    HORIZON = 3
    MIN_DAYS = 30

    # ---------- 1. Situation check ----------
    # Situation: market's summed average 3-day log move > 0 AND more coins rose than fell over 3 days; side: long.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close_cols = ["close"] + sorted(
                [c for c in df.columns if c.startswith("other_close_")],
                key=lambda s: int(s.split("_")[-1]))
            px = df[close_cols].apply(pd.to_numeric, errors="coerce")
            px = px.where(px > 0)
            logret1 = np.log(px / px.shift(1))
            avg1 = logret1.mean(axis=1, skipna=True)
            cnt1 = logret1.notna().sum(axis=1)
            avg1 = avg1.where(cnt1 > 0)
            mkt = avg1.rolling(3, min_periods=3).sum()
            r3 = px / px.shift(HORIZON) - 1.0
            pos = (r3 > 0).sum(axis=1)
            neg = (r3 < 0).sum(axis=1)
            n = r3.notna().sum(axis=1)
            breadth = ((pos - neg) / n.replace(0, np.nan))
            active = fc.notna() & (fc != 0)
            computable = mkt.notna() & breadth.notna()
            sel = active & computable
            n_active += int(sel.sum())
            agree = sel & (mkt > 0) & (breadth > 0) & (fc > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading = ("Situation recomputed from the coin's and other coins' closes (mean of available coins' daily log moves "
               "summed over 3 bars, breadth = share up minus share down over 3 bars), active bars where it cannot be "
               "computed (first 3 bars of a window) left out; excess return = grid 3-bar return minus the coin's mean "
               "grid 3-bar return over all its windows; t clustered by UTC day (deviations summed per day, G/(G-1) "
               "correction); thirds split by forecast rank (stable sort, np.array_split).")

    main_name = "mean 3-day excess return on grid bars with forecast > 0"
    thr = "confirm: mean > 0 with t >= 2 and top third > bottom third; reject: mean < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"distinct days carrying in-regime cases": 0},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are long bars where the market's 3-day "
                           "move and breadth are both above 0, so the config does not hold the plan's situation."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for i in range(0, len(df) - HORIZON, HORIZON):
                c0, c1 = close[i], close[i + HORIZON]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] > 0:
                    coin_cases.append((r, float(fc[i]), ts.iloc[i].floor("D")))
        if not coin_rets:
            continue
        mu = float(np.mean(coin_rets))
        for r, f, d in coin_cases:
            rows.append({"excess": r - mu, "forecast": f, "day": d})

    cases = pd.DataFrame(rows, columns=["excess", "forecast", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"distinct days carrying in-regime cases": n_days, "in-regime grid cases": n_cases}

    mean = None
    t = None
    if n_cases > 0:
        mean = float(cases["excess"].mean())
        dev = cases["excess"] - mean
        D = dev.groupby(cases["day"]).sum().values
        G = len(D)
        if G > 1:
            var = (G / (G - 1)) * float(np.sum(D ** 2)) / (n_cases ** 2)
            se = np.sqrt(var)
            t = float(mean / se) if se > 0 else None

    diff = None
    sup_pass = None
    if n_cases >= 3:
        order = np.argsort(cases["forecast"].values, kind="mergesort")
        parts = np.array_split(order, 3)
        ex = cases["excess"].values
        bottom = float(np.mean(ex[parts[0]]))
        top = float(np.mean(ex[parts[2]]))
        diff = top - bottom
        sup_pass = bool(diff > 0)

    out = {
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": mean,
                         "statistic": ({"name": "t of the mean, cases of one day summed", "value": t}
                                       if t is not None else None),
                         "threshold": thr},
        "supporting_check": {"name": "top-third minus bottom-third mean excess return (by forecast)",
                             "value": diff, "passed": sup_pass},
        "counts": counts,
        "reading": reading,
    }

    if n_days < MIN_DAYS:
        out["status"] = "not observable"
        out["decided_by"] = f"Only {n_days} distinct days carry in-regime cases, fewer than the plan's minimum of 30."
        return out

    if t is not None and mean is not None and mean > 0 and t >= 2:
        if sup_pass:
            out["status"] = "confirmed"
            out["decided_by"] = "The mean excess return is positive with t >= 2 and the top third beats the bottom third."
        else:
            out["status"] = "inconclusive"
            out["decided_by"] = "t >= 2 but the top third does not beat the bottom third, which the plan calls inconclusive."
    elif t is not None and mean is not None and mean < 0 and t <= -2:
        out["status"] = "rejected"
        out["decided_by"] = "The mean excess return is negative with t <= -2."
    else:
        out["status"] = "inconclusive"
        out["decided_by"] = "The t lies between -2 and 2 (or cannot be computed), which the plan calls inconclusive."
    return out
