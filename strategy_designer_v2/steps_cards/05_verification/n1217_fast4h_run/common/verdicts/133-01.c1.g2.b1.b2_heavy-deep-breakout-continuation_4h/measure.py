import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    BAND = 2.0
    MIN_CASES = 100
    MIN_DAYS = 60
    COL_DEPTH = "debug_info.components.depth.last_history_value"
    COL_VOLX = "debug_info.components.volx.last_history_value"

    def _num(df, col):
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=float)
        return np.full(len(df), np.nan)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    prepared = []  # (coin, window, df)
    for coin in sorted(bars.keys()):
        for win in sorted(bars[coin].keys(), key=lambda w: (len(str(w)), str(w))):
            df = bars[coin][win]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True).copy()
            close = pd.to_numeric(df["close"], errors="coerce")
            high = pd.to_numeric(df["high"], errors="coerce")
            vol = pd.to_numeric(df["volume"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)

            # recomputed from prices, inside the window (used where the component is not recorded)
            prior_high = high.shift(1).rolling(6, min_periods=6).max()
            depth_calc = ((close - prior_high) / prior_high * 100.0).to_numpy(dtype=float)
            prior_vol = vol.shift(1).rolling(30, min_periods=30).mean()
            volx_calc = (vol / prior_vol - 1.0).to_numpy(dtype=float)

            depth_rec = _num(df, COL_DEPTH)
            volx_rec = _num(df, COL_VOLX)
            depth = np.where(np.isfinite(depth_rec), depth_rec, depth_calc)
            volx = np.where(np.isfinite(volx_rec), volx_rec, volx_calc)

            situation = np.isfinite(depth) & np.isfinite(volx) & (depth > 0) & (volx > 0)
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

            prepared.append((coin, win, df, close.to_numpy(dtype=float), fc))

    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.90)

    main_name = "mean unusual 3-bar move after each bet (return from signal close minus coin's normal 3-bar drift), day-clustered t"
    threshold = "confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2; at least 100 cases on 60 distinct days"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on the long side": int(n_agree)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are bars where the close is above the prior "
                           "6-bar high and volume above the prior 30-bar mean with a long forecast"
                           if n_active > 0 else "The forecast is never non-zero, so the book never takes the plan's situation."),
            "reading": "Situation taken from the recorded depth and volx raw values (recomputed from prices where not recorded): depth > 0 and volume ratio - 1 > 0, side long.",
        }

    # ---------- 2. normal drift per coin (non-overlapping 3-bar grid over all windows) ----------
    drift_rets = {}
    for coin, win, df, close, fc in prepared:
        n = len(close)
        idx = np.arange(0, n - H, H)
        if len(idx) == 0:
            continue
        r = close[idx + H] / close[idx] - 1.0
        r = r[np.isfinite(r)]
        drift_rets.setdefault(coin, []).extend(r.tolist())
    drift = {c: float(np.mean(v)) for c, v in drift_rets.items() if len(v) > 0}

    # ---------- 3. cases: bets, once per non-overlapping 3-bar grid cell ----------
    moves, fcs, days = [], [], []
    for coin, win, df, close, fc in prepared:
        if coin not in drift:
            continue
        ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
        n = len(close)
        side = 0
        ref = 0.0
        used_cells = set()
        for t in range(n):
            f = fc[t]
            s = int(np.sign(f)) if np.isfinite(f) else 0
            if s == 0:
                side, ref = 0, 0.0
                continue
            if s != side:
                side, ref = s, 0.0
            a = abs(f)
            if a - ref >= BAND:
                ref = a
                cell = t // H
                if cell in used_cells:
                    continue
                used_cells.add(cell)
                if t + H >= n:
                    continue
                r = close[t + H] / close[t] - 1.0
                if not np.isfinite(r) or pd.isna(ts.iloc[t]):
                    continue
                moves.append(s * (r - drift[coin]))
                fcs.append(float(f))
                days.append(ts.iloc[t].strftime("%Y-%m-%d"))
            else:
                ref = min(ref, a)

    moves = np.asarray(moves, dtype=float)
    fcs = np.asarray(fcs, dtype=float)
    n_cases = int(len(moves))
    n_days = int(len(set(days)))
    counts = {"cases": n_cases, "distinct days": n_days}

    mean = float(np.mean(moves)) if n_cases > 0 else None
    tval = None
    if n_cases > 1 and n_days > 1:
        dev = pd.Series(moves - mean).groupby(pd.Series(days)).sum().to_numpy()
        var = (n_days / (n_days - 1)) * float(np.sum(dev ** 2)) / (n_cases ** 2)
        se = np.sqrt(var)
        tval = float(mean / se) if se > 0 else None

    slope = None
    if n_cases > 1 and np.var(fcs) > 0:
        slope = float(np.polyfit(fcs, moves, 1)[0])
    slope_pass = None if slope is None else bool(slope > 0)

    reading = ("A case is a long or short bet (forecast rise of >= 2 points from its lowest level on its side since the last bet), "
               "the first one in each 3-bar grid cell counted from each window's first row, with its move taken from that signal bar's close "
               "(dropped if the window ends within 3 bars), drift is the coin's mean 3-bar return on the same grid over all its windows, "
               "t is day-clustered (deviations summed per UTC day, D/(D-1) correction), and the slope is OLS of the move on the signal bar's forecast.")

    main = {"name": main_name, "value": mean,
            "statistic": None if tval is None else {"name": "day-clustered t of the mean", "value": tval},
            "threshold": threshold}
    support = {"name": "OLS slope of unusual move on forecast", "value": slope, "passed": slope_pass}
    sc = {"agreement": agreement, "passed": True}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        return {"status": "not observable", "situation_check": sc, "main_measure": main, "supporting_check": support,
                "counts": counts,
                "decided_by": f"The plan's minimum of 100 cases on 60 distinct days is not reached ({n_cases} cases on {n_days} days).",
                "reading": reading}

    if tval is None:
        status, decided = "inconclusive", "The t of the mean could not be computed, so neither the confirm nor the reject rule is met."
    elif mean > 0 and tval >= 2 and slope_pass:
        status, decided = "confirmed", "The mean unusual move is above 0 with t >= 2 and the slope on the forecast is above 0."
    elif mean < 0 and tval <= -2:
        status, decided = "rejected", "The mean unusual move is below 0 with t <= -2."
    elif mean > 0 and tval >= 2:
        status, decided = "inconclusive", "The mean unusual move is positive with t >= 2 but the slope on the forecast is at or below 0."
    else:
        status, decided = "inconclusive", "The t of the mean unusual move lies between -2 and 2."

    return {"status": status, "situation_check": sc, "main_measure": main, "supporting_check": support,
            "counts": counts, "decided_by": decided, "reading": reading}
