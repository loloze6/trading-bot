import numpy as np
import pandas as pd


def measure(bars):
    H = 5            # horizon, bars
    PERIOD = 90      # swing-low lookback
    SIDE = 2         # bars each side of a swing low
    BAND = 0.02      # 2 % band
    MIN_TOUCH = 3
    BET_BAND = 2.0   # forecast points that make a bet
    MIN_DAYS = 30

    def _drop5_raw(df):
        col = "debug_info.components.drop5.last_history_value"
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").values
        if "debug_info.components" in df.columns:
            out = []
            for v in df["debug_info.components"].values:
                val = np.nan
                try:
                    if isinstance(v, dict) and "drop5" in v:
                        d = v["drop5"]
                        if isinstance(d, dict) and d.get("last_history_value") is not None:
                            val = float(d["last_history_value"])
                except Exception:
                    val = np.nan
                out.append(val)
            return np.array(out, dtype=float)
        return np.full(len(df), np.nan)

    # ---------------- 1. situation check ----------------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            if len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            close = pd.to_numeric(df["close"], errors="coerce").values
            low = pd.to_numeric(df["low"], errors="coerce").values
            n = len(df)
            raw = _drop5_raw(df)
            # swing lows (non-strict), confirmed SIDE bars later
            is_sw = np.zeros(n, dtype=bool)
            for j in range(SIDE, n - SIDE):
                nb = np.r_[low[j - SIDE:j], low[j + 1:j + SIDE + 1]]
                if np.isfinite(low[j]) and np.all(np.isfinite(nb)) and low[j] <= nb.min():
                    is_sw[j] = True
            for t in range(n):
                f = fc[t]
                if not np.isfinite(f) or f == 0:
                    continue
                n_active += 1
                if f >= 0:
                    continue  # wrong side
                # fall into the level: below the close of 5 bars ago
                if t >= H and np.isfinite(close[t - H]):
                    fall = close[t] < close[t - H]
                elif np.isfinite(raw[t]):
                    fall = raw[t] < 0
                else:
                    fall = True  # not checkable inside the window
                full_hist = t >= PERIOD + SIDE
                lo = max(0, t - PERIOD + 1)
                js = [j for j in range(lo, t - SIDE + 1) if is_sw[j]]
                c = close[t]
                near_any = any(abs(c / low[j] - 1.0) <= BAND + 1e-9 for j in js) if np.isfinite(c) else False
                touches = sum(1 for j in js if abs(low[j] / c - 1.0) <= BAND + 1e-9) if np.isfinite(c) else 0
                if full_hist:
                    ok = fall and near_any and touches >= MIN_TOUCH
                else:
                    ok = fall  # the level's history lies before the window: only the fall and the side are checkable
                if ok:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    reading = ("Swing lows are bars whose low is at or below the 2 lows on each side, counted from the window's own "
               "bars (confirmed 2 bars later, last 90 bars), the level and nearness checked only on active bars with a "
               "full 90-bar history in the window (elsewhere only the 5-day fall and the short side); a case is the first "
               "short bet (forecast magnitude rising at least 2 points from its lowest since the last bet) in each "
               "5-bar grid cell of a window, all such bets kept whatever their regime, the clustered t uses per-day "
               "summed deviations with a G/(G-1) correction, the supporting split puts cases above the median "
               "absolute forecast in the larger half, and the plan's 'fewer than 30 days' is treated as the minimum "
               "count giving 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in the situation on the short side": int(n_agree)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are short bars at a 90-day low tested "
                           "at least 3 times and reached by a 5-day fall, as the plan's Fidelity requires."),
            "reading": reading,
        }

    # ---------------- 2. criterion ----------------
    cases = []  # (day, unusual move, |forecast|)
    for coin, wins in bars.items():
        # normal drift over all windows, non-overlapping grid
        rets = []
        for w, df in wins.items():
            close = pd.to_numeric(df["close"], errors="coerce").values
            for i in range(0, len(close) - H, H):
                if np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0:
                    rets.append(close[i + H] / close[i] - 1.0)
        if len(rets) == 0:
            continue
        drift = float(np.mean(rets))
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(df["close"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            bets = np.zeros(n, dtype=bool)
            ref = 0.0
            prev_side = 0
            for t in range(n):
                f = fc[t]
                side = -1 if f < 0 else (1 if f > 0 else 0)
                if side != prev_side:
                    ref = 0.0
                if side == -1:
                    m = -f
                    if m - ref >= BET_BAND - 1e-12:
                        bets[t] = True
                        ref = m
                    else:
                        ref = min(ref, m)
                else:
                    ref = 0.0
                prev_side = side
            for start in range(0, n, H):
                idx = [t for t in range(start, min(start + H, n)) if bets[t]]
                if not idx:
                    continue
                t = idx[0]
                if t + H >= n or not (np.isfinite(close[t]) and np.isfinite(close[t + H])) or close[t] <= 0:
                    continue
                r = close[t + H] / close[t] - 1.0
                u = -(r - drift)
                cases.append((ts[t].strftime("%Y-%m-%d"), u, abs(fc[t])))

    n_cases = len(cases)
    days = sorted(set(c[0] for c in cases))
    n_days = len(days)
    counts = {"cases": int(n_cases), "independent cases (days)": int(n_days)}

    mean_u = None
    t_stat = None
    if n_cases > 0:
        u = np.array([c[1] for c in cases])
        mean_u = float(u.mean())
        dev = pd.Series(u - mean_u).groupby([c[0] for c in cases]).sum().values
        G = len(dev)
        if G > 1:
            var = (G / (G - 1)) * np.sum(dev ** 2) / (n_cases ** 2)
            se = np.sqrt(var)
            t_stat = float(mean_u / se) if se > 0 else None

    sup_val = None
    sup_pass = None
    if n_cases > 0:
        a = np.array([c[2] for c in cases])
        u = np.array([c[1] for c in cases])
        med = np.median(a)
        hi = u[a > med]
        lo_ = u[a <= med]
        if len(hi) > 0 and len(lo_) > 0:
            sup_val = float(hi.mean() - lo_.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    main = {
        "name": "mean unusual 5-bar move of short bets (short direction, drift removed)",
        "value": mean_u,
        "statistic": {"name": "t with same-day cases clustered", "value": t_stat} if t_stat is not None else None,
        "threshold": "confirm: mean > 0 with t >= 2 and check passes; reject: mean < 0 with t <= -2",
    }
    supporting = {"name": "mean unusual move, larger-|forecast| half minus smaller half",
                  "value": sup_val, "passed": sup_pass}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} independent cases (days), fewer than the plan's minimum of 30."
    elif t_stat is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_u > 0 and t_stat >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The mean unusual move is above 0 with t >= 2 and the supporting check passes."
        else:
            status = "inconclusive"
            decided = "The mean unusual move is above 0 with t >= 2 but the supporting check fails."
    elif mean_u < 0 and t_stat <= -2:
        status = "rejected"
        decided = "The mean unusual move is below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
