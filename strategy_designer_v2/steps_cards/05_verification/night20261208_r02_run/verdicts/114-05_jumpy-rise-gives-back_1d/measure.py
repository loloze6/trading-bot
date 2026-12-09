import numpy as np
import pandas as pd


def measure(bars):
    H = 14
    MIN_DAYS = 150
    RAW = "debug_info.components.jump_share.last_history_value"

    def to_days(ts):
        s = pd.Series(ts)
        if pd.api.types.is_numeric_dtype(s):
            v = s.astype("float64")
            mx = np.nanmax(np.abs(v.values)) if len(v) else 0
            unit = "s" if mx < 1e11 else ("ms" if mx < 1e14 else ("us" if mx < 1e17 else "ns"))
            d = pd.to_datetime(v, unit=unit, utc=True)
        else:
            d = pd.to_datetime(s, utc=True)
        return d.dt.strftime("%Y-%m-%d").values

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0 or "forecast" not in df.columns:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce")
            raw = pd.to_numeric(df[RAW], errors="coerce") if RAW in df.columns else pd.Series(np.nan, index=df.index)
            active = f.notna() & (f != 0)
            situ = raw.notna() & (raw > 0)
            n_active += int(active.sum())
            n_agree += int((active & situ & (f < 0)).sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "weighted mean unusual 14-bar give-back (short direction), weight abs(forecast)"
    threshold = "confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2; else inconclusive; at least 150 distinct days"
    reading = ("Situation = raw TopGainsShareOfRise value > 0 (a positive 28-day gain) with forecast < 0 on active bars; "
               "normal drift = the coin's mean 14-bar return on the 0,14,28,... grid of all its windows; "
               "t = weighted mean over its standard error with weighted deviations summed per UTC day (n_days/(n_days-1) correction); "
               "thirds = cases sorted by abs(forecast), floor(n/3) cases in the top and bottom thirds, unweighted means.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"independent cases (distinct days)": None, "active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars where the 28-day "
                           "top-gains share is positive (a rise carried by its largest up days), as the Fidelity states."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    vals, wts, days, absf = [], [], [], []
    for coin, wins in bars.items():
        # normal drift of the coin over all its windows
        drift_rets = []
        per_win = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            f = pd.to_numeric(df["forecast"], errors="coerce").values.astype(float)
            d = to_days(df["timestamp"])
            n = len(c)
            for t in range(0, n - H, H):
                if np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0:
                    drift_rets.append(c[t + H] / c[t] - 1.0)
            per_win.append((c, f, d))
        if not drift_rets:
            continue
        drift = float(np.mean(drift_rets))
        for c, f, d in per_win:
            n = len(c)
            for t in range(0, n - H, H):
                if not (np.isfinite(f[t]) and f[t] < 0):
                    continue
                if not (np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0):
                    continue
                r = c[t + H] / c[t] - 1.0
                vals.append(-(r - drift))
                wts.append(abs(f[t]))
                days.append(d[t])
                absf.append(abs(f[t]))

    vals = np.array(vals, float)
    wts = np.array(wts, float)
    absf = np.array(absf, float)
    n_cases = int(len(vals))
    n_days = int(len(set(days)))

    mean = None
    tval = None
    if n_cases > 0 and wts.sum() > 0:
        W = wts.sum()
        mean = float(np.sum(wts * vals) / W)
        dev = pd.Series(wts * (vals - mean) / W).groupby(np.array(days)).sum().values
        if n_days > 1:
            var = float(np.sum(dev ** 2)) * n_days / (n_days - 1)
            se = np.sqrt(var)
            tval = float(mean / se) if se > 0 else None

    sup_val = None
    sup_pass = None
    if n_cases >= 3:
        order = np.argsort(absf, kind="mergesort")
        k = n_cases // 3
        bottom = vals[order[:k]]
        top = vals[order[-k:]]
        sup_val = float(np.mean(top) - np.mean(bottom))
        sup_pass = bool(sup_val > 0)

    counts = {"independent cases (distinct days)": n_days, "grid cases": n_cases}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Fewer than 150 independent cases: {n_days} distinct days carry grid bars with a negative forecast."
    elif mean is not None and tval is not None and mean > 0 and tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The weighted mean unusual give-back is above 0 with t >= 2 and the top third minus bottom third is above 0."
    elif mean is not None and tval is not None and mean < 0 and tval <= -2:
        status = "rejected"
        decided = "The weighted mean unusual give-back is below 0 with t <= -2: jumpy gains rose more than their drift afterwards."
    elif mean is not None and tval is not None and tval >= 2 and not sup_pass:
        status = "inconclusive"
        decided = "t >= 2 but the supporting check fails (top third minus bottom third not above 0)."
    else:
        status = "inconclusive"
        decided = "t is between -2 and 2 (or cannot be computed), meeting neither the confirm nor the reject rule."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean,
            "statistic": {"name": "ordinary t of the weighted mean, cases summed per day", "value": tval} if tval is not None else None,
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean give-back, top third abs(forecast) minus bottom third",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
