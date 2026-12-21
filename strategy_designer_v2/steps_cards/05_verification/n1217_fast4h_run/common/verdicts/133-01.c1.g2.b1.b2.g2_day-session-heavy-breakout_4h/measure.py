import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    BAND = 2.0
    MIN_CASES = 100
    MIN_DAYS = 60

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        prepared[coin] = {}
        for w, df in wins.items():
            d = df.copy()
            d["timestamp"] = pd.to_datetime(d["timestamp"], utc=True)
            d = d.sort_values("timestamp").reset_index(drop=True)
            f = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            d["_f"] = f
            high = pd.to_numeric(d["high"], errors="coerce")
            close = pd.to_numeric(d["close"], errors="coerce")
            vol = pd.to_numeric(d["volume"], errors="coerce")
            d["_close"] = close
            prior_high = high.rolling(6, min_periods=6).max().shift(1)
            prior_vol = vol.rolling(30, min_periods=30).mean().shift(1)
            hour_ok = d["timestamp"].dt.hour.isin([4, 8, 12])
            brk_ok = (close > prior_high) & prior_high.notna()
            vol_ok = (vol > prior_vol) & prior_vol.notna() & (prior_vol > 0)
            situation = hour_ok & brk_ok & vol_ok
            active = f != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (f > 0)).sum())
            prepared[coin][w] = d

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)
    situation_check = {"agreement": agreement, "passed": passed}

    main_name = "mean excess 3-bar return per bet over the coin's normal 3-bar drift, before costs"
    threshold = "confirm: mean > 0 with t >= 2 and positive slope; reject: mean < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": situation_check,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": 0, "distinct days": 0},
            "decided_by": ("No active bars in the record." if agreement is None else
                           "Fewer than 90% of the bars with a non-zero forecast are long bars of the plan's "
                           "situation (bar opening 04/08/12 UTC, close above the prior 6-bar high, volume "
                           "above the prior 30-bar mean)."),
            "reading": "Situation computed per window with full prior windows (6 highs, 30 volumes, current bar excluded); active bars are forecast != 0, expected side long.",
        }

    # ---------- 2. Criterion ----------
    # coin's normal 3-bar drift: mean of non-overlapping 3-bar returns over all windows
    drift = {}
    for coin, wins in prepared.items():
        rets = []
        for w, d in wins.items():
            c = d["_close"].values
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    rets.append(c[i + H] / c[i] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []  # (excess in direction, forecast, day)
    for coin, wins in prepared.items():
        dr = drift[coin]
        if not np.isfinite(dr):
            continue
        for w, d in wins.items():
            f = d["_f"].values
            c = d["_close"].values
            ts = d["timestamp"]
            n = len(d)
            prev_side = 0
            ref = 0.0
            used_cells = set()
            for i in range(n):
                side = int(np.sign(f[i]))
                if side == 0:
                    prev_side = 0
                    ref = 0.0
                    continue
                if side != prev_side:
                    ref = 0.0
                    prev_side = side
                lvl = abs(f[i])
                is_bet = (lvl - ref) >= BAND
                if is_bet:
                    ref = lvl
                else:
                    ref = min(ref, lvl)
                    continue
                cell = i // H
                if cell in used_cells:
                    continue
                used_cells.add(cell)
                if i + H >= n or not (np.isfinite(c[i]) and np.isfinite(c[i + H])) or c[i] <= 0:
                    continue
                r = c[i + H] / c[i] - 1.0
                ex = side * (r - dr)
                cases.append((ex, float(f[i]), ts.iloc[i].strftime("%Y-%m-%d")))

    n_cases = len(cases)
    days = sorted(set(cs[2] for cs in cases))
    n_days = len(days)
    counts = {"cases": n_cases, "distinct days": n_days}

    mean_ex = None
    t_val = None
    slope = None
    if n_cases > 0:
        x = np.array([cs[0] for cs in cases])
        fc = np.array([cs[1] for cs in cases])
        dd = pd.Series([cs[2] for cs in cases])
        mean_ex = float(x.mean())
        dev = pd.Series(x - mean_ex).groupby(dd.values).sum()
        G = len(dev)
        if G > 1:
            var_m = (G / (G - 1.0)) * float((dev.values ** 2).sum()) / (n_cases ** 2)
            if var_m > 0:
                t_val = float(mean_ex / np.sqrt(var_m))
        if n_cases > 1 and np.ptp(fc) > 0:
            slope = float(stats.linregress(fc, x).slope)

    slope_pass = None if slope is None else bool(slope > 0)
    main = {
        "name": main_name,
        "value": mean_ex,
        "statistic": None if t_val is None else {"name": "t of the mean, cases summed per day", "value": t_val},
        "threshold": threshold,
    }
    supporting = {"name": "OLS slope of excess 3-bar return on forecast at signal bar", "value": slope, "passed": slope_pass}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = f"The plan's minimum of 100 cases on at least 60 distinct days is not reached ({n_cases} cases, {n_days} days)."
    elif t_val is None:
        status = "inconclusive"
        decided = "The t of the mean excess return could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_ex > 0 and t_val >= 2 and slope_pass:
        status = "confirmed"
        decided = "The mean excess return is positive with t >= 2 and the slope on forecast size is positive."
    elif mean_ex < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean excess return is negative with t <= -2."
    else:
        status = "inconclusive"
        if mean_ex > 0 and t_val >= 2:
            decided = "A positive mean with t >= 2 whose slope on forecast size is not positive is inconclusive."
        else:
            decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": situation_check,
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": ("A case is the first bet (forecast rise >= 2 points from its lowest level on its side since the last bet, "
                    "from 0 after a flat) in each 3-bar grid cell counted from each window's first row; its day is the UTC date "
                    "of the signal bar's timestamp; the t uses per-day summed deviations with a G/(G-1) correction; the plan's "
                    "'fewer gives inconclusive' minimum is reported as 'not observable' as the workflow requires."),
    }
