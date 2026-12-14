import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    RAW = "debug_info.components.scaled_up_day.last_history_value"

    # ---------- 1. Situation check: up day (raw scaled rise > 0), short side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            ret1 = close / close.shift(1) - 1.0  # inside the window only
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)
            # up day from the raw component; where not recorded, from the prices
            up = pd.Series(np.where(raw.notna(), raw > 0,
                                    np.where(ret1.notna(), ret1 > 0, False)),
                           index=d.index).astype(bool)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & up & (fc < 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "size-weighted excess decline |forecast| x -(r3 - coin's mean 3-bar return)"
    threshold = "confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2"
    sup_name = "OLS slope of -(r3 - drift) on |forecast|"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None,
                             "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are up days "
                           "(raw scaled rise > 0) with a negative forecast, the short the plan's "
                           "Fidelity expects." if n_active > 0 else
                           "The record has no bar with a non-zero forecast, so the plan's situation cannot be matched."),
            "reading": "An up day is a bar whose recorded raw component is above 0 (the close-to-close return when it is not recorded); the expected side is short.",
        }

    # ---------- 2. Criterion ----------
    # Coin drift: mean of non-overlapping 3-bar returns on each window's grid, over all windows
    grids = {}
    drift = {}
    for coin, wins in bars.items():
        allr = []
        grids[coin] = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy()
            n = len(d)
            pos = np.arange(0, n - H, H)
            for p in pos:
                r3 = close[p + H] / close[p] - 1.0 if close[p] and np.isfinite(close[p]) else np.nan
                if np.isfinite(r3):
                    allr.append(r3)
            grids[coin].append((d, pos, close))
        drift[coin] = float(np.mean(allr)) if allr else np.nan

    xs, ys, vals, days = [], [], [], []
    for coin, items in grids.items():
        if not np.isfinite(drift.get(coin, np.nan)):
            continue
        for d, pos, close in items:
            fc = pd.to_numeric(d["forecast"], errors="coerce").to_numpy()
            rt = d["regime_trend"].astype(str).to_numpy()
            ra = d["regime_agitation"].astype(str).to_numpy()
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            for p in pos:
                f = fc[p]
                if not (np.isfinite(f) and f < 0):
                    continue
                if not (rt[p] == "falling" and ra[p] == "agitated"):
                    continue
                if not (np.isfinite(close[p]) and np.isfinite(close[p + H]) and close[p] != 0):
                    continue
                r3 = close[p + H] / close[p] - 1.0
                y = -(r3 - drift[coin])
                x = abs(f)
                xs.append(x)
                ys.append(y)
                vals.append(x * y)
                days.append(ts.iloc[p].normalize() if pd.notna(ts.iloc[p]) else None)

    n_cases = len(vals)
    valid_days = [dd for dd in days if dd is not None]
    n_days = len(set(valid_days))

    mean_val = float(np.mean(vals)) if n_cases > 0 else None

    t_val = None
    if n_cases > 0:
        s = pd.Series(vals, index=pd.Index(days, dtype=object))
        s = s[[dd is not None for dd in days]]
        daysum = s.groupby(level=0).sum().to_numpy()
        nd = len(daysum)
        if nd > 1:
            sd = np.std(daysum, ddof=1)
            if sd > 0:
                t_val = float(np.mean(daysum) / (sd / np.sqrt(nd)))

    slope = None
    if n_cases > 1:
        x = np.asarray(xs, float)
        y = np.asarray(ys, float)
        vx = np.sum((x - x.mean()) ** 2)
        if vx > 0:
            slope = float(np.sum((x - x.mean()) * (y - y.mean())) / vx)
    slope_pass = None if slope is None else bool(slope > 0)

    counts = {"cases": int(n_cases), "distinct days": int(n_days)}
    reading = ("The main measure's mean is the plain mean over cases while its t is the ordinary t of the "
               "per-day sums of case values; cases are grid bars (positions 0,3,6,... of each window) read "
               "as falling and agitated in the record with forecast < 0 and a full 3-bar return inside the "
               "window; the drift is each coin's mean non-overlapping 3-bar return on the same grids over "
               "all its windows; the plan's 'fewer is inconclusive' minimum is reported as 'not observable' "
               "as the workflow requires.")

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided_by = (f"The plan's minimum of 30 cases on 30 distinct days is not reached "
                      f"({n_cases} cases on {n_days} days).")
    elif t_val is None or mean_val is None:
        status = "inconclusive"
        decided_by = "The t of the main measure could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_val > 0 and t_val >= 2 and slope_pass is True:
        status = "confirmed"
        decided_by = "The main measure's mean is above 0 with t >= 2 and the slope is above 0 (confirm rule)."
    elif mean_val < 0 and t_val <= -2:
        status = "rejected"
        decided_by = "The main measure's mean is below 0 with t <= -2 (reject rule)."
    elif t_val >= 2 and mean_val > 0:
        status = "inconclusive"
        decided_by = "The main t is >= 2 but the slope is at or below 0 (inconclusive rule)."
    else:
        status = "inconclusive"
        decided_by = "The main measure's t lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_val,
            "statistic": None if t_val is None else {"name": "t of the mean, cases of one day summed",
                                                     "value": t_val},
            "threshold": threshold,
        },
        "supporting_check": {"name": sup_name, "value": slope, "passed": slope_pass},
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
