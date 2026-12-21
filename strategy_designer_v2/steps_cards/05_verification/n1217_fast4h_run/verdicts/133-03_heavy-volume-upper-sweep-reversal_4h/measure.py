import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    PERIOD = 6
    FC = "forecast"
    PPV = "debug_info.components.sweep_volume.post_pipeline_value"

    # ---------- 1. Situation check (recomputed from prices; expected side: short) ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            high = pd.to_numeric(d["high"], errors="coerce")
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d[FC], errors="coerce").fillna(0.0)
            prior_high = high.shift(1).rolling(PERIOD, min_periods=PERIOD).max()
            push = (high / prior_high - 1.0) > 0
            reclaim = (close / prior_high - 1.0) < 0
            situ = push & reclaim
            checkable = prior_high.notna() & close.notna() & high.notna()
            active = (fc != 0) & checkable
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc < 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    threshold_txt = ("confirm: slope t >= 2 with mean excess fall > 0; reject: slope t <= -2; "
                     "otherwise inconclusive; needs >= 300 independent cases on >= 100 distinct days")
    main_name = "OLS slope of 3-bar excess fall on |forecast| (post_pipeline_value of sweep_volume)"
    reading = ("Situation recomputed per window from prices (high above the prior 6-bar high, close below it), "
               "bars without 6 prior bars in their window left out of the check; a case is a bar with regime "
               "'mean_reversion' and forecast < 0, skipped if it lies 3 bars or fewer after the previous kept case "
               "of the same coin in the same window and kept only if close[t+3] is in that window; the coin's normal "
               "drift is the mean 3-bar return on the non-overlapping grid (positions 0, 3, 6, ...) of all its windows; "
               "|forecast| is |post_pipeline_value| (|forecast| where it is missing); the slope's t uses a "
               "day-clustered (UTC date) standard error with a G/(G-1) correction; the plan's 'fewer is inconclusive' "
               "minimum is reported as 'not observable' as the workflow requires.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short sweep-and-reclaim bars "
                           "(high above the prior 6-bar high, close back below it), so the config does not do what "
                           "the plan's Fidelity says."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    xs, ys, days = [], [], []
    for coin, wins in bars.items():
        # coin's normal 3-bar drift over all its windows (non-overlapping grid)
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            idx = np.arange(0, len(c) - H, H)
            if len(idx):
                r = c[idx + H] / c[idx] - 1.0
                grid_rets.extend(r[np.isfinite(r)].tolist())
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            c = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(d[FC], errors="coerce").to_numpy(dtype=float)
            ppv = (pd.to_numeric(d[PPV], errors="coerce").to_numpy(dtype=float)
                   if PPV in d.columns else np.full(len(d), np.nan))
            reg = d["regime"].astype(str).to_numpy()
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            n = len(d)
            last_kept = None
            for t in range(n):
                if not (reg[t] == "mean_reversion" and np.isfinite(fc[t]) and fc[t] < 0):
                    continue
                if last_kept is not None and t - last_kept <= H:
                    continue
                last_kept = t
                if t + H >= n:
                    continue
                if not (np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0):
                    continue
                size = abs(ppv[t]) if np.isfinite(ppv[t]) else abs(fc[t])
                if not np.isfinite(size) or pd.isna(ts.iloc[t]):
                    continue
                r = c[t + H] / c[t] - 1.0
                excess_fall = -(r - drift)
                xs.append(float(size))
                ys.append(float(excess_fall))
                days.append(ts.iloc[t].strftime("%Y-%m-%d"))

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n_cases = int(len(x))
    n_days = int(len(set(days)))
    counts = {"independent cases": n_cases, "distinct days": n_days}

    slope = None
    t_slope = None
    mean_ex = float(np.mean(y)) if n_cases > 0 else None
    if n_cases >= 3:
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        if sxx > 0:
            slope = float(np.sum(xc * (y - y.mean())) / sxx)
            intercept = float(y.mean() - slope * x.mean())
            e = y - intercept - slope * x
            s = pd.Series(xc * e).groupby(pd.Series(days)).sum().to_numpy()
            G = len(s)
            if G > 1:
                var = float(np.sum(s ** 2)) / sxx ** 2 * G / (G - 1)
                if var > 0:
                    t_slope = float(slope / np.sqrt(var))

    sup_passed = (mean_ex is not None and mean_ex > 0)
    supporting = {"name": "mean excess fall over all cases > 0", "value": mean_ex,
                  "passed": bool(sup_passed) if mean_ex is not None else None}
    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "day-clustered OLS slope t", "value": t_slope} if t_slope is not None else None),
            "threshold": threshold_txt}

    if n_cases < 300 or n_days < 100:
        status = "not observable"
        decided = (f"The plan's minimum of 300 independent cases on 100 distinct days is not reached "
                   f"({n_cases} cases on {n_days} days).")
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_slope >= 2 and sup_passed:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the mean excess fall is above 0 (confirm rule)."
    elif t_slope <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: heavier-volume sweeps are followed by smaller falls (reject rule)."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the mean excess fall is at or below 0 (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
