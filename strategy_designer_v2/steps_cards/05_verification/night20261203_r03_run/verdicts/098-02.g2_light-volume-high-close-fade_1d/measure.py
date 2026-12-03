import numpy as np
import pandas as pd


def measure(bars):
    H = 2
    LOC_COL = "debug_info.components.near_high.last_history_value"
    VOL_COL = "debug_info.components.light_volume.last_history_value"

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            high = df["high"].astype(float)
            low = df["low"].astype(float)
            close = df["close"].astype(float)
            vol = df["volume"].astype(float)
            rng = (high - low).replace(0, np.nan)
            loc_px = (close - low) / rng
            prior_mean = vol.shift(1).rolling(20, min_periods=20).mean()
            volr_px = vol / prior_mean.replace(0, np.nan)

            if LOC_COL in df.columns:
                loc = pd.to_numeric(df[LOC_COL], errors="coerce").where(
                    lambda s: s.notna(), loc_px)
            else:
                loc = loc_px
            if VOL_COL in df.columns:
                logv = pd.to_numeric(df[VOL_COL], errors="coerce")
                volr = np.exp(logv).where(logv.notna(), volr_px)
            else:
                volr = volr_px

            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            active = fc != 0
            situ = (loc >= 0.75 - 1e-9) & (volr < 1.0)
            agree = active & situ.fillna(False) & (fc < 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean short-direction 2-bar excess over the coin's mean 2-bar return"
    threshold = "confirm: mean > 0 with t >= 2 on >= 30 cases and gradient check passes; reject: mean < 0 with t <= -2 on >= 30 cases"
    reading = ("Cases are grid bars (positions 0,2,4,... of each window) with forecast < 0 and a close 2 bars later in the same window; "
               "the coin's mean 2-bar return is taken on the same non-overlapping grid over all its windows; the t sums the cases' "
               "deviations per UTC day (with a D/(D-1) correction); the stronger half is |forecast| strictly above the median, the "
               "weaker half at or below it; the 30-case minimum not reached gives 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on short side": n_agree},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars where the close location is at least 0.75 "
                           "and the volume ratio is below 1, as the Fidelity's situation requires."
                           if n_active > 0 else "No bar has a non-zero forecast, so the situation cannot be matched."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    cases = []  # (coin, day, ret, fc)
    coin_mean = {}
    for coin, wins in bars.items():
        all_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] != 0):
                    continue
                r = close[i + H] / close[i] - 1.0
                all_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] < 0:
                    coin_cases.append((coin, ts.iloc[i].strftime("%Y-%m-%d"), r, float(fc[i])))
        if all_rets:
            coin_mean[coin] = float(np.mean(all_rets))
        cases.extend(coin_cases)

    xs = np.array([-(c[2] - coin_mean[c[0]]) for c in cases], dtype=float)
    days = [c[1] for c in cases]
    absf = np.array([abs(c[3]) for c in cases], dtype=float)
    n_cases = int(len(xs))
    n_days = int(len(set(days)))

    mean_x = float(xs.mean()) if n_cases > 0 else None
    t_val = None
    if n_cases > 1 and n_days > 1:
        dev = pd.Series(xs - mean_x).groupby(pd.Series(days)).sum().values
        var_mean = (np.sum(dev ** 2) / n_cases ** 2) * (n_days / (n_days - 1))
        if var_mean > 0:
            t_val = float(mean_x / np.sqrt(var_mean))

    sup_val = None
    sup_pass = None
    if n_cases > 1:
        med = float(np.median(absf))
        strong = xs[absf > med]
        weak = xs[absf <= med]
        if len(strong) > 0 and len(weak) > 0:
            sup_val = float(strong.mean() - weak.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    counts = {"cases on the grid": n_cases, "days": n_days}

    if n_cases < 30:
        status = "not observable"
        decided = f"Fewer than 30 cases on the grid in total ({n_cases}), the plan's minimum count."
    elif t_val is not None and mean_x > 0 and t_val >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The mean short-direction excess is above 0 with t >= 2 on at least 30 cases, and the stronger half beats the weaker half."
        else:
            status = "inconclusive"
            decided = "A t >= 2 whose gradient check fails (stronger half not above the weaker half) is inconclusive."
    elif t_val is not None and mean_x < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean short-direction excess is below 0 with t <= -2 on at least 30 cases: price rose more than usual after these closes."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (or cannot be computed), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": mean_x,
                         "statistic": ({"name": "t of the mean, cases of one day summed", "value": t_val}
                                       if t_val is not None else None),
                         "threshold": threshold},
        "supporting_check": {"name": "excess of stronger |forecast| half minus weaker half", "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
