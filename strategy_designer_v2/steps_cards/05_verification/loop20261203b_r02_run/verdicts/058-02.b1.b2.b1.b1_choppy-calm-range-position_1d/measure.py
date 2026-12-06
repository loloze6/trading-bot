import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.range_pos.last_history_value"
    H = 5

    # ---------- 1. situation check: forecast sign vs the raw range position ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            # recompute the Donchian position (20 bars, high_low, today included) where the raw value is missing
            hh = pd.to_numeric(d["high"], errors="coerce").rolling(20, min_periods=20).max()
            ll = pd.to_numeric(d["low"], errors="coerce").rolling(20, min_periods=20).min()
            mid = (hh + ll) / 2.0
            half = (hh - ll) / 2.0
            close = pd.to_numeric(d["close"], errors="coerce")
            recomputed = ((close - mid) / half.replace(0, np.nan)).fillna(0.0).where(hh.notna())
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
                raw = raw.where(raw.notna(), recomputed)
            else:
                raw = recomputed
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            # the situation on its side: the forecast's sign is the raw position's sign (high in range -> long, low -> short)
            agree = active & raw.notna() & (raw != 0) & (np.sign(raw) == np.sign(fc))
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    main_name = "slope of the 5-bar excess return on the forecast, choppy calm grid bars"
    thr = "slope t >= +2 (with supporting check) confirms; t <= -2 rejects; else inconclusive"
    reading = ("Grid cases in the regime are counted as the choppy-calm grid bars with a forecast and a full 5-bar forward "
               "return inside the window, the coin's mean 5-bar return is taken over all its grid bars in all windows, the "
               "slope is OLS with intercept and its t uses a day-clustered (CR1) standard error, the supporting check fails "
               "when either group is empty, and the plan's minimum of 100 cases over 30 days is applied as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90 % of the active bars have a forecast whose sign matches the close's place in its "
                           "20-day range (long near the top, short near the bottom)."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            rt = d["regime_trend"].astype(str).values
            ra = d["regime_agitation"].astype(str).values
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                if rt[i] == "choppy" and ra[i] == "calm" and np.isfinite(fc[i]):
                    coin_rows.append((ts[i].strftime("%Y-%m-%d"), float(fc[i]), r))
        if coin_rets:
            m = float(np.mean(coin_rets))
            for day, f, r in coin_rows:
                rows.append((day, f, r - m))

    n_cases = len(rows)
    days = sorted(set(r[0] for r in rows))
    n_days = len(days)
    counts = {"grid cases in the regime": int(n_cases), "days": int(n_days)}

    slope = None
    t = None
    sup_val = None
    sup_pass = None
    if n_cases >= 3:
        day_arr = np.array([r[0] for r in rows])
        x = np.array([r[1] for r in rows], dtype=float)
        y = np.array([r[2] for r in rows], dtype=float)
        X = np.column_stack([np.ones(n_cases), x])
        XtX = X.T @ X
        if np.linalg.matrix_rank(XtX) == 2:
            XtX_inv = np.linalg.inv(XtX)
            beta = XtX_inv @ X.T @ y
            resid = y - X @ beta
            meat = np.zeros((2, 2))
            for dday in days:
                idx = day_arr == dday
                s = X[idx].T @ resid[idx]
                meat += np.outer(s, s)
            G = n_days
            if G > 1 and n_cases > 2:
                corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - 2.0))
                V = corr * XtX_inv @ meat @ XtX_inv
                se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
                slope = float(beta[1])
                t = float(slope / se) if np.isfinite(se) and se > 0 else None
            else:
                slope = float(beta[1])
        hi = y[x > 5]
        lo = y[x < -5]
        if len(hi) > 0 and len(lo) > 0:
            sup_val = float(hi.mean() - lo.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False
    else:
        sup_pass = False if n_cases > 0 else None

    supporting = {"name": "mean excess 5-bar return, forecast > +5 minus forecast < -5",
                  "value": sup_val, "passed": sup_pass}
    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "slope t, day-clustered", "value": t} if t is not None else None),
            "threshold": thr}

    if n_cases < 100 or n_days < 30:
        status = "not observable"
        decided = (f"The plan's minimum of 100 grid cases in the regime over 30 days is not reached "
                   f"({n_cases} cases over {n_days} days).")
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is at least +2 and the supporting check passes."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is at most -2."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope's t is +2 or more but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and +2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
