import numpy as np
import pandas as pd

COMP = "debug_info.components.scaled_fall"


def _cluster_t(values, days):
    """Mean and t of the mean, with the cases of one day summed together (clustered by day)."""
    v = np.asarray(values, dtype=float)
    n = len(v)
    if n < 2:
        return (float(np.mean(v)) if n else None), None
    m = float(np.mean(v))
    dev = pd.Series(v - m).groupby(np.asarray(days)).sum().values
    g = len(dev)
    if g < 2:
        return m, None
    se = np.sqrt(np.sum(dev ** 2) * g / (g - 1.0)) / n
    if not np.isfinite(se) or se == 0:
        return m, None
    return m, float(m / se)


def measure(bars):
    # ---------- collect per-bar rows, returns kept inside each window ----------
    frames = []
    for coin, wins in bars.items():
        for win, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy().reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            out = pd.DataFrame({
                "coin": coin,
                "window": win,
                "day": pd.to_datetime(d["timestamp"], utc=True).dt.floor("D"),
                "forecast": pd.to_numeric(d["forecast"], errors="coerce"),
                "pos": pd.to_numeric(d["postRebalance_current_allocation"], errors="coerce"),
                "ret_prev": close / close.shift(1) - 1.0,   # the day's own return (situation)
                "ret_next": close.shift(-1) / close - 1.0,  # next-day return, same window only
            })
            lhv = COMP + ".last_history_value"
            ppv = COMP + ".post_pipeline_value"
            out["raw"] = pd.to_numeric(d[lhv], errors="coerce") if lhv in d.columns else np.nan
            out["ppv"] = pd.to_numeric(d[ppv], errors="coerce") if ppv in d.columns else np.nan
            frames.append(out)

    if not frames:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": None, "supporting_check": None,
            "counts": {"coin-days with a position": 0, "distinct days": 0},
            "decided_by": "The record holds no bars.",
            "reading": "none",
        }
    allb = pd.concat(frames, ignore_index=True)

    # ---------- 1. situation check: a down day, long side ----------
    active = allb[allb["forecast"].notna() & (allb["forecast"] != 0)]
    # A fall: raw component > 0 (max(0, -r/s60)); where not recorded, recompute from prices (r[t] < 0).
    fall = np.where(active["raw"].notna(), active["raw"] > 0, active["ret_prev"] < 0)
    on_side = (active["forecast"] > 0).values
    n_active = len(active)
    agreement = float(np.mean(fall & on_side)) if n_active else None
    passed = bool(agreement is not None and agreement >= 0.90)
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None, "supporting_check": None, "counts": None,
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are down days with a long forecast "
                           "(or no bar has a forecast), so the config does not do what the Fidelity's situation and side say."),
            "reading": "A down day is a raw component value above 0 (or, where it is not recorded, a close below the previous close in the same window); the regime is not part of this check.",
        }

    # ---------- 2. criterion ----------
    # coin's mean daily return over all its windows together
    coin_mean = allb.dropna(subset=["ret_next"]).groupby("coin")["ret_next"].mean()
    allb["excess"] = allb["ret_next"] - allb["coin"].map(coin_mean)

    held = allb[(allb["pos"] > 0) & allb["excess"].notna()].copy()
    held["gain"] = held["pos"] * held["excess"]
    n_cases = int(len(held))
    n_days = int(held["day"].nunique())
    counts = {"coin-days with a position": n_cases, "distinct days": n_days}

    mean_gain, t_gain = _cluster_t(held["gain"].values, held["day"].values) if n_cases else (None, None)

    # supporting check
    sup = held[held["ppv"].notna()]
    sup_value, sup_pass = None, False
    if len(sup) > 0:
        med = float(sup["ppv"].median())
        upper = sup[sup["ppv"] > med]["excess"]
        lower = sup[sup["ppv"] <= med]["excess"]
        if len(upper) > 0 and len(lower) > 0:
            sup_value = float(upper.mean() - lower.mean())
            sup_pass = bool(sup_value > 0)

    main = {
        "name": "mean of position x (next-day return - coin's mean daily return) on long bars",
        "value": mean_gain,
        "statistic": {"name": "t of the mean, cases of one day summed together", "value": t_gain} if t_gain is not None else None,
        "threshold": "confirm: positive with t >= 2 and supporting check passes; reject: negative with t <= -2",
    }
    supporting = {
        "name": "upper minus lower half (median of post_pipeline_value) mean next-day excess return",
        "value": sup_value,
        "passed": sup_pass,
    }
    reading = ("Bars with a position are bars with postRebalance_current_allocation > 0 and a next close in the same "
               "window, whatever their regime; the t clusters deviations by UTC day; the upper half is "
               "post_pipeline_value strictly above the median and the lower half at or below it; the coin's mean "
               "daily return is over every bar of all its windows.")

    if n_cases < 200 or n_days < 100:
        status = "not observable"
        decided = (f"The minimum count is not reached: {n_cases} coin-days with a position (need 200) on "
                   f"{n_days} distinct days (need 100).")
    elif t_gain is None:
        status = "inconclusive"
        decided = "The t of the main measure cannot be computed, so neither the confirm nor the reject rule is met."
    elif mean_gain > 0 and t_gain >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The main measure is positive with t >= 2 and the supporting check passes."
        else:
            status = "inconclusive"
            decided = "The main measure is positive with t >= 2 but the supporting check fails."
    elif mean_gain < 0 and t_gain <= -2:
        status = "rejected"
        decided = "The main measure is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t of the main measure lies between -2 and +2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
