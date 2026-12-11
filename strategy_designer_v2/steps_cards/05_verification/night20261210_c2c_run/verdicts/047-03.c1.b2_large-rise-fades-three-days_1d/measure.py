import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    BAND = 2.0
    RAW = "debug_info.components.day_rise.last_history_value"

    # ---------- 1. situation check: a one-day rise (raw > 0), on the short side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce").to_numpy(dtype=float)
            else:
                raw = np.full(len(d), np.nan)
            # recompute where the raw value is not recorded (inside the window only)
            prev = np.concatenate([[np.nan], close[:-1]])
            with np.errstate(divide="ignore", invalid="ignore"):
                rec = np.maximum(0.0, close / prev - 1.0) * 100.0
            rise = np.where(np.isnan(raw), rec, raw)
            active = fc != 0
            n_active += int(active.sum())
            situ = np.nan_to_num(rise, nan=0.0) > 0
            n_agree += int((active & situ & (fc < 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.90)

    main_name = "mean unusual 3-day move after short bets (short direction, beyond holding drift)"
    thr = "confirm: mean > 0 with t >= 2 and positive slope; reject: mean < 0 with t <= -2; at least 30 cases on at least 30 distinct days"
    reading = ("A case is a grid bar (positions 0, 3, 6, ... of each window) on which a short bet occurs "
               "(forecast deepening by >= 2 points from its shallowest short level since the last bet, from 0 after flat "
               "or a side change) with a close 3 bars later in the same window; drift is the coin's mean 3-bar return on the "
               "same grid over all its windows; t uses per-day summed deviations (day-clustered standard error); "
               "the slope regresses the unusual move on |forecast| at the signal; minimum counts unmet give 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the active bars are one-day-rise bars with a short forecast, "
                           "so the config does not do what the Fidelity's situation and side state."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    cases = []  # (coin, day, ret, size)
    coin_grid_rets = {}
    for coin, wins in bars.items():
        allr = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            n = len(d)
            # bets on the short side
            bet = np.zeros(n, dtype=bool)
            ref = 0.0
            prev_short = False
            for i in range(n):
                f = fc[i]
                if f < 0:
                    depth = -f
                    if not prev_short:
                        ref = 0.0
                    if depth - ref >= BAND - 1e-12:
                        bet[i] = True
                        ref = depth
                    else:
                        ref = min(ref, depth)
                    prev_short = True
                else:
                    ref = 0.0
                    prev_short = False
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                allr.append(r)
                if bet[i] and pd.notna(ts.iloc[i]):
                    cases.append((coin, ts.iloc[i].floor("D"), r, abs(fc[i])))
        coin_grid_rets[coin] = float(np.mean(allr)) if allr else np.nan

    rows = []
    for coin, day, r, size in cases:
        dr = coin_grid_rets.get(coin, np.nan)
        if not np.isfinite(dr):
            continue
        rows.append((day, -(r - dr) * 100.0, size))

    n_cases = len(rows)
    n_days = len(set(r[0] for r in rows))
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}

    mean_u = None
    t_val = None
    slope = None
    if n_cases > 0:
        u = np.array([r[1] for r in rows], dtype=float)
        x = np.array([r[2] for r in rows], dtype=float)
        days = pd.Series([r[0] for r in rows])
        mean_u = float(u.mean())
        dev = pd.Series(u - mean_u).groupby(days.values).sum().to_numpy()
        G = len(dev)
        if G > 1:
            var = (G / (G - 1)) * float(np.sum(dev ** 2)) / (n_cases ** 2)
            se = np.sqrt(var)
            if se > 0:
                t_val = float(mean_u / se)
        if n_cases >= 2 and np.unique(x).size >= 2:
            slope = float(stats.linregress(x, u).slope)

    slope_pass = None if slope is None else bool(slope > 0)
    main = {
        "name": main_name,
        "value": mean_u,
        "statistic": None if t_val is None else {"name": "t of the mean, cases of one day summed", "value": t_val},
        "threshold": thr,
    }
    support = {"name": "slope of unusual move on |forecast| at signal", "value": slope, "passed": slope_pass}

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided = f"The plan's minimum of 30 cases on at least 30 distinct days is not reached ({n_cases} cases on {n_days} days)."
    elif t_val is None:
        status = "inconclusive"
        decided = "The t of the mean unusual move cannot be computed, so neither the confirm nor the reject rule is met."
    elif mean_u > 0 and t_val >= 2:
        if slope_pass:
            status = "confirmed"
            decided = "The mean unusual move is positive with t >= 2 and the slope is positive, meeting the confirm rule."
        else:
            status = "inconclusive"
            decided = "The mean unusual move is positive with t >= 2 but the slope is not positive, which the plan calls inconclusive."
    elif mean_u < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean unusual move is negative with t <= -2, meeting the reject rule."
    else:
        status = "inconclusive"
        decided = "The t of the mean unusual move lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
