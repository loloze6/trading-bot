import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 6
    BAND = 2.0
    VR_MULT = 2.0
    VR_PERIOD = 30
    EXPECTED_SIDE = 1  # Fidelity outcome: "a further rise" -> long

    def _f(x):
        try:
            x = float(x)
        except Exception:
            return None
        return x if np.isfinite(x) else None

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            vol = pd.to_numeric(d["volume"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            prior_mean = vol.shift(1).rolling(VR_PERIOD, min_periods=VR_PERIOD).mean()
            vr = vol / prior_mean
            up = close - close.shift(1)
            known = vr.notna() & up.notna() & np.isfinite(vr)
            situation = known & (vr >= VR_MULT - 1e-9) & (up > 0)
            active = (fc != 0) & known
            n_active += int(active.sum())
            n_agree += int((active & situation & (np.sign(fc) == EXPECTED_SIDE)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean unusual 6-bar move per case (return minus coin's normal 6-bar drift)"
    main_thr = "confirm: mean > 0 with day-clustered t >= 2 (and slope t >= 1); reject: t <= -2 or slope t <= -2"
    reading_sit = ("the situation is recomputed per window as close > prior close and volume >= 2x the mean of "
                   "the 30 prior bars' volume, bars without 30 prior bars in the window are left out of the agreement, "
                   "and the rising regime is not part of this check")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": _f(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("fewer than 90 % of the bars with a non-zero forecast are rising bars on at least 2x the "
                           "prior 30-bar mean volume with a long forecast"
                           if n_active > 0 else "no bar has a non-zero forecast"),
            "reading": reading_sit,
        }

    # ---------- 2. criterion ----------
    case_u, case_fc, case_day = [], [], []
    for coin, wins in bars.items():
        # normal drift: non-overlapping 6-bar returns over all windows of the coin
        grid_rets = []
        prepared = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy(dtype=float)
            n = len(close)
            for p in range(0, n - H, H):
                r = close[p + H] / close[p] - 1.0
                if np.isfinite(r):
                    grid_rets.append(r)
            prepared.append((d, close))
        if not grid_rets:
            continue
        drift = float(np.mean(grid_rets))

        for d, close in prepared:
            n = len(close)
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            ts = pd.to_datetime(d["timestamp"], utc=True)
            # bets: rise of the forecast on its side of at least the band from its lowest level since last bet
            side = 0
            low = 0.0
            bet_pos = []
            bet_side = []
            for i in range(n):
                f = fc[i]
                s = int(np.sign(f))
                if s == 0:
                    side, low = 0, 0.0
                    continue
                if s != side:
                    side, low = s, 0.0
                mag = abs(f)
                if mag - low >= BAND - 1e-12:
                    bet_pos.append(i)
                    bet_side.append(s)
                    low = mag
                else:
                    low = min(low, mag)
            seen_cells = set()
            for i, s in zip(bet_pos, bet_side):
                cell = i // H
                if cell in seen_cells:
                    continue
                seen_cells.add(cell)
                if i + H >= n:
                    continue
                r = close[i + H] / close[i] - 1.0
                if not np.isfinite(r):
                    continue
                case_u.append((r - drift) * s)
                case_fc.append(fc[i])
                case_day.append(ts.iloc[i].strftime("%Y-%m-%d"))

    u = np.asarray(case_u, dtype=float)
    x = np.asarray(case_fc, dtype=float)
    n_cases = int(len(u))
    n_days = int(len(set(case_day)))
    counts = {"cases": n_cases, "distinct days": n_days}
    reading = (reading_sit + "; a case is the first bet (forecast rise >= 2 from its low since the last bet, from 0 "
               "after a flat) in each 6-bar grid cell of its window, the day t uses the clustered variance "
               "sum over days of the summed deviations squared over n^2 with a D/(D-1) correction, and the slope t "
               "is the ordinary least-squares t")

    mean_u = float(np.mean(u)) if n_cases > 0 else None
    t_mean = None
    if n_cases > 1 and n_days > 1:
        dev = pd.Series(u - mean_u).groupby(pd.Series(case_day)).sum().to_numpy()
        var = (n_days / (n_days - 1)) * np.sum(dev ** 2) / (n_cases ** 2)
        if var > 0:
            t_mean = float(mean_u / np.sqrt(var))
    slope = slope_t = None
    if n_cases > 2 and np.std(x) > 0:
        lr = stats.linregress(x, u)
        slope = float(lr.slope)
        if lr.stderr and lr.stderr > 0:
            slope_t = float(lr.slope / lr.stderr)
    support_pass = None if slope_t is None else bool(slope is not None and slope > 0 and slope_t >= 1)

    result = {
        "situation_check": {"agreement": _f(agreement), "passed": True},
        "main_measure": {"name": main_name, "value": _f(mean_u),
                         "statistic": ({"name": "t of the mean, cases summed per day", "value": t_mean}
                                       if t_mean is not None else None),
                         "threshold": main_thr},
        "supporting_check": {"name": "OLS slope of unusual move on signal forecast (t)",
                             "value": _f(slope_t), "passed": support_pass},
        "counts": counts,
        "reading": reading,
    }

    if n_cases < 30 or n_days < 30:
        result["status"] = "not observable"
        result["decided_by"] = ("fewer than 30 cases" if n_cases < 30 else "cases on fewer than 30 distinct days") + \
                               ", below the plan's minimum count"
        return result

    if (t_mean is not None and t_mean <= -2) or (slope_t is not None and slope_t <= -2):
        result["status"] = "rejected"
        result["decided_by"] = ("reject rule: the mean unusual move has t <= -2"
                                if (t_mean is not None and t_mean <= -2)
                                else "reject rule: the slope on the forecast has t <= -2")
    elif mean_u is not None and mean_u > 0 and t_mean is not None and t_mean >= 2 and support_pass:
        result["status"] = "confirmed"
        result["decided_by"] = "confirm rule: the mean unusual move is above 0 with t >= 2 and the slope on the forecast is positive with t >= 1"
    else:
        result["status"] = "inconclusive"
        if mean_u is not None and mean_u > 0 and t_mean is not None and t_mean >= 2:
            result["decided_by"] = "inconclusive: the mean meets the confirm rule but the supporting slope check fails"
        else:
            result["decided_by"] = "inconclusive: neither the confirm nor the reject rule is met (t between -2 and 2 or slope check not met)"
    return result
