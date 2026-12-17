import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    BAND_PCT = 2.0
    PERIOD = 90
    SIDE = 2
    MIN_DAYS = 30
    BET_BAND = 2.0

    # ---------- helpers ----------
    def get_retest_raw(df):
        col = "debug_info.components.retest.last_history_value"
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").values
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].values):
                d = v
                if isinstance(d, str):
                    try:
                        import json
                        d = json.loads(d)
                    except Exception:
                        d = None
                if isinstance(d, dict):
                    r = d.get("retest")
                    if isinstance(r, dict):
                        x = r.get("last_history_value")
                        try:
                            out[i] = float(x)
                        except (TypeError, ValueError):
                            pass
        return out

    def swing_low_pivots(low):
        n = len(low)
        piv = np.zeros(n, dtype=bool)
        for i in range(SIDE, n - SIDE):
            seg = low[i - SIDE:i + SIDE + 1]
            if np.all(np.isfinite(seg)) and low[i] <= seg.min():
                piv[i] = True
        return piv

    def cluster_count(low, close, piv, t):
        # pivots confirmed by bar t, inside the last PERIOD bars
        lo = t - PERIOD + 1
        hi = t - SIDE
        if lo < 0 or hi < lo:
            return None  # not enough history inside the window
        idx = np.where(piv[lo:hi + 1])[0] + lo
        if len(idx) == 0:
            return 0
        vals = low[idx]
        below = vals[vals < close[t]]
        if len(below) == 0:
            return 0
        level = below.max()
        return int(np.sum(np.abs(vals - level) / level * 100.0 <= BAND_PCT))

    # ---------- situation check ----------
    active_total = 0
    active_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            if len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(df["close"], errors="coerce").values
            low = pd.to_numeric(df["low"], errors="coerce").values
            raw = get_retest_raw(df)
            regime = df["regime"].astype(str).values if "regime" in df.columns else np.array([""] * len(df))
            piv = swing_low_pivots(low)
            for t in np.where(f != 0)[0]:
                active_total += 1
                cc = cluster_count(low, close, piv, t)
                if cc is None:
                    cluster_ok = regime[t] == "mean_reversion"
                else:
                    cluster_ok = cc >= 3
                near_ok = np.isfinite(raw[t]) and raw[t] > 0
                if t >= 5:
                    fall_ok = close[t] < close[t - 5]
                else:
                    fall_ok = near_ok  # fall gate already inside the raw value
                side_ok = f[t] < 0
                if cluster_ok and near_ok and fall_ok and side_ok:
                    active_agree += 1

    agreement = float(active_agree / active_total) if active_total > 0 else 0.0
    passed = active_total > 0 and agreement >= 0.9
    main_name = "mean short-side unusual 5-day move per case"
    thr = "confirm: mean > 0 with t >= 2 and check > 0; reject: mean < 0 with t <= -2"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(active_total)},
            "decided_by": ("Fewer than 90% of the non-zero-forecast bars are short bars where the close sits within 2% "
                           "of a cluster of at least 3 swing lows below it after a 5-day fall."
                           if active_total > 0 else "The forecast is never non-zero, so the plan's situation is never traded."),
            "reading": "The swing-low cluster was recomputed from prices (2-bar pivots, 90 bars, 2% band around the highest pivot low below the close), falling back on the recorded detector slot where a window lacks 90 bars of history.",
        }

    # ---------- coin drift (non-overlapping grid over all windows) ----------
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            c = pd.to_numeric(df["close"], errors="coerce").values
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    rets.append(c[i + H] / c[i] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------- cases ----------
    cases = []  # (day, unusual_short, abs_forecast)
    for coin, wins in bars.items():
        if not np.isfinite(drift.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            n = len(df)
            if n == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            c = pd.to_numeric(df["close"], errors="coerce").values
            trend = df["regime_trend"].astype(str).values
            days = pd.to_datetime(df["timestamp"], utc=True).dt.floor("D").values
            # bets on the short side
            bet = np.zeros(n, dtype=bool)
            ref = 0.0
            prev_side = 0
            for t in range(n):
                side = -1 if f[t] < 0 else (1 if f[t] > 0 else 0)
                if side != -1:
                    ref = 0.0
                    prev_side = side
                    continue
                a = abs(f[t])
                if prev_side != -1:
                    ref = 0.0
                prev_side = -1
                if a - ref >= BET_BAND:
                    bet[t] = True
                    ref = a
                else:
                    ref = min(ref, a)
            # one case per 5-bar grid cell, falling regime only
            for start in range(0, n, H):
                for t in range(start, min(start + H, n)):
                    if bet[t] and trend[t] == "falling":
                        if t + H < n and np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0:
                            r = c[t + H] / c[t] - 1.0
                            u = -(r - drift[coin])
                            cases.append((days[t], u, abs(f[t])))
                        break

    n_cases = len(cases)
    if n_cases > 0:
        cdf = pd.DataFrame(cases, columns=["day", "u", "af"])
        n_days = int(cdf["day"].nunique())
    else:
        cdf = pd.DataFrame(columns=["day", "u", "af"])
        n_days = 0
    counts = {"distinct case days": n_days, "cases": n_cases}
    reading = ("Cases are the forecast's short-side bets (a rise of |forecast| of at least 2 points from its lowest level "
               "since the last bet) on bars whose regime_trend is 'falling', the first per 5-bar grid cell of each window; "
               "the t clusters case deviations by day with a G/(G-1) correction; the larger-forecast half is |forecast| "
               "above the median, the smaller half at or below it.")

    mean_u = float(cdf["u"].mean()) if n_cases > 0 else None
    tval = None
    if n_cases > 1 and n_days > 1:
        dev = cdf["u"] - mean_u
        S = dev.groupby(cdf["day"]).sum().values
        G = len(S)
        var_mean = (G / (G - 1)) * np.sum(S ** 2) / n_cases ** 2
        if var_mean > 0:
            tval = float(mean_u / np.sqrt(var_mean))

    diff = None
    check_pass = None
    if n_cases >= 2:
        med = cdf["af"].median()
        big = cdf.loc[cdf["af"] > med, "u"]
        small = cdf.loc[cdf["af"] <= med, "u"]
        if len(big) > 0 and len(small) > 0:
            diff = float(big.mean() - small.mean())
            check_pass = bool(diff > 0)
        else:
            check_pass = False

    main = {"name": main_name, "value": mean_u,
            "statistic": {"name": "t of the mean, cases of a day summed", "value": tval} if tval is not None else None,
            "threshold": thr}
    sup = {"name": "large-half minus small-half mean unusual move (median |forecast| split)",
           "value": diff, "passed": check_pass}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} distinct case days, below the plan's minimum of 30."
    elif tval is None:
        status = "inconclusive"
        decided = "The t cannot be computed (zero dispersion), so neither the confirm nor the reject rule is met."
    elif mean_u > 0 and tval >= 2:
        if check_pass:
            status = "confirmed"
            decided = "The mean short-side unusual move is positive with t >= 2 and the larger-forecast half beats the smaller half."
        else:
            status = "inconclusive"
            decided = "The mean short-side unusual move is positive with t >= 2 but the supporting check's difference is not above 0."
    elif mean_u < 0 and tval <= -2:
        status = "rejected"
        decided = "The mean short-side unusual move is negative with t <= -2: the price rises after retests of much-tested lows."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
