import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    BAND = 2.0
    RAW = "debug_info.components.run_depth.last_history_value"

    def _prep(df):
        d = df.copy()
        d["timestamp"] = pd.to_datetime(d["timestamp"], utc=True)
        d = d.sort_values("timestamp").reset_index(drop=True)
        d["close"] = pd.to_numeric(d["close"], errors="coerce")
        d["forecast"] = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
        if RAW in d.columns:
            d[RAW] = pd.to_numeric(d[RAW], errors="coerce")
        else:
            d[RAW] = np.nan
        return d

    data = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            data[(coin, w)] = _prep(df)

    # ---------- 1. Situation check ----------
    # Situation: an up close that ends a run of down closes (the raw component > 0);
    # side expected: short (the outcome is a fall).
    n_active = 0
    n_agree = 0
    for (coin, w), d in data.items():
        c = d["close"].values
        f = d["forecast"].values
        raw = d[RAW].values
        n = len(d)
        for i in range(n):
            if f[i] == 0 or not np.isfinite(f[i]):
                continue
            n_active += 1
            # price-based check where computable inside the window
            price_ok = None
            if i >= 2 and np.all(np.isfinite(c[i - 2:i + 1])):
                price_ok = bool(c[i] > c[i - 1] and c[i - 1] < c[i - 2])
            raw_ok = None
            if np.isfinite(raw[i]):
                raw_ok = bool(raw[i] > 0)
            if price_ok is None and raw_ok is None:
                situ = False
            elif price_ok is None:
                situ = raw_ok
            elif raw_ok is None:
                situ = price_ok
            else:
                situ = price_ok and raw_ok
            if situ and f[i] < 0:
                n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "mean unusual 5-day move per short case (signed for a short), day-clustered t"
    main_thr = "confirm: mean > 0 with t >= 2.0; reject: mean < 0 with t <= -2.0"
    sup_name = "OLS slope of unusual move on abs forecast"
    reading = ("Situation = up close after a down close (raw run_depth > 0 where recorded), short side, regime not checked; "
               "a case is the first short bet (forecast magnitude rising >= 2 points from its lowest short level since the last bet, "
               "reset at flat/long) in each 5-bar grid cell from each window's first row; drift = coin's mean non-overlapping 5-bar "
               "return over all its windows; main t clusters deviations by UTC day (with G/(G-1) correction); slope t is plain OLS "
               "(the plan gives no clustering for it); fewer than 30 cases or 30 days is 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on short side": int(n_agree)},
            "decided_by": ("Fewer than 90% of non-zero-forecast bars are short bets on run-ending up closes"
                           if n_active > 0 else "No bar has a non-zero forecast, so the test never takes the plan's short"),
            "reading": reading,
        }

    # ---------- 2. Drift per coin ----------
    drift = {}
    coin_rets = {}
    for (coin, w), d in data.items():
        c = d["close"].values
        for p in range(0, len(c) - H, H):
            if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                coin_rets.setdefault(coin, []).append(c[p + H] / c[p] - 1.0)
    for coin, r in coin_rets.items():
        drift[coin] = float(np.mean(r)) if len(r) else np.nan

    # ---------- 3. Cases ----------
    cases = []  # (day, unusual, absf)
    for (coin, w), d in data.items():
        c = d["close"].values
        f = d["forecast"].values
        ts = d["timestamp"]
        n = len(d)
        bet = np.zeros(n, dtype=bool)
        ref = 0.0
        prev_short = False
        for i in range(n):
            fi = f[i] if np.isfinite(f[i]) else 0.0
            if fi < 0:
                mag = -fi
                if not prev_short:
                    ref = 0.0
                if mag - ref >= BAND:
                    bet[i] = True
                    ref = mag
                else:
                    ref = min(ref, mag)
                prev_short = True
            else:
                ref = 0.0
                prev_short = False
        for start in range(0, n, H):
            idx = [i for i in range(start, min(start + H, n)) if bet[i]]
            if not idx:
                continue
            i = idx[0]
            if i + H >= n:
                continue
            if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                continue
            dr = drift.get(coin, np.nan)
            if not np.isfinite(dr):
                continue
            r = c[i + H] / c[i] - 1.0
            unusual = -(r - dr)
            cases.append((ts.iloc[i].strftime("%Y-%m-%d"), float(unusual), float(abs(f[i]))))

    n_cases = len(cases)
    days = sorted(set(x[0] for x in cases))
    n_days = len(days)
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    mean_u = None
    t_main = None
    slope = None
    t_slope = None
    if n_cases > 0:
        u = np.array([x[1] for x in cases])
        a = np.array([x[2] for x in cases])
        dl = np.array([x[0] for x in cases])
        mean_u = float(np.mean(u))
        dev = pd.Series(u - mean_u).groupby(dl).sum().values
        G = len(dev)
        if G > 1:
            var = (G / (G - 1.0)) * np.sum(dev ** 2) / (n_cases ** 2)
            se = np.sqrt(var)
            t_main = float(mean_u / se) if se > 0 else None
        if n_cases > 2 and np.std(a) > 0:
            lr = stats.linregress(a, u)
            slope = float(lr.slope)
            t_slope = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    sup_pass = None
    if slope is not None and t_slope is not None:
        sup_pass = bool(slope > 0 and t_slope >= 2.0)

    main = {"name": main_name, "value": mean_u,
            "statistic": None if t_main is None else {"name": "t of the mean, cases of one day together", "value": t_main},
            "threshold": main_thr}
    sup = {"name": sup_name + (" (t=%.3f)" % t_slope if t_slope is not None else ""),
           "value": slope, "passed": sup_pass}

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided = "The plan's minimum of 30 cases on at least 30 distinct days is not reached (%d cases, %d days)." % (n_cases, n_days)
    else:
        main_rej = mean_u is not None and t_main is not None and mean_u < 0 and t_main <= -2.0
        slope_rej = t_slope is not None and t_slope <= -2.0
        main_conf = mean_u is not None and t_main is not None and mean_u > 0 and t_main >= 2.0
        if main_rej or slope_rej:
            status = "rejected"
            decided = ("Reject: the mean unusual move is below 0 with t <= -2.0." if main_rej
                       else "Reject: the slope of the move on forecast size has t <= -2.0.")
        elif main_conf and sup_pass:
            status = "confirmed"
            decided = "Confirm: mean unusual move above 0 with t >= 2.0, and slope above 0 with t >= 2.0."
        else:
            status = "inconclusive"
            if main_conf:
                decided = "Inconclusive: main t >= 2 but the slope check fails (slope not above 0 with t >= 2)."
            else:
                decided = "Inconclusive: main t is between -2 and 2 (or undefined) and no reject rule is met."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
