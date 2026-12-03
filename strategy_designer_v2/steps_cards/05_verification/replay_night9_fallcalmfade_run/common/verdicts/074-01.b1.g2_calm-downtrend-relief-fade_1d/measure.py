import numpy as np
import pandas as pd


def measure(bars):
    RAW = "debug_info.components.depth.last_history_value"

    # ---------- 1. Situation check: an up close after >= 2 down closes, on the short side ----------
    n_active = 0
    n_agree = 0
    n_unverifiable = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            c = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            f = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            n = len(d)
            for t in range(n):
                if f[t] == 0:
                    continue
                if t < 3:
                    # the run before the up day cannot be seen inside this window
                    n_unverifiable += 1
                    continue
                n_active += 1
                up = c[t] > c[t - 1]
                down1 = c[t - 1] < c[t - 2]
                down2 = c[t - 2] < c[t - 3]
                if up and down1 and down2 and f[t] < 0:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading = ("Situation checked from closes inside each window (close > previous close, and the two closes before each "
               "below their predecessor), active bars in a window's first 3 rows left out as unverifiable; next-day return "
               "inside the window; the coin's mean daily return over all its windows; t clusters the cases of one calendar "
               "day (deviations summed per day, days as units); case-days = distinct UTC days with a case; slope by "
               "ordinary least squares of the short-signed excess on the raw depth value.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active), "active bars unverifiable": int(n_unverifiable)},
            "decided_by": ("Fewer than 90% of active bars are up closes after at least 2 down closes with a short "
                           "forecast" if n_active > 0 else "No active bar could be checked against the plan's situation."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    xs, raws, days = [], [], []
    for coin, wins in bars.items():
        # coin's mean daily return over all windows
        all_r = []
        for w, df in wins.items():
            if df is None or len(df) < 2:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            r = c[1:] / c[:-1] - 1.0
            all_r.append(r[np.isfinite(r)])
        if not all_r:
            continue
        all_r = np.concatenate(all_r)
        if len(all_r) == 0:
            continue
        mu = float(np.mean(all_r))

        for w, df in wins.items():
            if df is None or len(df) < 2:
                continue
            d = df.reset_index(drop=True)
            c = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            f = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            raw = (pd.to_numeric(d[RAW], errors="coerce").to_numpy(dtype=float)
                   if RAW in d.columns else np.full(len(d), np.nan))
            ts = pd.to_datetime(d["timestamp"], utc=True).dt.floor("D")
            for t in range(len(d) - 1):
                if not (f[t] < 0):
                    continue
                r = c[t + 1] / c[t] - 1.0
                if not np.isfinite(r):
                    continue
                xs.append(-(r - mu))
                raws.append(raw[t])
                days.append(ts.iloc[t])

    xs = np.asarray(xs, dtype=float)
    raws = np.asarray(raws, dtype=float)
    n_cases = int(len(xs))
    day_series = pd.Series(days, dtype="datetime64[ns, UTC]") if n_cases else pd.Series([], dtype="datetime64[ns, UTC]")
    n_days = int(day_series.nunique()) if n_cases else 0

    mean = float(np.mean(xs)) if n_cases > 0 else None
    tstat = None
    if n_cases > 0 and n_days >= 2:
        dev = pd.Series(xs - mean).groupby(day_series.values).sum().to_numpy()
        se = np.sqrt(n_days / (n_days - 1) * np.sum(dev ** 2)) / n_cases
        if se > 0:
            tstat = float(mean / se)

    slope = None
    m = np.isfinite(raws) & np.isfinite(xs)
    if m.sum() >= 3 and np.var(raws[m]) > 0:
        slope = float(np.polyfit(raws[m], xs[m], 1)[0])
    slope_pass = None if slope is None else bool(slope > 0)

    counts = {"case-days": n_days, "cases": n_cases}

    if n_days < 30:
        status = "not observable"
        decided_by = f"Only {n_days} case-days, fewer than the plan's minimum of 30."
    elif mean is not None and tstat is not None and mean > 0 and tstat >= 2 and slope_pass:
        status = "confirmed"
        decided_by = "The main mean is positive with t >= 2 over at least 30 case-days, and the supporting slope is above 0."
    elif mean is not None and tstat is not None and mean < 0 and tstat <= -2:
        status = "rejected"
        decided_by = "The main mean is negative with t <= -2 over at least 30 case-days."
    else:
        status = "inconclusive"
        if tstat is not None and mean > 0 and tstat >= 2:
            decided_by = "A confirming t whose supporting slope is not positive."
        else:
            decided_by = "The t lies between -2 and 2 (or cannot be computed) with at least 30 case-days."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": "mean short-signed next-day excess return on short bars",
            "value": mean,
            "statistic": None if tstat is None else {"name": "t of the mean, cases of one day pooled", "value": tstat},
            "threshold": "confirm: mean > 0 with t >= 2 over >= 30 case-days; reject: mean < 0 with t <= -2 over >= 30 case-days",
        },
        "supporting_check": {
            "name": "slope of short-signed excess return on raw depth value",
            "value": slope,
            "passed": slope_pass,
        },
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
