import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    BAND_BET = 2.0
    PERIOD = 90
    SIDE = 2
    PROX_BAND = 0.02
    MIN_CASES = 30
    MIN_DAYS = 30

    # ---------- helpers ----------
    def comp_series(df, cid, field="last_history_value"):
        flat = f"debug_info.components.{cid}.{field}"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").reset_index(drop=True)
        out = []
        col = df["debug_info.components"] if "debug_info.components" in df.columns else None
        for i in range(len(df)):
            v = np.nan
            if col is not None:
                d = col.iloc[i]
                if isinstance(d, str):
                    try:
                        d = json.loads(d)
                    except Exception:
                        d = None
                if isinstance(d, dict):
                    c = d.get(cid)
                    if isinstance(c, dict):
                        x = c.get(field)
                        try:
                            v = float(x) if x is not None else np.nan
                        except Exception:
                            v = np.nan
            out.append(v)
        return pd.Series(out, dtype=float)

    def price_proximity(high, close):
        # 1 = a swing high (side 2) within the last 90 bars lies in [close, close/(1-2%)]
        # 0 = no such swing high and the 90-bar history is fully inside the window
        # nan = undeterminable from the window's bars (history incomplete)
        n = len(close)
        piv = np.zeros(n, dtype=bool)
        for i in range(SIDE, n - SIDE):
            seg = high[i - SIDE:i + SIDE + 1]
            if np.all(np.isfinite(seg)) and high[i] >= np.max(seg):
                piv[i] = True
        res = np.full(n, np.nan)
        for t in range(n):
            lo = max(0, t - PERIOD + 1)
            hi = t - SIDE  # pivot confirmed by bar t
            found = False
            c = close[t]
            if hi >= lo and np.isfinite(c):
                idx = np.where(piv[lo:hi + 1])[0] + lo
                for j in idx:
                    hv = high[j]
                    if hv >= c * (1 - 1e-9) and (hv - c) / hv <= PROX_BAND + 1e-9:
                        found = True
                        break
            if found:
                res[t] = 1.0
            elif t - PERIOD + 1 >= 0:
                res[t] = 0.0
        return res

    # ---------- per-window preparation ----------
    prepared = []
    coin_grid_rets = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            if len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(float)
            high = pd.to_numeric(df["high"], errors="coerce").to_numpy(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(float)
            tests = comp_series(df, "tests").to_numpy(float)
            regime = df["regime"].astype(str).to_numpy() if "regime" in df.columns else np.array([""] * len(df))
            ts = pd.to_datetime(df["timestamp"], utc=True)
            days = ts.dt.strftime("%Y-%m-%d").to_numpy()
            n = len(df)
            for p in range(0, n - H, H):
                if np.isfinite(close[p]) and np.isfinite(close[p + H]) and close[p] > 0:
                    rets.append(close[p + H] / close[p] - 1)
            prepared.append((coin, w, close, high, fc, tests, regime, days))
        coin_grid_rets[coin] = rets
    coin_mean = {c: (float(np.mean(r)) if len(r) else np.nan) for c, r in coin_grid_rets.items()}

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, w, close, high, fc, tests, regime, days in prepared:
        prox = price_proximity(high, close)
        for t in range(len(close)):
            if fc[t] == 0:
                continue
            n_active += 1
            cnt_ok = np.isfinite(tests[t]) and tests[t] >= 3
            if np.isfinite(prox[t]):
                prox_ok = prox[t] == 1.0
            else:
                prox_ok = regime[t] == "trending"
            if cnt_ok and prox_ok and fc[t] > 0:
                n_agree += 1
    agreement = float(n_agree / n_active) if n_active else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)

    main_name = "mean excess 5-bar return after a long bet (vs coin's mean 5-bar return)"
    thr = "confirm: mean > 0 with day-pooled t >= 2 and supporting check passed; reject: mean < 0 with t <= -2"
    sup_name = "mean excess return, cases with tests above median minus at or below median"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on long side": int(n_agree)},
            "decided_by": (f"Only {agreement:.1%} of the bars with a non-zero forecast are long bars where the tests count "
                           "is 3 or more and the close sits within 2 % below a 90-day swing high, under the 90 % needed."),
            "reading": ("Proximity was recomputed from the window's highs (side-2 pivots in the last 90 bars, in [close, close/0.98]); "
                        "where the window lacked 90 bars of history, the detector's 'trending' regime stood in for it."),
        }

    # ---------- 2. cases ----------
    cases = []  # (excess, day, tests)
    for coin, w, close, high, fc, tests, regime, days in prepared:
        n = len(close)
        trough = 0.0
        bet = np.zeros(n, dtype=bool)
        for t in range(n):
            f = fc[t]
            if f <= 0:
                trough = 0.0
                continue
            if f - trough >= BAND_BET:
                bet[t] = True
                trough = f
            else:
                trough = min(trough, f)
        mu = coin_mean.get(coin, np.nan)
        for start in range(0, n, H):
            idx = [t for t in range(start, min(start + H, n)) if bet[t]]
            if not idx:
                continue
            t = idx[0]
            if t + H >= n or not (np.isfinite(close[t]) and np.isfinite(close[t + H])) or close[t] <= 0 or not np.isfinite(mu):
                continue
            r = close[t + H] / close[t] - 1
            cases.append((r - mu, days[t], tests[t]))

    n_cases = len(cases)
    exc = np.array([c[0] for c in cases], dtype=float)
    dlist = [c[1] for c in cases]
    n_days = len(set(dlist))
    mean = float(np.mean(exc)) if n_cases else None

    tstat = None
    if n_cases >= 2 and n_days >= 2:
        dev = pd.Series(exc - exc.mean()).groupby(pd.Series(dlist)).sum().to_numpy()
        D = len(dev)
        var = np.sum(dev ** 2) * D / (D - 1) / (n_cases ** 2)
        if var > 0:
            tstat = float(exc.mean() / np.sqrt(var))

    # supporting check
    sup_val = None
    sup_pass = None
    tv = np.array([c[2] for c in cases], dtype=float)
    ok = np.isfinite(tv)
    if ok.sum() > 0:
        med = float(np.median(tv[ok]))
        hi_g = exc[ok][tv[ok] > med]
        lo_g = exc[ok][tv[ok] <= med]
        if len(hi_g) > 0 and len(lo_g) > 0:
            sup_val = float(hi_g.mean() - lo_g.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"The plan's minimum of 30 independent cases on 30 distinct days is not reached "
                   f"({n_cases} cases on {n_days} days).")
    elif tstat is not None and mean > 0 and tstat >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The mean excess return is positive with t >= 2 and the higher-test-count cases have the larger mean excess return."
        else:
            status = "inconclusive"
            decided = "The mean excess return is positive with t >= 2 but the supporting check fails, which the plan calls inconclusive."
    elif tstat is not None and mean < 0 and tstat <= -2:
        status = "rejected"
        decided = "The mean excess return is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The day-pooled t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean,
            "statistic": ({"name": "t of the mean, cases of one day pooled", "value": tstat} if tstat is not None else None),
            "threshold": thr,
        },
        "supporting_check": {"name": sup_name, "value": sup_val, "passed": sup_pass},
        "counts": {"independent cases": int(n_cases), "distinct days": int(n_days)},
        "decided_by": decided,
        "reading": ("A case is the first long bet (forecast rise of >= 2 points from its trough since the last bet, from 0 after flat) "
                    "in each 5-bar grid cell of a window, its return taken from the bet bar's close over 5 bars, minus the coin's mean "
                    "5-bar return on the non-overlapping grid of all its windows; the day-pooled t uses per-day summed deviations with a "
                    "D/(D-1) correction; proximity in the situation check was recomputed from highs, with the detector's regime "
                    "standing in where a window lacked 90 bars of history; missing minimum counts give 'not observable'."),
    }
