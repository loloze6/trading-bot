import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.market_fall.last_history_value"
    MIN_DAYS = 100

    # ---------- 1. Does the test match its plan? ----------
    # Situation: a market down day (the raw market move < 0). Side: long (forecast > 0).
    n_active = 0
    n_agree = 0
    cases = []
    for coin in sorted(bars.keys()):
        wins = bars[coin]
        # The coin's mean daily return over all its windows, pooled.
        all_rets = []
        prepared = {}
        for w in sorted(wins.keys(), key=lambda s: (len(s), s)):
            df = wins[w].copy()
            if "timestamp" in df.columns:
                df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            nxt = close.shift(-1) / close - 1.0
            df["_ret1"] = nxt
            all_rets.append(nxt.dropna().values)
            prepared[w] = df
        all_rets = np.concatenate(all_rets) if all_rets else np.array([])
        coin_mean = float(np.mean(all_rets)) if all_rets.size else np.nan

        for w, df in prepared.items():
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            if "market_return" in df.columns:
                raw = raw.fillna(pd.to_numeric(df["market_return"], errors="coerce"))
            active = fc.notna() & (fc != 0)
            situation = raw < 0
            agree = active & situation & (fc > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

            sel = fc.notna() & (fc > 0) & df["_ret1"].notna()
            if sel.any() and np.isfinite(coin_mean):
                ts = pd.to_datetime(df.loc[sel, "timestamp"], utc=True)
                for t, f, r in zip(ts, fc[sel].values, df.loc[sel, "_ret1"].values):
                    cases.append((t.normalize(), coin, float(f), float(r) - coin_mean))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "forecast-weighted mean next-day excess return (close[t+1]/close[t]-1 minus coin mean daily return), forecast > 0"
    threshold = "confirm: > 0 with t >= 2 (by day) and top-minus-bottom-third > 0; reject: < 0 with t <= -2 (by day)"
    reading = ("The situation check counts an active bar as agreeing when the raw market move (last_history_value, "
               "else market_return) is below 0 and the forecast is positive; the t clusters forecast-weighted deviations "
               "from the weighted mean summed per UTC day; the thirds are the n//3 cases with the highest and lowest "
               "forecast, compared by their plain mean excess return; the plan's 'fewer than 100 distinct days' is "
               "applied as the minimum count giving 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"distinct days with forecast > 0": None, "active bars": n_active},
            "decided_by": ("Fewer than 90% of the active bars are market down days with a long forecast, "
                           "so the config does not trade the plan's situation on its side."),
            "reading": reading,
        }

    # ---------- 2. The criterion ----------
    cdf = pd.DataFrame(cases, columns=["day", "coin", "f", "x"])
    n_cases = int(len(cdf))
    n_days = int(cdf["day"].nunique()) if n_cases else 0
    counts = {"distinct days with forecast > 0": n_days, "cases": n_cases}

    value = None
    tstat = None
    if n_cases > 0 and cdf["f"].sum() > 0:
        W = float(cdf["f"].sum())
        value = float((cdf["f"] * cdf["x"]).sum() / W)
        cdf["d"] = cdf["f"] * (cdf["x"] - value)
        per_day = cdf.groupby("day")["d"].sum().values
        G = len(per_day)
        if G > 1:
            var = (G / (G - 1.0)) * float(np.sum(per_day ** 2)) / (W ** 2)
            se = np.sqrt(var)
            tstat = float(value / se) if se > 0 else None

    sup_val = None
    sup_pass = None
    if n_cases >= 3:
        s = cdf.sort_values(["f", "day", "coin"], kind="mergesort").reset_index(drop=True)
        k = n_cases // 3
        bottom = s.iloc[:k]["x"].mean()
        top = s.iloc[n_cases - k:]["x"].mean()
        sup_val = float(top - bottom)
        sup_pass = bool(sup_val > 0)

    main = {"name": main_name, "value": value,
            "statistic": ({"name": "t of the weighted mean, cases summed per day", "value": tstat}
                          if tstat is not None else None),
            "threshold": threshold}
    support = {"name": "mean excess return, top third by forecast minus bottom third",
               "value": sup_val, "passed": sup_pass}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} distinct days with forecast > 0, fewer than the plan's minimum of 100."
    elif value is None or tstat is None:
        status = "inconclusive"
        decided = "The t by day could not be computed, so neither the confirm nor the reject rule is met."
    elif value > 0 and tstat >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The weighted mean excess return is above 0 with t >= 2 by day and the top third beats the bottom third."
        else:
            status = "inconclusive"
            decided = "A confirming t, but the top-minus-bottom-third difference is not above 0, which the plan calls inconclusive."
    elif value < 0 and tstat <= -2:
        status = "rejected"
        decided = "The weighted mean excess return is below 0 with t <= -2 by day."
    else:
        status = "inconclusive"
        decided = "The t by day lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
