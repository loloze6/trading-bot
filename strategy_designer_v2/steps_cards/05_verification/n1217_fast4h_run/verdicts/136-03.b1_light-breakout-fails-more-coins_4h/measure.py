import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    BAND = 2.0
    LH = "debug_info.components.light_volume.last_history_value"

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    n_unverifiable = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = d["close"].astype(float)
            high = d["high"].astype(float)
            vol = d["volume"].astype(float)
            prior_high = high.shift(1).rolling(6, min_periods=6).max()
            brk = close > prior_high
            brk_known = prior_high.notna()
            prior_vol = vol.shift(1).rolling(30, min_periods=30).mean()
            vr = vol / prior_vol
            vr_light = vr < 1.0
            vr_known = prior_vol.notna() & (prior_vol > 0)
            if LH in d.columns:
                lh = pd.to_numeric(d[LH], errors="coerce")
                has = lh.notna()
                vr_light = vr_light.where(~has, lh < 0.0)
                vr_known = vr_known | has
            f = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            active = f != 0
            known = brk_known & vr_known
            unv = active & ~known
            n_unverifiable += int(unv.sum())
            act_k = active & known
            n_active += int(act_k.sum())
            n_agree += int((act_k & brk & vr_light & (f < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean unusual short-side 3-bar move after short bets (minus coin drift)"
    thr = "confirm: mean > 0 with day-clustered t >= 2 and check passes; reject: mean < 0 with t <= -2"
    reading = ("Situation bars recomputed per window from prices (close above max high of prior 6 bars; "
               "volume ratio from recorded log value where present, else volume over prior-30-bar mean), "
               "active bars lacking that history excluded from the check; a case is the first short bet "
               "(|forecast| rising >= 2 from its lowest since last short bet, reset at flat/long) in each "
               "3-bar grid cell from each window's first row; t clusters deviations by UTC day with G/(G-1) "
               "correction; the median split sorts cases by |forecast| (ties by time) into the lower half "
               "(heavier) and upper half (lighter); minimum counts unmet give 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars checked": n_active, "active bars agreeing": n_agree,
                       "active bars unverifiable": n_unverifiable},
            "decided_by": ("Fewer than 90% of active bars are short bars of the plan's situation "
                           "(close above prior 6-bar high on volume below prior 30-bar mean)."),
            "reading": reading,
        }

    # ---------- 2. Cases ----------
    cases = []  # (coin, ret, day, absf)
    drift = {}
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = d["close"].astype(float).values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            f = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            n = len(d)
            # grid returns for drift
            for i in range(0, n - H, H):
                if np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0:
                    grid_rets.append(close[i + H] / close[i] - 1.0)
            # bets on the short side
            bet = np.zeros(n, dtype=bool)
            ref = 0.0
            for i in range(n):
                if f[i] < 0:
                    m = -f[i]
                    if m - ref >= BAND:
                        bet[i] = True
                        ref = m
                    else:
                        ref = min(ref, m)
                else:
                    ref = 0.0
            for start in range(0, n, H):
                idx = np.where(bet[start:start + H])[0]
                if len(idx) == 0:
                    continue
                t = start + int(idx[0])
                if t + H >= n:
                    continue
                if not (np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] > 0):
                    continue
                r = close[t + H] / close[t] - 1.0
                coin_cases.append((coin, r, ts.iloc[t].strftime("%Y-%m-%d"), abs(f[t]), ts.iloc[t].value))
        drift[coin] = float(np.mean(grid_rets)) if grid_rets else np.nan
        cases.extend(coin_cases)

    rows = []
    for coin, r, day, af, tv in cases:
        dr = drift.get(coin, np.nan)
        if np.isfinite(dr):
            rows.append((-(r - dr), day, af, tv))
    n_cases = len(rows)
    days = sorted(set(r[1] for r in rows))
    n_days = len(days)
    counts = {"cases": n_cases, "distinct days with cases": n_days}

    def clustered(x, dlist):
        x = np.asarray(x, float)
        n = len(x)
        if n < 2:
            return (float(np.mean(x)) if n else None), None
        mu = x.mean()
        s = pd.Series(x - mu).groupby(np.asarray(dlist)).sum().values
        G = len(s)
        if G < 2:
            return float(mu), None
        se = np.sqrt(G / (G - 1.0) * np.sum(s ** 2)) / n
        return float(mu), (float(mu / se) if se > 0 else None)

    mean_u, t_u = clustered([r[0] for r in rows], [r[1] for r in rows])

    sup_val = None
    sup_pass = None
    if n_cases >= 2:
        srt = sorted(rows, key=lambda r: (r[2], r[3]))
        k = n_cases // 2
        heavier = [r[0] for r in srt[:k]]
        lighter = [r[0] for r in srt[n_cases - k:]] if k > 0 else []
        if heavier and lighter:
            sup_val = float(np.mean(lighter) - np.mean(heavier))
            sup_pass = bool(sup_val >= 0)

    base = {
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": mean_u,
                         "statistic": ({"name": "t of the mean, cases of one day together", "value": t_u}
                                       if t_u is not None else None),
                         "threshold": thr},
        "supporting_check": {"name": "lighter half minus heavier half (split at median |forecast|)",
                             "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "reading": reading,
    }

    if n_cases < 100 or n_days < 60:
        base["status"] = "not observable"
        base["decided_by"] = (f"Minimum counts not reached: {n_cases} cases (need 100) and "
                              f"{n_days} distinct days (need 60).")
        return base

    if t_u is not None and mean_u is not None and mean_u > 0 and t_u >= 2:
        if sup_pass:
            base["status"] = "confirmed"
            base["decided_by"] = "Mean unusual short-side move positive with t >= 2 and the lighter half moves at least as much as the heavier half."
        else:
            base["status"] = "inconclusive"
            base["decided_by"] = "t >= 2 but the supporting check fails (lighter half minus heavier half below 0)."
    elif t_u is not None and mean_u is not None and mean_u < 0 and t_u <= -2:
        base["status"] = "rejected"
        base["decided_by"] = "Mean unusual short-side move negative with t <= -2: price rises against its drift after light-volume breakouts."
    else:
        base["status"] = "inconclusive"
        base["decided_by"] = "t lies between -2 and 2, meeting neither the confirm nor the reject rule."
    return base
