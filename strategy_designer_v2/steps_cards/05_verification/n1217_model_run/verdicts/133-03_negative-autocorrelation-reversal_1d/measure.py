import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.acf_reversal.last_history_value"

    # ---------- gather per-coin data, windows kept apart ----------
    frames = []
    for coin, wins in bars.items():
        coin_rets = []
        per_win = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy()
            d["timestamp"] = pd.to_datetime(d["timestamp"], utc=True)
            d = d.sort_values("timestamp").reset_index(drop=True)
            close = d["close"].astype(float)
            d["ret_today"] = close / close.shift(1) - 1.0          # within this window only
            d["ret_next"] = close.shift(-1) / close - 1.0           # within this window only
            d["coin"] = coin
            d["window"] = w
            coin_rets.append(d["ret_next"].dropna().values)
            per_win.append(d)
        if not per_win:
            continue
        allr = np.concatenate(coin_rets) if coin_rets else np.array([])
        mu = float(np.mean(allr)) if allr.size else np.nan        # coin's mean daily return, all windows together
        for d in per_win:
            d["mu"] = mu
            frames.append(d)

    if not frames:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": "mean of forecast/10 x excess next-day return", "value": None,
                             "statistic": None, "threshold": "mean > 0 with t >= 2 (confirm); mean < 0 with t <= -2 (reject)"},
            "supporting_check": None,
            "counts": {"non-zero-forecast bars": 0, "distinct days": 0},
            "decided_by": "No bars in the record.",
            "reading": "none",
        }

    df = pd.concat(frames, ignore_index=True)
    df["forecast"] = pd.to_numeric(df["forecast"], errors="coerce")
    raw = pd.to_numeric(df[RAW], errors="coerce") if RAW in df.columns else pd.Series(np.nan, index=df.index)

    # ---------- 1. situation check ----------
    active = df["forecast"].notna() & (df["forecast"] != 0)
    n_active = int(active.sum())
    # situation: raw weight max(0,-rho) > 0 and the day not flat  <=>  raw value non-zero
    in_situation = raw.notna() & (raw != 0)
    # expected side: against the last day's move (from prices); first bar of a window: from the raw sign
    exp_side = -np.sign(df["ret_today"])
    exp_side = exp_side.where(df["ret_today"].notna(), np.sign(raw))
    on_side = np.sign(df["forecast"]) == exp_side
    agree = active & in_situation & on_side & (exp_side != 0)
    agreement = float(agree.sum() / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.90)

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"non-zero-forecast bars": n_active},
            "decided_by": ("Fewer than 90% of non-zero-forecast bars have a non-zero raw component "
                           "(negative 60-day autocorrelation, non-flat day) with the forecast against the day's move."
                           if n_active > 0 else "The forecast is never non-zero."),
            "reading": "Situation bars are those where the raw component is non-zero; the expected side is opposite the sign of close[t]/close[t-1]-1 within the window (raw sign on a window's first bar).",
        }

    # ---------- 2. criterion ----------
    use = df[active & df["ret_next"].notna() & df["mu"].notna()].copy()
    use["excess"] = use["ret_next"] - use["mu"]
    use["val"] = use["forecast"] / 10.0 * use["excess"]
    use["day"] = use["timestamp"].dt.floor("D")

    n_bars = int(len(use))
    n_days = int(use["day"].nunique())

    mean_val = float(use["val"].mean()) if n_bars else None
    t_val = None
    if n_bars > 0 and n_days > 1:
        dev = (use["val"] - mean_val).groupby(use["day"]).sum().values
        var = (n_days / (n_days - 1.0)) * np.sum(dev ** 2) / (n_bars ** 2)
        se = np.sqrt(var)
        t_val = float(mean_val / se) if se > 0 else None

    # supporting check
    sup_value, sup_passed = None, None
    if n_bars >= 2:
        s = use.assign(absf=use["forecast"].abs(),
                       sx=np.sign(use["forecast"]) * use["excess"])
        s = s.sort_values(["absf", "timestamp", "coin"], ascending=[False, True, True], kind="mergesort")
        half = n_bars // 2
        top = s.iloc[:half]["sx"].mean()
        bot = s.iloc[half:]["sx"].mean()
        sup_value = float(top - bot)
        sup_passed = bool(top > bot)

    counts = {"non-zero-forecast bars": n_bars, "distinct days": n_days}
    threshold = "confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2; else inconclusive"
    main = {
        "name": "mean of forecast/10 x (next-day return - coin mean daily return)",
        "value": mean_val,
        "statistic": {"name": "t of the mean, one day's values summed into one case", "value": t_val} if t_val is not None else None,
        "threshold": threshold,
    }
    support = {"name": "top-half minus bottom-half |forecast| mean of sign(forecast) x excess next-day return",
               "value": sup_value, "passed": sup_passed}

    if n_bars < 300 or n_days < 100:
        status = "not observable"
        decided = "The plan's minimum of 300 non-zero-forecast bars on at least 100 distinct days is not reached."
    elif t_val is None:
        status = "inconclusive"
        decided = "The t of the main mean could not be computed."
    elif mean_val > 0 and t_val >= 2 and sup_passed:
        status = "confirmed"
        decided = "Main mean above 0 with t >= 2 and the top-|forecast| half beats the bottom half."
    elif mean_val < 0 and t_val <= -2:
        status = "rejected"
        decided = "Main mean below 0 with t <= -2."
    elif mean_val > 0 and t_val >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": ("Counted bars are non-zero-forecast bars with a next close in the same window; the main value is the mean over bars "
                    "with its t from deviations summed per UTC day; days are UTC calendar dates; the halves split the sorted |forecast| "
                    "with the extra middle bar in the bottom half; the plan's 'inconclusive' for too few cases is reported as 'not observable' per the workflow."),
    }
