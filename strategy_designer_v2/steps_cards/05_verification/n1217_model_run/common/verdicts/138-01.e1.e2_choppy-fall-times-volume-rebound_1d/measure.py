import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    RAW = "debug_info.components.fall_x_volume.last_history_value"
    MIN_CASES, MIN_DAYS, MIN_TERC = 100, 60, 30

    # ---------- gather per-bar data, window by window (never joined) ----------
    frames = []
    coin_rets = {}
    for coin in sorted(bars.keys()):
        allr = []
        for win in sorted(bars[coin].keys(), key=lambda w: int(str(w).lstrip("w")) if str(w).lstrip("w").isdigit() else str(w)):
            df = bars[coin][win]
            if df is None or len(df) == 0:
                continue
            d = pd.DataFrame()
            d["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float)
            d["close"] = close.values
            d["forecast"] = pd.to_numeric(df["forecast"], errors="coerce").astype(float).values
            if RAW in df.columns:
                d["raw"] = pd.to_numeric(df[RAW], errors="coerce").astype(float).values
            else:
                d["raw"] = np.nan
            d["regime_trend"] = df["regime_trend"].astype(str).values if "regime_trend" in df.columns else "unknown"
            c = d["close"]
            d["day_ret"] = (c / c.shift(1) - 1.0).values          # this bar's own return, inside the window
            d["next_ret"] = (c.shift(-1) / c - 1.0).values         # 1-bar horizon: every bar is the grid
            d["coin"] = coin
            d["window"] = str(win)
            frames.append(d)
            allr.append(d["next_ret"].dropna().values)
        if allr:
            r = np.concatenate(allr)
            coin_rets[coin] = float(np.mean(r)) if len(r) else np.nan

    if not frames:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": "mean of forecast x next-day excess return, choppy bars with forecast>0",
                             "value": None, "statistic": None, "threshold": "t >= 2 to confirm (with tercile difference > 0), t <= -2 to reject"},
            "supporting_check": None,
            "counts": {"forecast>0 cases": 0, "distinct days": 0, "top tercile cases": 0,
                       "middle tercile cases": 0, "bottom tercile cases": 0},
            "decided_by": "No bars in the record, so the minimum of 100 forecast>0 cases on 60 days is not reached.",
            "reading": "none",
        }

    allb = pd.concat(frames, ignore_index=True)

    # ---------- situation check: a down day (raw value < 0), long side ----------
    active = allb[allb["forecast"].notna() & (allb["forecast"] != 0)]
    n_active = len(active)
    if n_active > 0:
        raw = active["raw"]
        down = np.where(raw.notna(), raw < 0, active["day_ret"] < 0)
        ok = down & (active["forecast"].values > 0)
        agreement = float(np.mean(ok))
    else:
        agreement = None
    passed_sit = True if agreement is None else bool(agreement >= 0.90)

    reading = ("The down day is read from the sign of the component's raw value (the close-to-close return where it is "
               "missing) with the expected side long, regime ignored in the check; cases are choppy-regime bars "
               "(regime_trend == 'choppy') with forecast > 0 and a next close in the same window, the excess return "
               "subtracts the coin's mean next-day return over all its windows, the day-clustered t sums each day's "
               "deviations, terciles are three equal-count groups ranked by forecast (ties by coin and time), and the "
               "supporting check passes when the top-minus-bottom difference is above 0 (its Welch t reported); "
               "unreached minimum counts give 'not observable'.")

    if not passed_sit:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": "mean of forecast x next-day excess return, choppy bars with forecast>0",
                             "value": None, "statistic": None,
                             "threshold": "t >= 2 to confirm (with tercile difference > 0), t <= -2 to reject"},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": (f"Only {agreement:.1%} of the bars with a non-zero forecast are down days held long, "
                           "below the 90 % the plan's situation (a down day, bought for a rebound) requires."),
            "reading": reading,
        }

    # ---------- cases ----------
    cases = allb[(allb["regime_trend"] == "choppy") & (allb["forecast"] > 0) & allb["next_ret"].notna()].copy()
    cases["coin_mean"] = cases["coin"].map(coin_rets)
    cases = cases[cases["coin_mean"].notna()]
    cases["excess"] = cases["next_ret"] - cases["coin_mean"]
    cases["x"] = cases["forecast"] * cases["excess"]
    cases["day"] = cases["timestamp"].dt.floor("D")

    n = len(cases)
    n_days = int(cases["day"].nunique()) if n else 0

    # terciles
    if n > 0:
        cs = cases.sort_values(["forecast", "coin", "timestamp"], kind="mergesort").reset_index(drop=True)
        idx = np.arange(n)
        terc = np.minimum((idx * 3) // n, 2)
        cs["terc"] = terc
        bot = cs.loc[cs["terc"] == 0, "excess"].values
        mid = cs.loc[cs["terc"] == 1, "excess"].values
        top = cs.loc[cs["terc"] == 2, "excess"].values
    else:
        bot = mid = top = np.array([])

    counts = {"forecast>0 cases": int(n), "distinct days": n_days,
              "top tercile cases": int(len(top)), "middle tercile cases": int(len(mid)),
              "bottom tercile cases": int(len(bot))}

    # main measure with day-clustered t
    value, tval = None, None
    if n > 0:
        x = cases["x"].values
        mean = float(np.mean(x))
        value = mean
        dev = pd.Series(x - mean).groupby(cases["day"].values).sum().values
        G = len(dev)
        if G > 1:
            var_mean = float(np.sum(dev ** 2)) / (n ** 2) * G / (G - 1)
            if var_mean > 0:
                tval = float(mean / np.sqrt(var_mean))

    # supporting check
    diff, welch_t, sup_pass = None, None, None
    if len(top) >= 2 and len(bot) >= 2:
        diff = float(np.mean(top) - np.mean(bot))
        res = stats.ttest_ind(top, bot, equal_var=False)
        welch_t = float(res.statistic) if np.isfinite(res.statistic) else None
        sup_pass = bool(diff > 0)

    main = {"name": "mean of forecast x next-day excess return, choppy bars with forecast>0",
            "value": value,
            "statistic": {"name": "t by day (cases of a day summed)", "value": tval} if tval is not None else None,
            "threshold": "t >= 2 with a positive mean to confirm (and tercile difference > 0); t <= -2 with a negative mean to reject"}
    support = {"name": "top minus bottom tercile mean next-day excess return (Welch t "
                       + (f"{welch_t:.2f}" if welch_t is not None else "n/a") + ")",
               "value": diff, "passed": sup_pass}

    # ---------- decision ----------
    short = []
    if n < MIN_CASES:
        short.append(f"{n} forecast>0 cases (< {MIN_CASES})")
    if n_days < MIN_DAYS:
        short.append(f"{n_days} distinct days (< {MIN_DAYS})")
    for name, arr in (("top", top), ("middle", mid), ("bottom", bot)):
        if len(arr) < MIN_TERC:
            short.append(f"{len(arr)} cases in the {name} tercile (< {MIN_TERC})")
    if short:
        status = "not observable"
        decided = "Minimum counts not reached: " + "; ".join(short) + "."
    elif tval is None or value is None:
        status = "inconclusive"
        decided = "The day-clustered t could not be computed, so neither the confirm nor the reject rule is met."
    elif value > 0 and tval >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The main measure is positive with t >= 2 and the top-minus-bottom tercile difference is above 0."
        else:
            status = "inconclusive"
            decided = "The main measure has t >= 2 but the top-minus-bottom tercile difference is not above 0."
    elif value < 0 and tval <= -2:
        status = "rejected"
        decided = "The main measure is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The main measure's t lies between -2 and 2 (or its sign disagrees with its t side), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
