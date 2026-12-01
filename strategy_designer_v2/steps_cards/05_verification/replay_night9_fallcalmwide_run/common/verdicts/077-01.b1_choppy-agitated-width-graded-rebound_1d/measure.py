import numpy as np
import pandas as pd


def measure(bars):
    def _ts(s):
        if np.issubdtype(s.dtype, np.number):
            v = float(np.nanmax(s.values)) if len(s) else 0.0
            unit = "ms" if v > 1e11 else "s"
            return pd.to_datetime(s, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    # ---------- gather per coin / window ----------
    rows = []
    coin_rets = {}
    sit_total = 0
    sit_agree = 0
    active_total = 0
    active_uncomputable = 0
    for coin, wins in bars.items():
        all_r = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy()
            d["timestamp"] = _ts(d["timestamp"])
            d = d.sort_values("timestamp").reset_index(drop=True)
            high = pd.to_numeric(d["high"], errors="coerce")
            low = pd.to_numeric(d["low"], errors="coerce")
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)

            # situation recomputed from prices (detector components are not recorded)
            rng = high - low
            mean_rng = rng.rolling(30, min_periods=30).mean()  # current bar included (exclude_current 0)
            range_mult = rng / mean_rng.replace(0, np.nan)
            close_loc = (close - low) / rng.replace(0, np.nan)
            sit = (range_mult >= 1.0) & (close_loc < 0.5)
            computable = range_mult.notna() & close_loc.notna()

            active = fc != 0
            active_total += int(active.sum())
            act_c = active & computable
            active_uncomputable += int((active & ~computable).sum())
            sit_total += int(act_c.sum())
            sit_agree += int((act_c & sit & (fc > 0)).sum())

            # next-day return inside the window
            nxt = close.shift(-1) / close - 1.0
            all_r.append(nxt.dropna().values)
            for i in range(len(d)):
                if fc.iloc[i] > 0 and pd.notna(nxt.iloc[i]):
                    rows.append((coin, d["timestamp"].iloc[i].floor("D"),
                                 float(fc.iloc[i]), float(nxt.iloc[i])))
        coin_rets[coin] = np.concatenate(all_r) if all_r else np.array([])

    agreement = (sit_agree / sit_total) if sit_total > 0 else None
    passed = agreement is not None and agreement >= 0.9

    reading = ("Situation recomputed from prices as (high-low) / mean of the last 30 bars' (high-low) including the current bar >= 1 "
               "and (close-low)/(high-low) < 0.5, long side, over active bars where these can be computed inside the window "
               f"({active_uncomputable} active bars in the first 29 bars of a window left out); cases are all bars with forecast > 0 "
               "and a next close in the same window, the coin's mean daily return is over all its next-day returns in all windows, "
               "the day-clustered t sums per-day deviations from the mean with a D/(D-1) correction, the upper half is forecast "
               "> median and the lower half forecast <= median, and too few cases give 'not observable' as the workflow requires.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"cases": len(rows), "distinct days": None, "active bars": active_total},
            "decided_by": ("Fewer than 90 % of the active bars are wide (range >= 30-day mean range), lower-half-close days "
                           "with a long forecast, as the plan's Fidelity situation requires."
                           if agreement is not None else
                           "No active bar on which the plan's situation could be computed."),
            "reading": reading,
        }

    # ---------- main measure ----------
    cases = pd.DataFrame(rows, columns=["coin", "day", "forecast", "ret"])
    mu = {c: (float(np.mean(v)) if len(v) else np.nan) for c, v in coin_rets.items()}
    if len(cases):
        cases["excess"] = cases["ret"] - cases["coin"].map(mu)
        cases = cases.dropna(subset=["excess"])
    n = len(cases)
    n_days = int(cases["day"].nunique()) if n else 0

    mean_ex = float(cases["excess"].mean()) if n else None
    t = None
    if n >= 2 and n_days >= 2:
        dev = cases["excess"] - mean_ex
        s = dev.groupby(cases["day"]).sum().values
        var = (n_days / (n_days - 1.0)) * float(np.sum(s ** 2)) / (n ** 2)
        se = np.sqrt(var)
        t = float(mean_ex / se) if se > 0 else None

    # ---------- supporting check ----------
    sup_val = None
    sup_pass = None
    if n >= 2:
        med = float(cases["forecast"].median())
        up = cases.loc[cases["forecast"] > med, "excess"]
        lo = cases.loc[cases["forecast"] <= med, "excess"]
        if len(up) and len(lo):
            sup_val = float(up.mean() - lo.mean())
            sup_pass = bool(sup_val > 0)

    counts = {"cases": int(n), "distinct days": n_days}
    main = {
        "name": "mean excess next-day return (return minus coin's mean daily return) on forecast > 0 bars",
        "value": mean_ex,
        "statistic": {"name": "t with same-day cases summed", "value": t} if t is not None else None,
        "threshold": "confirm: mean > 0 with t >= 2 and upper-minus-lower half > 0; reject: mean < 0 with t <= -2",
    }
    support = {"name": "upper-half minus lower-half mean excess return (split at median forecast)",
               "value": sup_val, "passed": sup_pass}

    if n < 100 or n_days < 50:
        status = "not observable"
        decided = f"The plan's minimum of 100 cases on 50 distinct days is not reached ({n} cases on {n_days} days)."
    elif t is None:
        status = "inconclusive"
        decided = "The t-statistic could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_ex > 0 and t >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The mean excess return is positive with t >= 2 and the upper half beats the lower half."
        else:
            status = "inconclusive"
            decided = "A confirming t (>= 2) with a failed supporting check (upper half minus lower half not above 0)."
    elif mean_ex < 0 and t <= -2:
        status = "rejected"
        decided = "The mean excess return is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, so neither the confirm nor the reject rule is met."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
