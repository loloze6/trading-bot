import numpy as np
import pandas as pd


def measure(bars):
    H = 18
    BAND = 2.0
    RAW = "debug_info.components.fall_lag2.last_history_value"

    def recompute_raw(close):
        # VolatilityScaledReturnComponent: period 1, vol_period 30, lag 2 (fallback when not recorded)
        r = close.pct_change()
        sd = r.rolling(30, min_periods=30).std()
        return (r / sd).shift(2)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(df["close"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            raw = raw.where(raw.notna(), recompute_raw(close)).values
            active = fc != 0
            n_active += int(active.sum())
            situ = np.where(np.isnan(raw), False, raw < 0)
            n_agree += int((active & situ & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("No active bars: the forecast is never non-zero, so it never acts on the plan's situation "
                           "(a fall two days earlier, short)." if n_active == 0 else
                           "Fewer than 90 % of the bars with a non-zero forecast are short bets on bars where the "
                           "lag-2 vol-scaled one-day return is a fall, as the plan's Fidelity requires."),
            "reading": "Situation taken as the raw lag-2 vol-scaled return below 0 with a negative forecast; regime not part of the check.",
        }

    # ---------- 2. criterion ----------
    cases = []  # (coin, day, excess_short, |forecast|)
    for coin, wins in bars.items():
        # coin's normal 18-bar drift: non-overlapping grid over all its windows
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    grid_rets.append(c[p + H] / c[p] - 1.0)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            c = pd.to_numeric(df["close"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            # bets on the short side: rise of short size >= band from lowest level since last bet
            ref = 0.0
            bet = np.zeros(len(fc), dtype=bool)
            for i, f in enumerate(fc):
                s = -f if f < 0 else 0.0
                if s <= 0:
                    ref = 0.0
                    continue
                if s - ref >= BAND:
                    bet[i] = True
                    ref = s
                else:
                    ref = min(ref, s)
            # once per 18-bar grid cell
            for start in range(0, len(fc), H):
                idx = np.where(bet[start:start + H])[0]
                if len(idx) == 0:
                    continue
                i = start + int(idx[0])
                if i + H >= len(c):
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                ret = c[i + H] / c[i] - 1.0
                excess_short = -(ret - drift)
                day = ts.iloc[i].strftime("%Y-%m-%d") if pd.notna(ts.iloc[i]) else f"{coin}-{w}-{i}"
                cases.append((coin, day, excess_short, abs(fc[i])))

    n_cases = len(cases)
    days = sorted(set(cs[1] for cs in cases))
    n_days = len(days)
    counts = {"cases": n_cases, "distinct case days": n_days}

    mean = None
    t = None
    if n_cases > 0:
        x = np.array([cs[2] for cs in cases])
        mean = float(x.mean())
        dev = x - mean
        day_sum = {}
        for cs, d in zip(cases, dev):
            day_sum[cs[1]] = day_sum.get(cs[1], 0.0) + d
        G = len(day_sum)
        ss = sum(v * v for v in day_sum.values())
        if G > 1 and ss > 0:
            var = ss / (n_cases ** 2) * G / (G - 1)
            t = float(mean / np.sqrt(var))

    # supporting check
    sup_val = None
    sup_pass = None
    if n_cases > 0:
        x = np.array([cs[2] for cs in cases])
        a = np.array([cs[3] for cs in cases])
        med = float(np.median(a))
        big = x[a > med]
        small = x[a <= med]
        if len(big) > 0 and len(small) > 0:
            sup_val = float(big.mean() - small.mean())
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    main = {
        "name": "mean excess short 18-bar return over cases (vs coin's normal 18-bar drift), before costs",
        "value": mean,
        "statistic": {"name": "t clustered by day", "value": t} if t is not None else None,
        "threshold": "confirm if t >= 2 with the supporting check passing; reject if t <= -2",
    }
    support = {"name": "mean excess short return, larger |forecast| half minus smaller half",
               "value": sup_val, "passed": sup_pass}
    reading = ("Cases are the first short bet (short forecast size rising >= 2 points from its lowest since the last bet) "
               "in each 18-bar grid cell of each window, needing a full 18-bar return in the window; drift is the coin's mean "
               "18-bar return on the non-overlapping grid of all its windows; the day-clustered t uses a G/(G-1) correction; "
               "the larger half is |forecast| strictly above the median, the smaller half at or below it.")

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided = (f"The plan's minimum of 30 cases and 30 distinct case days is not reached "
                   f"({n_cases} cases, {n_days} days).")
    elif t is None:
        status = "inconclusive"
        decided = "The clustered t could not be computed, so neither the confirm nor the reject rule is met."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "t >= 2 and the larger falls earn more than the smaller ones (confirm rule)."
    elif t <= -2:
        status = "rejected"
        decided = "t <= -2: the coin rises more than its drift after falls (reject rule)."
    elif t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the larger falls do not earn more than the smaller ones (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "t is between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
