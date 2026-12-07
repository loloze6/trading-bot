import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    BAND = 2.0
    RAW = "debug_info.components.recovery_speed.last_history_value"

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").values
            else:
                raw = np.full(len(df), np.nan)
            active = f != 0
            n_active += int(active.sum())
            situation = np.where(np.isnan(raw), False, raw > 0)
            n_agree += int((active & situation & (f > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "mean unusual 5-bar move per case (long side)"
    thr_text = "confirm: mean > 0 with day-clustered t >= 2 over >= 30 cases on distinct days and positive slope; reject: mean < 0 with t <= -2 over >= 30 cases on distinct days"
    reading = ("Situation bars are those where the raw recovery_speed value (last_history_value) is positive, i.e. a regained "
               "sharp fall, on the long side (forecast > 0), regime left out of this check; a case is the first bet "
               "(forecast rise of >= 2 points from its lowest positive level since the last bet, from 0 after flat) in each "
               "5-bar grid cell from each window's first row; the 30-case minimum is counted as distinct case days; the "
               "day-clustered t uses per-day summed deviations with a G/(G-1) correction.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr_text},
            "supporting_check": None,
            "counts": {"active_bars": int(n_active), "cases": 0, "distinct_days": 0},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars where the raw "
                           "recovery_speed value shows a regained sharp fall, so the config does not do what the Fidelity says."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    cases = []  # (day, unusual, forecast)
    for coin, wins in bars.items():
        # normal drift: mean 5-bar return over non-overlapping grid of all windows
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    grid_rets.append(c[i + H] / c[i] - 1.0)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            c = pd.to_numeric(df["close"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            bet = np.zeros(n, dtype=bool)
            low = 0.0
            for i in range(n):
                fi = f[i]
                if fi <= 0:
                    low = 0.0
                    continue
                if fi - low >= BAND:
                    bet[i] = True
                    low = fi
                else:
                    low = min(low, fi)
            for start in range(0, n, H):
                idx = None
                for j in range(start, min(start + H, n)):
                    if bet[j]:
                        idx = j
                        break
                if idx is None or idx + H >= n:
                    continue
                if not (np.isfinite(c[idx]) and np.isfinite(c[idx + H]) and c[idx] > 0):
                    continue
                r = c[idx + H] / c[idx] - 1.0
                day = ts.iloc[idx]
                day = str(day.date()) if pd.notna(day) else f"{coin}_{w}_{idx}"
                cases.append((day, r - drift, float(f[idx])))

    n_cases = len(cases)
    days = sorted(set(cd[0] for cd in cases))
    n_days = len(days)
    counts = {"cases": int(n_cases), "cases on distinct days": int(n_days), "active_bars": int(n_active)}

    mean_u = None
    t_val = None
    slope = None
    if n_cases > 0:
        u = np.array([cd[1] for cd in cases])
        fx = np.array([cd[2] for cd in cases])
        mean_u = float(u.mean())
        dev = pd.Series(u - mean_u, index=[cd[0] for cd in cases]).groupby(level=0).sum()
        G = len(dev)
        if G > 1:
            var_mean = float((dev.values ** 2).sum()) / (n_cases ** 2) * (G / (G - 1))
            if var_mean > 0:
                t_val = mean_u / np.sqrt(var_mean)
        if n_cases > 1 and np.var(fx) > 0:
            slope = float(np.cov(fx, u, ddof=1)[0, 1] / np.var(fx, ddof=1))

    slope_pass = None if slope is None else bool(slope > 0)

    if n_days < 30:
        status = "not observable"
        decided = f"Only {n_days} distinct days carry cases, below the plan's minimum of 30 cases on distinct days."
    elif mean_u is not None and t_val is not None and mean_u > 0 and t_val >= 2 and slope_pass:
        status = "confirmed"
        decided = "The mean unusual move is above 0 with t >= 2 over at least 30 cases on distinct days, and the slope on the forecast is positive."
    elif mean_u is not None and t_val is not None and mean_u < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean unusual move is below 0 with t <= -2 over at least 30 cases on distinct days."
    elif mean_u is not None and t_val is not None and mean_u > 0 and t_val >= 2:
        status = "inconclusive"
        decided = "The mean is positive with t >= 2 but the slope of the unusual move on the forecast is not positive."
    else:
        status = "inconclusive"
        decided = "The t of the mean unusual move lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_u,
            "statistic": None if t_val is None else {"name": "t of the mean, cases of one day summed", "value": float(t_val)},
            "threshold": thr_text,
        },
        "supporting_check": {"name": "slope of unusual move on signal-bar forecast", "value": slope, "passed": slope_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
