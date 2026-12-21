import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    BAND = 2.0
    MIN_CASES = 30
    FALL_THR = -2.0

    def _prep(df):
        d = df.copy()
        if "timestamp" in d.columns:
            d = d.sort_values("timestamp").reset_index(drop=True)
        else:
            d = d.reset_index(drop=True)
        d["close"] = pd.to_numeric(d["close"], errors="coerce")
        d["forecast"] = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
        return d

    # ---------- 1. situation check ----------
    # Fall component (regime detector, not recorded): recomputed from closes.
    # 3-day return ending 3 bars ago / (20-bar std of 1-bar returns * sqrt(3)).
    n_active_checked = 0
    n_agree = 0
    n_active_total = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            d = _prep(df)
            c = d["close"]
            r1 = c.pct_change()
            r3_lag = c.shift(3) / c.shift(6) - 1.0
            vol_now = r1.rolling(20, min_periods=20).std()
            vol_lag = vol_now.shift(3)
            fall_a = r3_lag / (vol_now * np.sqrt(3.0))
            fall_b = r3_lag / (vol_lag * np.sqrt(3.0))
            f = d["forecast"].values
            active = f != 0
            n_active_total += int(active.sum())
            checkable = active & (fall_a.notna().values | fall_b.notna().values)
            sit = ((fall_a <= FALL_THR).fillna(False).values |
                   (fall_b <= FALL_THR).fillna(False).values)
            agree = checkable & sit & (f < 0)  # expected side: short (a fall)
            n_active_checked += int(checkable.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active_checked) if n_active_checked > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "mean short-signed drift-adjusted 5-bar return per signal"
    threshold_txt = "confirm: t >= 2 with check passing; reject: t <= -2; fewer than 30 cases is not decidable"
    reading = ("The fall is recomputed from closes as the 3-day simple return ending 3 bars ago over the 20-bar "
               "std (ddof 1) of one-bar returns times sqrt(3), the std taken either at the bar or 3 bars back, and "
               "active bars too early in a window to compute it are left out of the agreement; a case is a forecast "
               "bet (rise of at least 2 points on its side), first per 5-bar grid cell from each window's first row, "
               "its return signed by the forecast's side; the day-clustered t sums deviations per UTC day with a "
               "G/(G-1) correction; the supporting check compares the unsigned drift-adjusted return of the top "
               "floor(n/2) cases by |forecast| with the bottom floor(n/2); fewer than 30 cases gives 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": int(n_active_total), "active bars checked": int(n_active_checked)},
            "decided_by": ("Fewer than 90 % of the active forecast bars are short bars after a sharp fall "
                           "(3-day return ending 3 bars ago at or below -2 scaled 3-day moves): the config's forecast "
                           "does not act on the plan's situation and side."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    # normal drift per coin: mean 5-bar return on non-overlapping grid, all windows together
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            d = _prep(df)
            c = d["close"].values
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    rets.append(c[p + H] / c[p] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []  # (day, signed adj, unsigned adj, |forecast|)
    for coin, wins in bars.items():
        if not np.isfinite(drift.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            d = _prep(df)
            c = d["close"].values
            f = d["forecast"].values
            ts = pd.to_datetime(d["timestamp"], utc=True) if "timestamp" in d.columns else None
            side = 0
            ref = 0.0
            used_cells = set()
            for i in range(len(f)):
                fi = f[i]
                bet = False
                if fi == 0 or not np.isfinite(fi):
                    side, ref = 0, 0.0
                    continue
                s = 1 if fi > 0 else -1
                if s != side:
                    side, ref = s, 0.0
                mag = abs(fi)
                if mag - ref >= BAND - 1e-12:
                    bet = True
                    ref = mag
                else:
                    ref = min(ref, mag)
                if not bet:
                    continue
                cell = i // H
                if cell in used_cells:
                    continue
                used_cells.add(cell)
                if i + H >= len(c) or not (np.isfinite(c[i]) and np.isfinite(c[i + H])) or c[i] <= 0:
                    continue
                r = c[i + H] / c[i] - 1.0
                adj = r - drift[coin]
                day = ts.iloc[i].floor("D").isoformat() if ts is not None else f"{coin}-{w}-{i}"
                cases.append((day, s * adj, adj, mag))

    n = len(cases)
    n_days = len(set(cs[0] for cs in cases))
    counts = {"cases": int(n), "days": int(n_days)}

    if n < MIN_CASES:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
            "main_measure": {"name": main_name,
                             "value": float(np.mean([x[1] for x in cases])) if n else None,
                             "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": counts,
            "decided_by": f"Only {n} cases across all coins and windows, fewer than the plan's minimum of 30.",
            "reading": reading,
        }

    vals = np.array([x[1] for x in cases])
    mean = float(vals.mean())
    dev = pd.Series(vals - mean).groupby([x[0] for x in cases]).sum().values
    G = len(dev)
    if G > 1:
        se = np.sqrt(G / (G - 1.0) * np.sum(dev ** 2)) / n
        t = float(mean / se) if se > 0 else float("nan")
    else:
        t = float("nan")

    order = sorted(range(n), key=lambda k: cases[k][3])
    half = n // 2
    small = [cases[k][2] for k in order[:half]]
    large = [cases[k][2] for k in order[n - half:]]
    diff = float(np.mean(large) - np.mean(small)) if half > 0 else None
    check_pass = None if diff is None else bool(diff < 0)

    if np.isfinite(t) and t >= 2 and check_pass:
        status = "confirmed"
        decided = f"t = {t:.2f} >= 2 and the larger-|forecast| half minus the smaller half is below 0: the confirm rule."
    elif np.isfinite(t) and t >= 2:
        status = "inconclusive"
        decided = f"t = {t:.2f} >= 2 but the supporting check fails (difference not below 0): inconclusive by the plan."
    elif np.isfinite(t) and t <= -2:
        status = "rejected"
        decided = f"t = {t:.2f} <= -2: the reject rule (after feeble rebounds the coin rises more than its drift)."
    else:
        status = "inconclusive"
        decided = f"t = {t:.2f} lies between -2 and 2: inconclusive by the plan."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {"name": main_name, "value": mean,
                         "statistic": {"name": "t of the mean, cases of one day taken together",
                                       "value": t if np.isfinite(t) else None},
                         "threshold": threshold_txt},
        "supporting_check": {"name": "drift-adjusted 5-bar return, larger-|forecast| half minus smaller half",
                             "value": diff, "passed": check_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
