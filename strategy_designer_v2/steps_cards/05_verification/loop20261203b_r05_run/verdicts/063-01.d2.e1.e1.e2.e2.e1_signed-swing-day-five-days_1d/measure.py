import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.scaled_day_move.last_history_value"
    VOL_N = 30

    # ---------- 1. Situation check ----------
    # Situation: the day's return over the 30-day std of daily returns (signed).
    # Expected side: the sign of that scaled move (larger rise -> long, fall -> short).
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            # Recompute the component from prices where it is not recorded (inside the window only).
            r1 = close / close.shift(1) - 1.0
            sd = r1.shift(1).rolling(VOL_N, min_periods=VOL_N).std()
            sd2 = r1.rolling(VOL_N, min_periods=VOL_N).std()
            recomputed = r1 / sd2.replace(0, np.nan)
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
                raw = raw.where(raw.notna(), recomputed)
            else:
                raw = recomputed
            active = fc != 0
            n_active += int(active.sum())
            ok = active & raw.notna() & (np.sign(raw) == np.sign(fc)) & (raw != 0)
            n_agree += int(ok.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of 5-bar excess forward return (minus coin's normal drift) on forecast"
    threshold = "confirm: slope t >= 2 with check passing; reject: slope t <= -2"
    support_name = "top-third minus bottom-third mean excess 5-bar return (> 0)"
    reading = ("Cases are grid bars (positions 0,5,10,... of each window) with nonzero forecast and "
               "regime_trend == 'rising' and regime_agitation == 'calm'; the slope's t uses a day-clustered "
               "sandwich standard error (residual x centred-forecast products summed per UTC day, no small-sample "
               "factor); the thirds are the floor(n/3) cases with the lowest and highest forecast by rank; "
               "the situation check compares the sign of forecast with the sign of the raw component "
               "(recomputed from closes where not recorded).")

    if n_active > 0 and not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"grid cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of active bars have a forecast whose sign matches the sign of the "
                           "day's volatility-scaled return, as the plan's situation and side require."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    xs, ys, days = [], [], []
    for coin, wins in bars.items():
        # Coin's normal drift: mean 5-bar return on the non-overlapping grid of all its windows.
        all_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            rt = d["regime_trend"].astype(str).values if "regime_trend" in d.columns else None
            ra = d["regime_agitation"].astype(str).values if "regime_agitation" in d.columns else None
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                ret = c1 / c0 - 1.0
                all_rets.append(ret)
                f = fc[i]
                if not np.isfinite(f) or f == 0:
                    continue
                if rt is None or ra is None:
                    continue
                if rt[i] != "rising" or ra[i] != "calm":
                    continue
                coin_cases.append((float(f), ret, ts.iloc[i].strftime("%Y-%m-%d")))
        if len(all_rets) == 0:
            continue
        drift = float(np.mean(all_rets))
        for f, ret, day in coin_cases:
            xs.append(f)
            ys.append(ret - drift)
            days.append(day)

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n_cases = int(len(x))
    n_days = int(len(set(days)))
    counts = {"grid cases": n_cases, "distinct days": n_days}

    slope = None
    t = None
    if n_cases >= 3:
        xbar = x.mean()
        xc = x - xbar
        sxx = float(np.sum(xc ** 2))
        if sxx > 0:
            slope = float(np.sum(xc * (y - y.mean())) / sxx)
            a = y.mean() - slope * xbar
            e = y - a - slope * x
            s = pd.Series(xc * e).groupby(pd.Series(days)).sum().values
            var_b = float(np.sum(s ** 2)) / (sxx ** 2)
            if var_b > 0:
                t = float(slope / np.sqrt(var_b))

    sup_val = None
    sup_pass = None
    k = n_cases // 3
    if k >= 1:
        order = np.argsort(x, kind="mergesort")
        bottom = y[order[:k]]
        top = y[order[-k:]]
        sup_val = float(top.mean() - bottom.mean())
        sup_pass = bool(sup_val > 0)

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "slope t (day-clustered)", "value": t} if t is not None else None),
            "threshold": threshold}
    supp = {"name": support_name, "value": sup_val, "passed": sup_pass}
    sit = {"agreement": (float(agreement) if agreement is not None else None), "passed": passed}

    if n_cases < 100 or n_days < 60:
        which = []
        if n_cases < 100:
            which.append(f"fewer than 100 grid cases ({n_cases})")
        if n_days < 60:
            which.append(f"cases on fewer than 60 distinct days ({n_days})")
        return {"status": "not observable", "situation_check": sit, "main_measure": main,
                "supporting_check": supp, "counts": counts,
                "decided_by": "Minimum count not reached: " + " and ".join(which) + ".",
                "reading": reading}

    if t is None:
        return {"status": "inconclusive", "situation_check": sit, "main_measure": main,
                "supporting_check": supp, "counts": counts,
                "decided_by": "The slope's t could not be computed (no spread in forecast or zero variance).",
                "reading": reading}

    if t >= 2 and sup_pass:
        status = "confirmed"
        decided = "Confirm rule: the slope's t is 2 or more and the top-minus-bottom-third check is above 0."
    elif t <= -2:
        status = "rejected"
        decided = "Reject rule: the slope's t is -2 or less."
    elif t >= 2:
        status = "inconclusive"
        decided = "Inconclusive rule: the slope's t is 2 or more but the supporting check fails."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: the slope's t is between -2 and 2."

    return {"status": status, "situation_check": sit, "main_measure": main,
            "supporting_check": supp, "counts": counts, "decided_by": decided, "reading": reading}
