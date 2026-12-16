import numpy as np
import pandas as pd


def measure(bars):
    H = 20
    H2 = 2
    BAND = 2.0
    LOOK = 20

    # ---------- helpers ----------
    def grid_returns(close, h):
        c = np.asarray(close, dtype=float)
        out = []
        for p in range(0, len(c) - h, h):
            a, b = c[p], c[p + h]
            if np.isfinite(a) and np.isfinite(b) and a != 0:
                out.append(b / a - 1.0)
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            low = pd.to_numeric(d["low"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            prev_min = low.shift(1).rolling(LOOK, min_periods=LOOK).min()
            brk = pd.Series(np.where(prev_min.isna(), np.nan,
                                     (close < prev_min).astype(float)))
            # "while X": a break on this bar or on one of the 19 bars before it (the 20-bar hold)
            any_brk = brk.fillna(0).rolling(H, min_periods=1).max()
            any_nan = brk.isna().astype(float).rolling(H, min_periods=1).max()
            for i in range(len(d)):
                f = fc.iloc[i]
                if f == 0:
                    continue
                in_sit = any_brk.iloc[i] > 0
                if not in_sit and any_nan.iloc[i] > 0:
                    continue  # cannot be determined from the recorded bars
                n_active += 1
                if in_sit and f < 0:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "forecast-weighted mean short unusual 20-bar move of break bets"
    threshold = "confirm: mean > 0 with t >= 2 and bounce check passes; reject: mean < 0 with t <= -2"
    reading = ("Situation = a close below the lowest low of the 20 prior bars on this bar or within the 19 bars before "
               "(the 20-bar hold), bars without enough history left out; cases = short bets (rise of the short forecast "
               ">= 2 points from its lowest level since the last bet) on bars whose recorded regime is rising and calm, "
               "the first per 20-bar grid cell of each window; the bounce check is the unweighted mean over the same "
               "cases; the plan's under-30 rule is applied as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars agreeing": int(n_agree)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars on or within 20 bars "
                           "after a close below the prior 20-bar lowest low, so the config does not do what the "
                           "Fidelity's situation and short side say."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    cases = []  # (day, weight, unusual20, unusual2 or nan)
    for coin, wins in bars.items():
        g20, g2 = [], []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values
            g20 += grid_returns(c, H)
            g2 += grid_returns(c, H2)
        drift20 = float(np.mean(g20)) if g20 else np.nan
        drift2 = float(np.mean(g2)) if g2 else np.nan

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            c = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            rt = d["regime_trend"].astype(str).values
            ra = d["regime_agitation"].astype(str).values
            ref = 0.0
            taken = set()
            n = len(d)
            for i in range(n):
                f = fc[i]
                s = -f if f < 0 else 0.0
                bet = False
                if f >= 0:
                    ref = 0.0
                else:
                    if s - ref >= BAND:
                        bet = True
                        ref = s
                    else:
                        ref = min(ref, s)
                if not bet:
                    continue
                if not (rt[i] == "rising" and ra[i] == "calm"):
                    continue
                cell = i // H
                if cell in taken:
                    continue
                taken.add(cell)
                if i + H >= n or not np.isfinite(c[i]) or not np.isfinite(c[i + H]) or c[i] == 0 \
                        or not np.isfinite(drift20):
                    continue
                r20 = c[i + H] / c[i] - 1.0
                u20 = -(r20 - drift20)
                if i + H2 < n and np.isfinite(c[i + H2]) and np.isfinite(drift2):
                    u2 = (c[i + H2] / c[i] - 1.0) - drift2
                else:
                    u2 = np.nan
                day = ts.iloc[i].strftime("%Y-%m-%d") if pd.notna(ts.iloc[i]) else f"{coin}-{w}-{i}"
                cases.append((day, abs(float(f)), float(u20), float(u2)))

    n_cases = len(cases)
    days = sorted(set(cs[0] for cs in cases))
    n_days = len(days)

    mean_w = None
    t_val = None
    if n_cases > 0:
        wts = np.array([cs[1] for cs in cases])
        u = np.array([cs[2] for cs in cases])
        sw = wts.sum()
        if sw > 0:
            mean_w = float((wts * u).sum() / sw)
            dev = pd.Series(wts * (u - mean_w)).groupby([cs[0] for cs in cases]).sum().values
            G = len(dev)
            if G > 1:
                se = np.sqrt(G / (G - 1.0) * np.sum(dev ** 2)) / sw
                t_val = float(mean_w / se) if se > 0 else None

    u2s = np.array([cs[3] for cs in cases], dtype=float) if n_cases else np.array([])
    u2s = u2s[np.isfinite(u2s)]
    bounce = float(np.mean(u2s)) if len(u2s) else None
    bounce_pass = (bounce > 0) if bounce is not None else None

    counts = {"cases": int(n_cases), "distinct days": int(n_days)}
    main = {"name": main_name, "value": mean_w,
            "statistic": None if t_val is None else {"name": "t of the weighted mean, cases of a day summed",
                                                     "value": t_val},
            "threshold": threshold}
    support = {"name": "mean 2-bar return minus 2-bar drift (bounce) > 0", "value": bounce,
               "passed": None if bounce_pass is None else bool(bounce_pass)}
    sc = {"agreement": float(agreement), "passed": True}

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided = f"The plan's minimum of 30 cases on 30 distinct days is not reached ({n_cases} cases, {n_days} days)."
    elif mean_w is None or t_val is None:
        status = "inconclusive"
        decided = "The weighted mean or its t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_w > 0 and t_val >= 2:
        if bounce_pass:
            status = "confirmed"
            decided = "The weighted mean short unusual move is above 0 with t >= 2 and the bounce check passes."
        else:
            status = "inconclusive"
            decided = "The main measure has t >= 2 but the bounce check fails, which the plan calls inconclusive."
    elif mean_w < 0 and t_val <= -2:
        status = "rejected"
        decided = "The weighted mean short unusual move is below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (or the sign and t disagree), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
