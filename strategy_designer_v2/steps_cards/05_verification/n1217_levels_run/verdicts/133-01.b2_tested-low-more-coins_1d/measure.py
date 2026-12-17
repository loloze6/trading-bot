import json

import numpy as np
import pandas as pd


def measure(bars):
    H = 5            # horizon in bars
    BAND_PTS = 2.0   # bet band in forecast points
    PERIOD = 90      # swing-low lookback
    SIDE = 2         # pivot side
    BAND = 0.015     # 1.5 % band around a level
    FALL = 5         # fall_period
    MIN_DAYS = 30    # minimum number of case-days

    def touch_raw_series(df):
        col = "debug_info.components.touch.last_history_value"
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" not in df.columns:
            return out
        for i, v in enumerate(df["debug_info.components"].to_numpy()):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get("touch")
                if isinstance(c, dict):
                    x = c.get("last_history_value")
                    try:
                        out[i] = float(x) if x is not None else np.nan
                    except Exception:
                        out[i] = np.nan
        return out

    def swing_low_flags(low):
        n = len(low)
        flags = np.zeros(n, dtype=bool)
        for j in range(SIDE, n - SIDE):
            seg = low[j - SIDE:j + SIDE + 1]
            if np.all(np.isfinite(seg)) and low[j] <= seg.min():
                flags[j] = True
        return flags

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    frames = []
    for coin in sorted(bars.keys()):
        for win in sorted(bars[coin].keys(), key=lambda w: (len(str(w)), str(w))):
            df = bars[coin][win]
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            frames.append((coin, win, df))
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            low = pd.to_numeric(df["low"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            touch = touch_raw_series(df)
            piv = swing_low_flags(low)
            piv_idx = np.where(piv)[0]
            n = len(df)
            for t in range(n):
                if not np.isfinite(fc[t]) or fc[t] == 0:
                    continue
                n_active += 1
                if fc[t] >= 0:
                    continue  # wrong side
                c = close[t]
                lo_j = t - PERIOD + 1
                js = piv_idx[(piv_idx >= lo_j) & (piv_idx + SIDE <= t)]
                lows = low[js]
                # touch gate: recorded raw value > 0, else rebuilt from prices
                if np.isfinite(touch[t]):
                    touch_ok = touch[t] > 0
                else:
                    near = len(lows) > 0 and np.any(np.abs(lows / c - 1.0) <= BAND)
                    fall = (close[t] < close[t - FALL]) if t >= FALL else True
                    touch_ok = bool(near and fall)
                # close below its level 5 days ago (judged where in-window history exists)
                fall_ok = (close[t] < close[t - FALL]) if t >= FALL else True
                # cluster >= 3 at the nearest swing low under the close (judged with full in-window lookback)
                if t >= PERIOD + SIDE - 1:
                    under = lows[lows <= c]
                    if len(under) == 0:
                        cnt = 0
                    else:
                        L = under.max()
                        cnt = int(np.sum(np.abs(lows / L - 1.0) <= BAND))
                    cluster_ok = cnt >= 3
                else:
                    cluster_ok = True
                if touch_ok and fall_ok and cluster_ok:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.9)

    reading = ("The situation is the touch raw value (recorded, else rebuilt from prices) above 0, the close below its "
               "close 5 bars earlier, and at least 3 swing lows (2-bar pivots, 90-bar lookback, any swing low within 1.5 % "
               "of the highest one under the close) with the short side, each price condition judged only where the "
               "window holds enough bars and not counted against agreement otherwise; a case is the first short bet "
               "(rise of -forecast by >= 2 points from its lowest level since the last bet, from 0 after flat or side change) "
               "in each 5-bar grid cell from each window's first row, with drift the coin's mean non-overlapping 5-bar "
               "return over all its windows and day-clustered t; counts use case-days.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": "mean unusual 5-bar move of short cases", "value": None,
                             "statistic": None, "threshold": "t >= 2 (confirm) or t <= -2 (reject) over >= 30 case-days"},
            "supporting_check": None,
            "counts": {"case-days": 0},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are short bars where >= 3 swing lows cluster "
                           "at the nearest low under the close, the close is within 1.5 % of a swing low and below its "
                           "close 5 days ago."),
            "reading": reading,
        }

    # ---------- 2. drift per coin ----------
    drift = {}
    for coin in sorted(bars.keys()):
        rets = []
        for (c_, w_, df) in frames:
            if c_ != coin:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for t in range(0, len(close) - H, H):
                if np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] > 0:
                    rets.append(close[t + H] / close[t] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------- 3. cases ----------
    cases = []  # (day, unusual, |forecast|)
    for (coin, win, df) in frames:
        close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
        fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
        days = pd.to_datetime(df["timestamp"], utc=True).dt.floor("D").to_numpy()
        n = len(df)
        ref = 0.0
        prev_side = 0
        bet = np.zeros(n, dtype=bool)
        for t in range(n):
            f = fc[t] if np.isfinite(fc[t]) else 0.0
            side = -1 if f < 0 else (1 if f > 0 else 0)
            if side != prev_side:
                ref = 0.0
            if side == -1:
                m = -f
                if m - ref >= BAND_PTS:
                    bet[t] = True
                    ref = m
                else:
                    ref = min(ref, m)
            prev_side = side
        for start in range(0, n, H):
            idx = [t for t in range(start, min(start + H, n)) if bet[t]]
            if not idx:
                continue
            t = idx[0]
            if t + H >= n:
                continue
            if not (np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] > 0):
                continue
            d = drift.get(coin, np.nan)
            if not np.isfinite(d):
                continue
            r = close[t + H] / close[t] - 1.0
            cases.append((days[t], -(r - d), abs(fc[t])))

    n_cases = len(cases)
    case_days = len(set(c[0] for c in cases))
    threshold = "confirm: mean > 0 with t >= 2 over >= 30 case-days and supporting check passes; reject: mean < 0 with t <= -2 over >= 30 case-days"

    value = None
    tstat = None
    if n_cases > 0:
        x = np.array([c[1] for c in cases], dtype=float)
        value = float(x.mean())
        dev = pd.Series(x - value).groupby(pd.Series([c[0] for c in cases])).sum().to_numpy()
        D = len(dev)
        if D > 1:
            se = np.sqrt(np.sum(dev ** 2) * D / (D - 1)) / n_cases
            tstat = float(value / se) if se > 0 else None

    # supporting check
    supp_val = None
    supp_pass = None
    if n_cases > 0:
        x = np.array([c[1] for c in cases], dtype=float)
        a = np.array([c[2] for c in cases], dtype=float)
        med = np.median(a)
        hi = x[a > med]
        lo = x[a <= med]
        if len(hi) > 0 and len(lo) > 0:
            supp_val = float(hi.mean() - lo.mean())
            supp_pass = bool(supp_val > 0)
        else:
            supp_pass = False

    main = {"name": "mean unusual 5-bar move of short cases (fall positive)",
            "value": value,
            "statistic": ({"name": "t (cases of one day pooled)", "value": tstat} if tstat is not None else None),
            "threshold": threshold}
    supporting = {"name": "mean unusual move, |forecast| above median minus at/below median",
                  "value": supp_val, "passed": supp_pass}
    counts = {"case-days": int(case_days), "cases": int(n_cases)}

    if case_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {case_days} case-days, fewer than the plan's minimum of 30 case-days."
    elif tstat is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif value > 0 and tstat >= 2:
        if supp_pass:
            status = "confirmed"
            decided = "The mean unusual move is positive with t >= 2 over at least 30 case-days and the supporting check passes."
        else:
            status = "inconclusive"
            decided = "A positive main measure with t >= 2 where the supporting check fails is inconclusive."
    elif value < 0 and tstat <= -2:
        status = "rejected"
        decided = "The mean unusual move is negative with t <= -2 over at least 30 case-days."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, so the plan's inconclusive rule applies."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
