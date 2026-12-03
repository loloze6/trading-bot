import numpy as np
import pandas as pd


def measure(bars):
    LH = "debug_info.components.close_loc.last_history_value"
    HORIZON = 1

    def to_day(ts):
        s = pd.Series(ts)
        if pd.api.types.is_numeric_dtype(s):
            v = s.astype(float)
            mx = np.nanmax(np.abs(v.values)) if len(v) else 0
            unit = "ns" if mx > 1e17 else ("us" if mx > 1e14 else ("ms" if mx > 1e11 else "s"))
            dt = pd.to_datetime(v, unit=unit, utc=True)
        else:
            dt = pd.to_datetime(s, utc=True)
        return dt.dt.floor("D").astype("int64").values

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    rows = []
    for coin in sorted(bars.keys()):
        wins = bars[coin]
        # coin's mean daily return over all its windows
        all_r = []
        prepared = []
        for w in sorted(wins.keys(), key=lambda x: int(str(x).lstrip("w")) if str(x).lstrip("w").isdigit() else str(x)):
            df = wins[w]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            high = df["high"].astype(float).values
            low = df["low"].astype(float).values
            fc = df["forecast"].astype(float).values
            nxt = np.full(len(df), np.nan)
            if len(df) > HORIZON:
                nxt[:-HORIZON] = close[HORIZON:] / close[:-HORIZON] - 1.0
            all_r.append(nxt[np.isfinite(nxt)])

            rng = high - low
            with np.errstate(divide="ignore", invalid="ignore"):
                cl_price = np.where(rng > 0, (close - low) / rng, np.nan)
            if LH in df.columns:
                lh = pd.to_numeric(df[LH], errors="coerce").values.astype(float)
            else:
                lh = np.full(len(df), np.nan)
            recorded = np.isfinite(lh)
            raw = np.where(recorded, lh, cl_price)

            active = np.isfinite(fc) & (fc != 0)
            situation = np.isfinite(raw) & (raw > 0)
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc < 0)).sum())

            trend = df["regime_trend"].astype(str).values
            agit = df["regime_agitation"].astype(str).values
            regime_bar = (trend == "choppy") & (agit == "calm") & recorded
            days = to_day(df["timestamp"])
            prepared.append((fc, nxt, regime_bar, days))
        cat = np.concatenate(all_r) if all_r else np.array([])
        mu = float(np.mean(cat)) if len(cat) else np.nan
        for fc, nxt, regime_bar, days in prepared:
            for i in np.where(regime_bar)[0]:
                if np.isfinite(fc[i]) and np.isfinite(nxt[i]) and np.isfinite(mu):
                    rows.append((days[i], fc[i], nxt[i] - mu))

    agreement = (n_agree / n_active) if n_active > 0 else 1.0
    passed = agreement >= 0.9
    main_name = "size-weighted short excess next-day gain on regime bars"
    thr = "t >= 2 (day-clustered) with supporting check > 0 confirms; t <= -2 rejects"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are short bars with a close above the day's low, as the plan's situation (close location, fading higher closes) requires.",
            "reading": "Situation bars are those with a recorded (or price-recomputed) close location above 0 and a negative forecast; the regime is not part of this check.",
        }

    # ---------- 2. criterion ----------
    reading = ("Regime bars are bars with regime_trend 'choppy' and regime_agitation 'calm' where close_loc is recorded and the next close in the same window exists; "
               "short size is -forecast; the day-clustered t sums each day's deviations from the mean (with D/(D-1) correction); "
               "thirds are equal-count rank splits by short size (stable sort), and the supporting check uses the unweighted short excess gain -(r - coin mean).")
    if rows:
        arr = np.array(rows, dtype=float)
        days = arr[:, 0]
        size = -arr[:, 1]
        excess = arr[:, 2]
    else:
        days = size = excess = np.array([])
    gain = -excess
    x = (size / 10.0) * gain
    n = len(x)
    n_days = int(len(np.unique(days))) if n else 0

    mean = float(np.mean(x)) if n else None
    t = None
    if n > 0 and n_days > 1:
        dev = x - np.mean(x)
        s = pd.Series(dev).groupby(days).sum().values
        se = np.sqrt(n_days / (n_days - 1) * np.sum(s ** 2)) / n
        t = float(mean / se) if se > 0 else None

    diff = None
    k = [0, 0, 0]
    if n >= 3:
        order = np.argsort(size, kind="mergesort")
        parts = np.array_split(order, 3)
        k = [len(p) for p in parts]
        bottom, top = parts[0], parts[2]
        diff = float(np.mean(gain[top]) - np.mean(gain[bottom]))
    sup_pass = (diff is not None) and (diff > 0)

    counts = {"regime bars": int(n), "distinct days": n_days,
              "bars in bottom third": int(k[0]), "bars in middle third": int(k[1]), "bars in top third": int(k[2])}

    if n < 100:
        status, dec = "not observable", f"Only {n} regime bars, below the plan's minimum of 100."
    elif n_days < 60:
        status, dec = "not observable", f"Regime bars fall on only {n_days} distinct days, below the plan's minimum of 60."
    elif min(k) < 30:
        status, dec = "not observable", f"A third holds only {min(k)} bars, below the plan's minimum of 30."
    elif t is not None and t >= 2 and sup_pass:
        status, dec = "confirmed", "The main measure's t is at least 2 and the top-minus-bottom third difference is above 0."
    elif t is not None and t <= -2:
        status, dec = "rejected", "The main measure's t is at most -2: high closes are followed by rises beyond the drift."
    elif t is not None and t >= 2:
        status, dec = "inconclusive", "The main measure's t is at least 2 but the supporting check fails (difference not above 0)."
    else:
        status, dec = "inconclusive", "The main measure's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {"name": main_name, "value": mean,
                         "statistic": ({"name": "t of the mean, cases of one day summed", "value": t} if t is not None else None),
                         "threshold": thr},
        "supporting_check": {"name": "short excess gain, top third minus bottom third by short size",
                             "value": diff, "passed": (bool(sup_pass) if diff is not None else None)},
        "counts": counts,
        "decided_by": dec,
        "reading": reading,
    }
