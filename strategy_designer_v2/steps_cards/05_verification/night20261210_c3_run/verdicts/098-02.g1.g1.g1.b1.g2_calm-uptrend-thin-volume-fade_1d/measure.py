import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 2
    COMP = "thin_volume"

    def _comp_raw(df):
        """Raw value of the 'thin_volume' component (log volume ratio), from the record when present."""
        col = "debug_info.components.%s.last_history_value" % COMP
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].to_numpy()):
                d = v
                if isinstance(d, str):
                    try:
                        d = json.loads(d)
                    except Exception:
                        d = None
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, dict):
                        x = c.get("last_history_value")
                        try:
                            out[i] = float(x)
                        except (TypeError, ValueError):
                            pass
        return out

    def _recompute_vr(df):
        """log(volume[t] / mean(volume[t-20..t-1])) inside the window."""
        vol = pd.to_numeric(df["volume"], errors="coerce").astype(float)
        prior = vol.shift(1).rolling(20, min_periods=20).mean()
        with np.errstate(divide="ignore", invalid="ignore"):
            vr = np.log(vol / prior)
        vr = vr.replace([np.inf, -np.inf], np.nan)
        return vr.to_numpy(dtype=float)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _comp_raw(df)
            rec = _recompute_vr(df)
            vr = np.where(np.isfinite(raw), raw, rec)
            active = np.isfinite(f) & (f != 0)
            n_active += int(active.sum())
            situ = np.isfinite(vr) & (vr < 0)
            n_agree += int((active & situ & (f < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "mean excess 2-bar fall after short forecasts (vs coin's mean 2-bar return)"
    main_thr = "confirm t >= 2 (with thinner-minus-thicker > 0); reject t <= -2; otherwise inconclusive"
    sup_name = "mean excess fall, thinner half minus thicker half (split at median |forecast|)"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Fewer than 90% of bars with a non-zero forecast are light-volume bars "
                          "(log volume ratio vs prior 20-day mean below 0) with a short forecast.",
            "reading": "none",
        }

    # ---------- 2. criterion ----------
    # coin's mean 2-bar return over all windows (non-overlapping grid)
    coin_mean = {}
    grids = {}
    for coin, wins in bars.items():
        allr = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            idx = np.arange(0, len(df) - H, H)
            r = c[idx + H] / c[idx] - 1.0
            ok = np.isfinite(r)
            allr.extend(r[ok].tolist())
            grids[(coin, w)] = (idx, r, f[idx], ts.iloc[idx].dt.floor("D").to_numpy())
        coin_mean[coin] = float(np.mean(allr)) if len(allr) else np.nan

    xs, absf, days = [], [], []
    for (coin, w), (idx, r, fg, dg) in grids.items():
        mu = coin_mean[coin]
        for k in range(len(idx)):
            if np.isfinite(fg[k]) and fg[k] < 0 and np.isfinite(r[k]) and np.isfinite(mu):
                xs.append(-(r[k] - mu))
                absf.append(abs(fg[k]))
                days.append(dg[k])

    xs = np.array(xs, dtype=float)
    absf = np.array(absf, dtype=float)
    n = len(xs)
    n_days = int(len(pd.unique(pd.Series(days)))) if n else 0
    counts = {"cases": int(n), "distinct days": n_days}

    reading = ("Cases are all grid bars (positions 0,2,4,... of each window) with forecast < 0, not further filtered "
               "by regime; the day-clustered SE is sqrt(G/(G-1) * sum over days of (summed deviations)^2) / n; "
               "the thinner half is |forecast| strictly above the median, the thicker half at or below it; "
               "the plan's 'fewer than 30 cases or 30 days' rule is treated as the minimum count (not observable).")

    mean_x = float(np.mean(xs)) if n else None
    t = None
    if n >= 2 and n_days >= 2:
        dev = pd.Series(xs - mean_x).groupby(pd.Series(days)).sum().to_numpy()
        G = len(dev)
        var = (G / (G - 1)) * float(np.sum(dev ** 2)) / (n ** 2)
        se = np.sqrt(var)
        t = float(mean_x / se) if se > 0 else None

    diff = None
    if n >= 2:
        med = float(np.median(absf))
        thin = xs[absf > med]
        thick = xs[absf <= med]
        if len(thin) and len(thick):
            diff = float(np.mean(thin) - np.mean(thick))
    sup_pass = None if diff is None else bool(diff > 0)

    main = {"name": main_name, "value": mean_x,
            "statistic": None if t is None else {"name": "day-clustered t", "value": t},
            "threshold": main_thr}
    sup = {"name": sup_name, "value": diff, "passed": sup_pass}
    sc = {"agreement": None if agreement is None else float(agreement), "passed": True}

    if n < 30 or n_days < 30:
        return {"status": "not observable", "situation_check": sc, "main_measure": main,
                "supporting_check": sup, "counts": counts,
                "decided_by": "Minimum not reached: fewer than 30 cases or cases on fewer than 30 distinct days.",
                "reading": reading}

    if t is None:
        status, dec = "inconclusive", "The day-clustered t could not be computed, so neither rule is met."
    elif t >= 2 and sup_pass:
        status, dec = "confirmed", "Mean excess fall has t >= 2 and the thinner-minus-thicker difference is positive."
    elif t >= 2:
        status, dec = "inconclusive", "t >= 2 but the thinner-minus-thicker difference is at or below 0."
    elif t <= -2:
        status, dec = "rejected", "Mean excess fall has t <= -2: light-volume days are followed by a rise above drift."
    else:
        status, dec = "inconclusive", "The t of the mean excess fall is between -2 and 2."

    return {"status": status, "situation_check": sc, "main_measure": main,
            "supporting_check": sup, "counts": counts, "decided_by": dec, "reading": reading}
