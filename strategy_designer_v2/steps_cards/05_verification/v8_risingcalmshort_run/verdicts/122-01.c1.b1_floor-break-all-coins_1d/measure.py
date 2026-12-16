import numpy as np
import pandas as pd


def measure(bars):
    H = 20          # horizon in bars (plan)
    HB = 2          # bounce horizon in bars (plan)
    LOOK = 20       # prior bars for the floor (plan: lowest low of the 20 prior bars)
    BAND = 2.0      # bet band, forecast points (forecast.md 7 default)
    MIN_CASES = 20
    MIN_DAYS = 15

    def _f(x):
        if x is None:
            return None
        try:
            x = float(x)
        except Exception:
            return None
        return None if not np.isfinite(x) else x

    # ---------- prepare frames ----------
    frames = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy().reset_index(drop=True)
            d["timestamp"] = pd.to_datetime(d["timestamp"], utc=True)
            for c in ("open", "high", "low", "close", "forecast"):
                if c in d.columns:
                    d[c] = pd.to_numeric(d[c], errors="coerce")
            frames[(coin, w)] = d

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    n_active_unchecked = 0
    for (coin, w), d in frames.items():
        prior_low = d["low"].shift(1).rolling(LOOK, min_periods=LOOK).min()
        brk = d["close"] < prior_low
        computable = prior_low.notna()
        f = d["forecast"]
        active = f.notna() & (f != 0)
        # active bars whose 20 prior bars are not in the window cannot be checked
        n_active_unchecked += int((active & ~computable).sum())
        chk = active & computable
        n_active += int(chk.sum())
        n_agree += int((chk & brk & (f < 0)).sum())
        d["_break"] = brk & computable

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    reading = ("Situation computed from prices as close below the minimum low of the 20 prior bars of the same window, "
               "active bars lacking 20 prior bars in their window are left out of the agreement; cases are bets "
               "(a rise of the short forecast of at least 2 points from its lowest level since the last bet, from 0 "
               "after a flat) on break bars with regime_trend 'rising' and regime_agitation 'calm', the first per "
               "20-bar grid cell from each window's first row, with 20 bars ahead in the window; normal drifts are "
               "each coin's mean non-overlapping 20- and 2-bar returns over all its windows; the weighted t sums "
               "each day's weighted deviations; the bounce is the unweighted mean 2-bar excess return, unsigned.")

    main_name = "|forecast|-weighted mean short-side excess 20-bar return (return minus coin's 20-bar drift, signed short)"
    main_thr = "confirm: > 0 with t >= 2 (and bounce > 0); reject: < 0 with t <= -2; otherwise inconclusive"
    sup_name = "mean 2-bar return after cases minus coin's normal 2-bar drift (bounce) > 0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": _f(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars checked": n_active, "active bars on break bars short": n_agree,
                       "active bars not checkable": n_active_unchecked},
            "decided_by": ("Fewer than 90% of the active forecast bars are short bars where the close is under the "
                           "lowest low of the 20 prior bars, so the config does not trade the plan's situation."),
            "reading": reading,
        }

    # ---------- normal drifts per coin ----------
    def grid_rets(d, h):
        c = d["close"].values
        out = []
        for i in range(0, len(c) - h, h):
            a, b = c[i], c[i + h]
            if np.isfinite(a) and np.isfinite(b) and a > 0:
                out.append(b / a - 1.0)
        return out

    drift20, drift2 = {}, {}
    coins = sorted(set(k[0] for k in frames))
    for coin in coins:
        r20, r2 = [], []
        for (c, w), d in frames.items():
            if c != coin:
                continue
            r20 += grid_rets(d, H)
            r2 += grid_rets(d, HB)
        drift20[coin] = float(np.mean(r20)) if r20 else np.nan
        drift2[coin] = float(np.mean(r2)) if r2 else np.nan

    # ---------- cases ----------
    cases = []
    for (coin, w), d in frames.items():
        f = d["forecast"].fillna(0.0).values
        close = d["close"].values
        rt = d["regime_trend"].astype(str).values if "regime_trend" in d.columns else np.array([""] * len(d))
        ra = d["regime_agitation"].astype(str).values if "regime_agitation" in d.columns else np.array([""] * len(d))
        brk = d["_break"].values
        n = len(d)
        low_level = 0.0
        bet = np.zeros(n, dtype=bool)
        for i in range(n):
            if f[i] < 0:
                lvl = -f[i]
                low_level = min(low_level, lvl)
                if lvl - low_level >= BAND:
                    bet[i] = True
                    low_level = lvl
            else:
                low_level = 0.0
        taken = set()
        for i in range(n):
            if not bet[i]:
                continue
            if not (brk[i] and rt[i] == "rising" and ra[i] == "calm"):
                continue
            cell = i // H
            if cell in taken:
                continue
            if i + H >= n:
                continue
            c0, c20, c2 = close[i], close[i + H], close[i + HB]
            if not (np.isfinite(c0) and np.isfinite(c20) and np.isfinite(c2) and c0 > 0):
                continue
            if not (np.isfinite(drift20[coin]) and np.isfinite(drift2[coin])):
                continue
            taken.add(cell)
            r20 = c20 / c0 - 1.0
            r2 = c2 / c0 - 1.0
            cases.append({
                "day": d["timestamp"].iloc[i].normalize(),
                "w": abs(f[i]),
                "v": -(r20 - drift20[coin]),
                "b": r2 - drift2[coin],
            })

    n_cases = len(cases)
    n_days = len(set(c["day"] for c in cases))
    counts = {"cases": n_cases, "distinct days": n_days}

    value = None
    tval = None
    bounce = None
    if n_cases > 0:
        cdf = pd.DataFrame(cases)
        W = cdf["w"].sum()
        if W > 0:
            m = float((cdf["w"] * cdf["v"]).sum() / W)
            value = m
            dev = (cdf["w"] * (cdf["v"] - m)).groupby(cdf["day"]).sum()
            nd = len(dev)
            if nd > 1:
                se = np.sqrt((dev ** 2).sum() * nd / (nd - 1)) / W
                tval = float(m / se) if se > 0 else None
        bounce = float(cdf["b"].mean())

    bounce_pass = (bounce is not None and bounce > 0)
    stat = {"name": "t of weighted mean, cases summed per day", "value": _f(tval)} if tval is not None else None
    main = {"name": main_name, "value": _f(value), "statistic": stat, "threshold": main_thr}
    sup = {"name": sup_name, "value": _f(bounce), "passed": bool(bounce_pass) if bounce is not None else None}
    sit = {"agreement": _f(agreement), "passed": True}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"Minimum counts not reached: {n_cases} cases (need 20) on {n_days} distinct days (need 15).")
    elif value is None or tval is None:
        status = "inconclusive"
        decided = "The weighted measure or its t could not be computed, so neither confirm nor reject rule is met."
    elif value > 0 and tval >= 2:
        if bounce_pass:
            status = "confirmed"
            decided = "Weighted short-side excess 20-bar move above 0 with t >= 2 and the 2-bar excess return above 0."
        else:
            status = "inconclusive"
            decided = "Confirming main measure (> 0, t >= 2) but no 2-bar bounce, which the plan calls inconclusive."
    elif value < 0 and tval <= -2:
        status = "rejected"
        decided = "Weighted short-side excess 20-bar move below 0 with t <= -2: the coin rises more than its drift after breaks."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (or sign and t disagree), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
