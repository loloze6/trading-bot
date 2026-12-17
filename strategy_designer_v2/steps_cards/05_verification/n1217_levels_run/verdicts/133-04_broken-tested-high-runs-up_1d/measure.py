import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 5            # horizon in bars
    LOOK = 90        # swing-high lookback (bars before the bar)
    SIDE = 2         # bars on each side of a swing high
    BAND = 0.02      # 2 % band around a level
    MIN_TOUCH = 3    # regime: at least 3 touches
    BET_BAND = 2.0   # a bet: forecast rising by at least 2 points
    MIN_CASES = 30
    MIN_DAYS = 30

    # ---------------- helpers ----------------
    def _parse(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            try:
                d = json.loads(v)
                return d if isinstance(d, dict) else None
            except Exception:
                return None
        return None

    def comp_raw(df, cid):
        col = "debug_info.components.%s.last_history_value" % cid
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].to_numpy()):
                d = _parse(v)
                if not d:
                    continue
                c = d.get(cid)
                if isinstance(c, dict):
                    x = c.get("last_history_value")
                    try:
                        out[i] = float(x) if x is not None else np.nan
                    except Exception:
                        pass
        return out

    def swing_flags(high):
        n = len(high)
        flags = np.zeros(n, dtype=bool)
        for j in range(SIDE, n - SIDE):
            seg = high[j - SIDE:j + SIDE + 1]
            if np.all(np.isfinite(seg)) and high[j] >= np.max(seg):
                flags[j] = True
        return flags

    def swings_before(t, flags):
        # swing highs fully inside the bars t-LOOK .. t-1 (bar t left out)
        start = max(0, t - LOOK)
        lo = start + SIDE
        hi = t - 1 - SIDE
        if hi < lo:
            return np.array([], dtype=int)
        idx = np.arange(lo, hi + 1)
        return idx[flags[lo:hi + 1]]

    def cluster_count(t, close, high, flags):
        js = swings_before(t, flags)
        if len(js) == 0:
            return 0
        levels = high[js]
        below = levels[levels < close[t]]
        if len(below) == 0:
            return 0
        L = below.max()
        return int(np.sum(np.abs(levels - L) <= BAND * L))

    def crossed_touch_count(t, close, high, flags, raw):
        # touch count of the crossed level: from the raw value (count x margin),
        # with the crossed level found among swing highs; else the cluster count
        js = swings_before(t, flags)
        if t >= 1 and np.isfinite(raw) and raw > 0 and len(js) > 0:
            cands = np.unique(np.concatenate([close[js], high[js]]))
            cands = cands[(cands >= close[t - 1]) & (cands < close[t])]
            for L in sorted(cands, reverse=True):
                if L <= 0:
                    continue
                for m in ((close[t] - L) / L * 100.0, (close[t] - L) / L):
                    if m <= 0:
                        continue
                    k = raw / m
                    if np.isfinite(k) and round(k) >= 1 and abs(k - round(k)) < 0.05:
                        return float(round(k))
        c = cluster_count(t, close, high, flags)
        return float(c) if c > 0 else np.nan

    # ---------------- 1. situation check ----------------
    n_active = 0
    n_agree = 0
    window_data = []  # (coin, df, close, high, flags, fc, raw)
    for coin in sorted(bars.keys()):
        for w in sorted(bars[coin].keys(), key=lambda s: (len(str(s)), str(s))):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            high = pd.to_numeric(df["high"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            raw = comp_raw(df, "break")
            flags = swing_flags(high)
            regime = df["regime"].astype(str).to_numpy() if "regime" in df.columns else None
            window_data.append((coin, df, close, high, flags, fc, raw))

            for t in range(len(df)):
                if fc[t] == 0:
                    continue
                n_active += 1
                # regime: >= 3 touches of the nearest swing high below the close
                if t >= LOOK:
                    reg_ok = cluster_count(t, close, high, flags) >= MIN_TOUCH
                else:
                    # the 90 bars before are not all in the record (warm-up not recorded)
                    reg_ok = (regime is not None and regime[t] == "mean_reversion")
                brk_ok = np.isfinite(raw[t]) and raw[t] > 0
                if reg_ok and brk_ok and fc[t] > 0:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    main_name = "mean excess 5-bar return of the cases over the coin's mean 5-bar return"
    thr = "confirm: mean > 0 with t >= 2 and touch-count slope > 0; reject: mean < 0 with t <= -2"
    reading = ("Regime touches recomputed from highs (swing = highest of 5 bars, within the 90 bars before, "
               "2 % band around the nearest swing high below the close) where 90 prior bars are in the window, "
               "else read from the recorded regime; the break is the recorded raw break value > 0; "
               "a case's touch count is the raw value divided by the close's margin over the crossed swing-high "
               "level when that gives an integer, else the recomputed cluster count; the t clusters cases by UTC day "
               "(deviations summed per day, with D/(D-1) correction).")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": ("Only %.1f %% of the bars with a non-zero forecast are long bets on a break of a level "
                           "touched 3 or more times, below the 90 %% required." % (100 * agreement)),
            "reading": reading,
        }

    # ---------------- 2. criterion ----------------
    # coin drift: mean 5-bar return on the grid of all its windows
    drift_rets = {}
    for coin, df, close, high, flags, fc, raw in window_data:
        lst = drift_rets.setdefault(coin, [])
        for p in range(0, len(close) - H, H):
            if close[p] > 0 and np.isfinite(close[p]) and np.isfinite(close[p + H]):
                lst.append(close[p + H] / close[p] - 1.0)
    drift = {c: (float(np.mean(v)) if len(v) else np.nan) for c, v in drift_rets.items()}

    excess, days, touches = [], [], []
    for coin, df, close, high, flags, fc, raw in window_data:
        ts = pd.to_datetime(df["timestamp"], utc=True)
        ref = 0.0
        used_cells = set()
        for t in range(len(fc)):
            f = fc[t]
            is_bet = False
            if f > 0:
                if f - ref >= BET_BAND:
                    is_bet = True
                    ref = f
                else:
                    ref = min(ref, f)
            else:
                ref = 0.0
            if not is_bet:
                continue
            cell = t // H
            if cell in used_cells:
                continue
            used_cells.add(cell)
            if t + H >= len(close) or not (close[t] > 0) or not np.isfinite(close[t + H]):
                continue
            d = drift.get(coin, np.nan)
            if not np.isfinite(d):
                continue
            excess.append(close[t + H] / close[t] - 1.0 - d)
            days.append(ts.iloc[t].normalize())
            touches.append(crossed_touch_count(t, close, high, flags, raw[t]))

    excess = np.array(excess, dtype=float)
    touches = np.array(touches, dtype=float)
    n_cases = int(len(excess))
    n_days = int(len(set(days)))
    counts = {"cases": n_cases, "distinct days": n_days}

    mean_ex = float(np.mean(excess)) if n_cases > 0 else None
    tval = None
    if n_cases > 1:
        dev = excess - mean_ex
        s = pd.Series(dev).groupby(pd.Series(days)).sum().to_numpy()
        D = len(s)
        if D > 1:
            var = np.sum(s ** 2) / n_cases ** 2 * D / (D - 1)
            if var > 0:
                tval = float(mean_ex / np.sqrt(var))

    slope = None
    ok = np.isfinite(touches)
    if ok.sum() >= 2 and len(np.unique(touches[ok])) >= 2:
        slope = float(np.polyfit(touches[ok], excess[ok], 1)[0])
    slope_pass = None if slope is None else bool(slope > 0)

    main = {"name": main_name, "value": mean_ex,
            "statistic": ({"name": "t of the mean, cases of a day summed", "value": tval}
                          if tval is not None else None),
            "threshold": thr}
    support = {"name": "slope of excess 5-bar return on touch count", "value": slope, "passed": slope_pass}
    sc = {"agreement": None if agreement is None else float(agreement), "passed": True}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = ("The plan needs at least 30 cases on at least 30 distinct days; there are %d cases on %d days."
                   % (n_cases, n_days))
    elif tval is None:
        status = "inconclusive"
        decided = "The t of the mean excess return could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_ex > 0 and tval >= 2:
        if slope_pass:
            status = "confirmed"
            decided = "The mean excess 5-bar return is above 0 with t >= 2 and the touch-count slope is positive."
        else:
            status = "inconclusive"
            decided = "A confirming t with a touch-count slope at or below 0 (or not measurable) is inconclusive."
    elif mean_ex < 0 and tval <= -2:
        status = "rejected"
        decided = "The mean excess 5-bar return is below 0 with t <= -2: the breaks are reversed."
    else:
        status = "inconclusive"
        decided = "The t of the mean excess 5-bar return lies between -2 and 2."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
