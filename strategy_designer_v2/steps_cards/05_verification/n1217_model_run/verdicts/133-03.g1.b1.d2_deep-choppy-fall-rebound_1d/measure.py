import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.scaled_fall.last_history_value"
    H = 1
    MIN_CASES, MIN_DAYS = 200, 100

    # ---------- 1. Situation check: a down day, long side ----------
    n_active = 0
    n_agree = 0
    case_frames = []

    for coin, wins in bars.items():
        # coin's mean daily return over all windows together (never across windows)
        all_rets = []
        for w, df in wins.items():
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            if len(c) > H:
                r = c[H:] / c[:-H] - 1.0
                all_rets.append(r[np.isfinite(r)])
        all_rets = np.concatenate(all_rets) if all_rets else np.array([])
        coin_mean = float(np.mean(all_rets)) if all_rets.size else np.nan

        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = (pd.to_numeric(df[RAW], errors="coerce")
                   if RAW in df.columns else pd.Series(np.nan, index=df.index))
            prev = close.shift(1)

            # down day: close below the previous close in the same window;
            # on a window's first bar (no previous close), a recorded non-zero raw fall
            down = (close < prev)
            first = prev.isna()
            down = down.where(~first, raw.notna() & (raw.abs() > 0))

            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & down & (fc > 0)).sum())

            # ---------- cases for the criterion ----------
            nxt = close.shift(-H)
            ret = nxt / close - 1.0
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            sel = fc.notna() & (fc > 0) & ret.notna() & np.isfinite(ret) & ts.notna()
            if sel.any() and np.isfinite(coin_mean):
                case_frames.append(pd.DataFrame({
                    "coin": coin,
                    "window": w,
                    "ts": ts[sel].values,
                    "day": ts[sel].dt.floor("D").values,
                    "f": fc[sel].values.astype(float),
                    "x": (ret[sel].values - coin_mean).astype(float),
                }))

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "forecast-weighted mean next-day excess return of bars with forecast > 0"
    threshold = "confirm: > 0 with t >= 2 and supporting check passes; reject: < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None,
                             "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are down days with a long "
                           "(positive) forecast, as the plan's situation (a down day) and outcome (a rise) require"
                           if agreement is not None else
                           "No bar has a non-zero forecast, so the forecast never takes the plan's situation."),
            "reading": "A down day is a close below the previous close in the same window (on a window's first bar, a non-zero recorded raw fall); the regime is not part of this check.",
        }

    reading = ("Cases are bars with forecast > 0 and a next close in the same window; excess = next-day return minus the "
               "coin's mean daily return over all its windows; the t is the weighted mean over a day-clustered standard "
               "error (weighted deviations summed per UTC day, with G/(G-1) correction); the top and bottom thirds are the "
               "first and last floor(n/3) cases ranked by forecast (ties broken by coin, time), compared on unweighted mean excess.")

    if case_frames:
        cases = pd.concat(case_frames, ignore_index=True)
    else:
        cases = pd.DataFrame(columns=["coin", "window", "ts", "day", "f", "x"])

    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    value = None
    tstat = None
    if n_cases > 0:
        f = cases["f"].to_numpy(float)
        x = cases["x"].to_numpy(float)
        W = f.sum()
        value = float((f * x).sum() / W)
        dev = f * (x - value)
        per_day = pd.Series(dev).groupby(cases["day"].values).sum().to_numpy(float)
        G = len(per_day)
        if G > 1:
            se = np.sqrt((per_day ** 2).sum() * G / (G - 1)) / W
            tstat = float(value / se) if se > 0 else None

    # supporting check
    sup_val, sup_pass = None, None
    if n_cases >= 3:
        srt = cases.sort_values(["f", "coin", "ts"], kind="mergesort").reset_index(drop=True)
        k = n_cases // 3
        top = srt["x"].iloc[-k:].mean()
        bot = srt["x"].iloc[:k].mean()
        sup_val = float(top - bot)
        sup_pass = bool(top > bot)

    main = {"name": main_name, "value": value,
            "statistic": ({"name": "t (cases of one day summed as one)", "value": tstat}
                          if tstat is not None else None),
            "threshold": threshold}
    support = {"name": "mean excess return, top third of forecast minus bottom third",
               "value": sup_val, "passed": sup_pass}
    sc = {"agreement": agreement, "passed": True}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"The plan's minimum of at least {MIN_CASES} cases on at least {MIN_DAYS} distinct days is not "
                   f"reached ({n_cases} cases on {n_days} days).")
    elif tstat is None or value is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif value > 0 and tstat >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The forecast-weighted mean excess return is above 0 with t >= 2 and the top third beats the bottom third."
        else:
            status = "inconclusive"
            decided = "The main measure meets the confirm rule (above 0, t >= 2) but the supporting check fails."
    elif value < 0 and tstat <= -2:
        status = "rejected"
        decided = "The forecast-weighted mean excess return is below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (or its sign disagrees with the mean), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
