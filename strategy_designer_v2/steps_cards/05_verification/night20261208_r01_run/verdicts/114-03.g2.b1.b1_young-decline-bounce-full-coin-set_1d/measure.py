import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    RAW = "debug_info.components.young_fall_rise.last_history_value"
    EPS = 1e-12

    # ---------- 1. Situation check: forecast vs the Fidelity's situation and side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce").to_numpy(dtype=float)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            raw = (pd.to_numeric(d[RAW], errors="coerce").to_numpy(dtype=float)
                   if RAW in d.columns else np.full(len(d), np.nan))
            for t in range(len(d)):
                f = fc[t]
                if not np.isfinite(f) or f == 0:
                    continue
                n_active += 1
                r = raw[t]
                if not np.isfinite(r) or abs(r) <= EPS:
                    continue
                # the idea: a larger 10-day rise -> a larger later rise, so long after a rise, short after a fall
                if np.sign(f) != np.sign(r):
                    continue
                # where the 10-day return can be read inside the window, the raw value must carry its sign
                if t >= H and np.isfinite(close[t]) and np.isfinite(close[t - H]) and close[t - H] > 0:
                    ret10 = close[t] / close[t - H] - 1.0
                    if abs(ret10) > EPS and np.sign(ret10) != np.sign(r):
                        continue
                n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9) if n_active > 0 else True

    main_name = "mean of forecast/10 x (10-bar forward return - coin's mean 10-bar return), falling-regime grid cases"
    threshold = "confirm: mean > 0 with t >= 2.0 and supporting check passing; reject: mean < 0 with t <= -2.0"
    reading_check = ("Situation check: an active bar agrees when the recorded raw component value has the forecast's sign "
                     "and, where the 10-bar return is readable inside the window, the 10-bar return's sign (the falling "
                     "state itself is the regime, checked by code)")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"independent cases (grid cells)": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast have the sign of the 10-day rise "
                           "weighted by the falling state's youth, as the Fidelity's comparison requires."),
            "reading": reading_check + ".",
        }

    # ---------- 2. Coin's mean 10-bar return over all its windows (non-overlapping grid) ----------
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for t in range(0, len(close) - H, H):
                a, b = close[t], close[t + H]
                if np.isfinite(a) and np.isfinite(b) and a > 0:
                    rets.append(b / a - 1.0)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------- 3. Cases ----------
    vals, dirs, absf, days = [], [], [], []
    for coin, wins in bars.items():
        mu = coin_mean.get(coin, np.nan)
        if not np.isfinite(mu):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").to_numpy(dtype=float)
            reg = d["regime_trend"].astype(str).to_numpy()
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            for t in range(0, len(d), H):
                if t + H >= len(d):
                    continue
                f = fc[t]
                if not np.isfinite(f) or f == 0 or reg[t] != "falling":
                    continue
                a, b = close[t], close[t + H]
                if not (np.isfinite(a) and np.isfinite(b) and a > 0):
                    continue
                if pd.isna(ts.iloc[t]):
                    continue
                ex = b / a - 1.0 - mu
                vals.append(f / 10.0 * ex)
                dirs.append(np.sign(f) * ex)
                absf.append(abs(f))
                days.append(ts.iloc[t].strftime("%Y-%m-%d"))

    n = len(vals)
    n_days = len(set(days))
    counts = {"independent cases (grid cells)": int(n), "distinct days": int(n_days)}

    mean = float(np.mean(vals)) if n > 0 else None
    tstat = None
    if n > 1:
        x = np.asarray(vals, dtype=float)
        dev = pd.Series(x - x.mean()).groupby(pd.Series(days)).sum().to_numpy()
        D = len(dev)
        if D > 1:
            var = (dev ** 2).sum() / (n ** 2) * D / (D - 1)
            if var > 0:
                tstat = float(x.mean() / np.sqrt(var))

    sup_val, sup_pass = None, None
    k = n // 3
    if k >= 1:
        order = np.argsort(np.asarray(absf), kind="mergesort")
        dv = np.asarray(dirs, dtype=float)
        sup_val = float(dv[order[-k:]].mean() - dv[order[:k]].mean())
        sup_pass = bool(sup_val > 0)

    reading = (reading_check + "; cases are grid bars (positions 0, 10, 20, ... of each window) with regime_trend "
               "'falling', a non-zero forecast and a forward close inside the window, the coin's mean is over its "
               "non-overlapping 10-bar grid returns of all windows, the t uses case deviations summed per UTC day "
               "(clustered, D/(D-1) correction), the thirds are n//3 cases each by |forecast|, and the plan's minimum "
               "counts give 'not observable'.")

    result = {
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": {"name": main_name, "value": mean,
                         "statistic": ({"name": "t of the mean, same-day cases summed", "value": tstat}
                                       if tstat is not None else None),
                         "threshold": threshold},
        "supporting_check": {"name": "top third minus bottom third of |forecast|, excess return in forecast direction",
                             "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "reading": reading,
    }

    if n < 150 or n_days < 100:
        result["status"] = "not observable"
        result["decided_by"] = (f"Minimum counts not reached: {n} independent cases (needs 150) on "
                                f"{n_days} distinct days (needs 100).")
        return result

    if tstat is None:
        result["status"] = "inconclusive"
        result["decided_by"] = "The t of the main mean could not be computed, so neither confirm nor reject is met."
        return result

    if mean > 0 and tstat >= 2.0:
        if sup_pass:
            result["status"] = "confirmed"
            result["decided_by"] = "The main mean is positive with t >= 2.0 and the supporting check passes."
        else:
            result["status"] = "inconclusive"
            result["decided_by"] = "t >= 2.0 but the supporting check (top third minus bottom third > 0) fails."
    elif mean < 0 and tstat <= -2.0:
        result["status"] = "rejected"
        result["decided_by"] = "The main mean is negative with t <= -2.0."
    else:
        result["status"] = "inconclusive"
        result["decided_by"] = "The t of the main mean lies between -2.0 and 2.0."
    return result
