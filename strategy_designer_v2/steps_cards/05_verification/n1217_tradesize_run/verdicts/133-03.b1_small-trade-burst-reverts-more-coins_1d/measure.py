import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.small_burst_reversal.last_history_value"
    H = 2
    MIN_CASES = 100
    MIN_DAYS = 60

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            opn = pd.to_numeric(d["open"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)
            # The day's move: close over the previous close in the same window.
            # On a window's first bar there is no previous close, so use close over open.
            ret = close / close.shift(1) - 1.0
            ret.iloc[0] = close.iloc[0] / opn.iloc[0] - 1.0
            # The situation: both gates hold, so the raw component is not zero.
            situation = raw.notna() & (raw != 0)
            # The expected side: against the day's move.
            exp_side = -np.sign(ret)
            active = fc != 0
            agree = active & situation & (np.sign(fc) == exp_side) & (exp_side != 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "mean signed excess 2-bar return of non-zero-forecast bars (grid), before costs"
    thr_words = "confirm: mean > 0 with t >= 2 and upper-minus-lower > 0; reject: mean < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr_words},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are bars where the raw component "
                           "is non-zero (count above its norm and size below its norm) with the forecast signed "
                           "against the day's move." if n_active > 0 else
                           "The forecast is never non-zero, so the test cannot show the plan's situation."),
            "reading": "The situation is read as a non-zero raw component value and the side as minus the sign of the day's close-to-close return (close over open on a window's first bar).",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_grid_rets.append(r)
                f = fc[i]
                if np.isfinite(f) and f != 0:
                    coin_cases.append((r, f, ts.iloc[i].floor("D"), str(coin), str(w), i))
        if not coin_grid_rets:
            continue
        mu = float(np.mean(coin_grid_rets))
        for r, f, day, c, w, i in coin_cases:
            rows.append({"x": (r - mu) * np.sign(f), "absf": abs(f), "day": day,
                         "coin": c, "win": w, "pos": i})

    cases = pd.DataFrame(rows, columns=["x", "absf", "day", "coin", "win", "pos"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    mean_x = float(cases["x"].mean()) if n_cases else None
    t_val = None
    if n_cases >= 2:
        dev = cases["x"] - mean_x
        D = dev.groupby(cases["day"]).sum()
        G = len(D)
        if G >= 2:
            var = float((D ** 2).sum()) * G / (G - 1) / (n_cases ** 2)
            if var > 0:
                t_val = float(mean_x / np.sqrt(var))

    diff = None
    if n_cases >= 2:
        srt = cases.sort_values(["absf", "day", "coin", "win", "pos"], kind="mergesort").reset_index(drop=True)
        half = n_cases // 2
        lower = srt.iloc[:half]["x"]
        upper = srt.iloc[half:]["x"]
        if len(lower) > 0 and len(upper) > 0:
            diff = float(upper.mean() - lower.mean())
    sup_pass = None if diff is None else bool(diff > 0)

    reading = ("The day's move is the close-to-close return (close over open on a window's first bar), "
               "the t sums the cases' deviations per UTC day with a G/(G-1) correction, and the median split "
               "ranks cases by |forecast| (ties broken by day, coin, window, bar) and puts the smaller half "
               "(floor of n/2) below and the rest above.")

    stat = {"name": "t of the mean, cases of one day summed", "value": t_val} if t_val is not None else None
    main = {"name": main_name, "value": mean_x, "statistic": stat, "threshold": thr_words}
    sup = {"name": "upper-half minus lower-half mean signed excess return (split at median |forecast|)",
           "value": diff, "passed": sup_pass}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"The plan's minimum of 100 cases and 60 distinct days is not reached "
                   f"({n_cases} cases, {n_days} days).")
    elif t_val is None or mean_x is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_x > 0 and t_val >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The mean signed excess return is above 0 with t >= 2 and the upper-minus-lower difference is above 0."
        else:
            status = "inconclusive"
            decided = "A t >= 2 whose supporting check (upper-minus-lower above 0) fails is inconclusive."
    elif mean_x < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean signed excess return is below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (or its sign disagrees with the mean), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
