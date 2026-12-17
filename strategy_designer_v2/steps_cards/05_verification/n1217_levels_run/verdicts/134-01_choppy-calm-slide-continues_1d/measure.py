import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    BAND = 2.0
    MIN_CASES = 30
    MIN_DAYS = 20
    LHV = "debug_info.components.slide20.last_history_value"

    # ---------- 1. Situation check ----------
    # Situation (Fidelity): the 20-bar return is negative; side: short (forecast < 0).
    # The named regime (choppy calm) is not part of this check.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            if LHV in df.columns:
                raw = pd.to_numeric(df[LHV], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            # Where the component is not recorded, recompute the 20-bar return
            # from closes inside the window.
            recomputed = close / close.shift(20) - 1.0
            raw = raw.where(raw.notna(), recomputed)
            active = fc != 0
            n_active += int(active.sum())
            agree = active & (raw < 0) & (fc < 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars "
                           "with a negative 20-bar return, as the Fidelity's situation and side require"
                           if n_active > 0 else "The record has no bar with a non-zero forecast."),
            "reading": "none",
        }

    # ---------- 2. Per-coin normal 10-bar drift (non-overlapping grid, all windows) ----------
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            n = len(close)
            for p in range(0, n - H, H):
                r = close[p + H] / close[p] - 1.0
                if np.isfinite(r):
                    rets.append(r)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------- 3. Cases: short bets, once per 10-bar grid cell ----------
    case_vals = []
    case_days = []
    sup_x = []
    sup_y = []
    for coin, wins in bars.items():
        d = drift.get(coin, np.nan)
        if not np.isfinite(d):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy()
            ts = pd.to_datetime(df["timestamp"], utc=True)
            days = ts.dt.floor("D").astype(str).to_numpy()
            n = len(df)

            # Bets on the short side: a rise of the short size of at least BAND
            # from its lowest level since the last bet (from 0 after a flat).
            bets = np.zeros(n, dtype=bool)
            ref = 0.0
            for i in range(n):
                s = max(-fc[i], 0.0)
                if s <= 0:
                    ref = 0.0
                    continue
                if s - ref >= BAND:
                    bets[i] = True
                    ref = s
                else:
                    ref = min(ref, s)

            # One case per grid cell: the first bet in the cell.
            for start in range(0, n, H):
                idx = np.where(bets[start:min(start + H, n)])[0]
                if len(idx) == 0:
                    continue
                t = start + int(idx[0])
                if t + H >= n:
                    continue
                r = close[t + H] / close[t] - 1.0
                if not np.isfinite(r):
                    continue
                case_vals.append(-(r - d))
                case_days.append(days[t])

            # Supporting check data: grid bars in regime with forecast < 0.
            rt = df["regime_trend"].astype(str).to_numpy() if "regime_trend" in df.columns else None
            ra = df["regime_agitation"].astype(str).to_numpy() if "regime_agitation" in df.columns else None
            if rt is None or ra is None:
                continue
            for p in range(0, n - H, H):
                if rt[p] == "choppy" and ra[p] == "calm" and fc[p] < 0:
                    r = close[p + H] / close[p] - 1.0
                    if np.isfinite(r):
                        sup_x.append(fc[p])
                        sup_y.append(r - d)

    n_cases = len(case_vals)
    n_days = len(set(case_days))

    # Main measure and day-clustered t
    mean_u = None
    t_stat = None
    if n_cases > 0:
        x = np.asarray(case_vals, dtype=float)
        mean_u = float(x.mean())
        s = pd.Series(x - mean_u).groupby(pd.Series(case_days)).sum().to_numpy()
        D = len(s)
        if D > 1:
            var_mean = (D / (D - 1.0)) * float(np.sum(s ** 2)) / (n_cases ** 2)
            if var_mean > 0:
                t_stat = float(mean_u / np.sqrt(var_mean))

    # Supporting check: slope of (return - drift) on forecast
    slope = None
    if len(sup_x) >= 2:
        xs = np.asarray(sup_x, dtype=float)
        ys = np.asarray(sup_y, dtype=float)
        vx = float(np.sum((xs - xs.mean()) ** 2))
        if vx > 0:
            slope = float(np.sum((xs - xs.mean()) * (ys - ys.mean())) / vx)
    slope_pass = bool(slope is not None and slope > 0)

    main = {
        "name": "mean unusual 10-bar move of the short cases, in the short direction",
        "value": mean_u,
        "statistic": ({"name": "t of the mean, cases of one day taken together", "value": t_stat}
                      if t_stat is not None else None),
        "threshold": "confirm: mean > 0 with t >= 2 and positive slope; reject: mean < 0 with t <= -2",
    }
    sup = {
        "name": "slope of 10-bar return minus drift on forecast (grid, regime, forecast < 0)",
        "value": slope,
        "passed": slope_pass if slope is not None else None,
    }
    counts = {"cases": int(n_cases), "distinct days": int(n_days),
              "supporting check bars": int(len(sup_x))}
    reading = ("A case is the first short bet (rise of the short forecast of at least 2 points from its "
               "lowest level since the last bet, reset at flat) in each 10-bar grid cell counted from each "
               "window's first row; the day-clustered t uses the D/(D-1) small-sample factor; the supporting "
               "check keeps grid bars with regime_trend 'choppy', regime_agitation 'calm' and forecast < 0.")

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"The plan's minimum of {MIN_CASES} cases on {MIN_DAYS} distinct days is not reached "
                   f"({n_cases} cases on {n_days} days).")
    elif t_stat is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_u > 0 and t_stat >= 2 and slope_pass:
        status = "confirmed"
        decided = "The mean unusual move in the short direction is above 0 with t >= 2 and the slope is positive."
    elif mean_u < 0 and t_stat <= -2:
        status = "rejected"
        decided = "The mean unusual move in the short direction is below 0 with t <= -2."
    elif mean_u > 0 and t_stat >= 2 and not slope_pass:
        status = "inconclusive"
        decided = "A confirming t whose supporting slope is not positive is inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
