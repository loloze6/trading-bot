import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 14
    BAND = 2.0
    COMP = "week_rise"

    def _to_ts(s):
        if pd.api.types.is_numeric_dtype(s):
            v = pd.to_numeric(s, errors="coerce")
            mx = np.nanmax(np.abs(v.values)) if len(v) else 0
            unit = "ms" if mx > 1e11 else "s"
            return pd.to_datetime(v, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True, errors="coerce")

    def _comp_raw(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").values.astype(float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" not in df.columns:
            return out
        for i, v in enumerate(df["debug_info.components"].values):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(COMP)
                if isinstance(c, str):
                    try:
                        c = json.loads(c)
                    except Exception:
                        c = None
                if isinstance(c, dict):
                    x = c.get("last_history_value")
                    try:
                        out[i] = float(x)
                    except Exception:
                        pass
        return out

    # ---------- prepare windows ----------
    prepared = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values.astype(float)
            ts = _to_ts(d["timestamp"])
            regime = d["regime"].astype(str).values if "regime" in d.columns else np.array([""] * len(d))
            prepared[(coin, w)] = dict(close=close, fc=fc, ts=ts, regime=regime, raw=_comp_raw(d))

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for key, p in prepared.items():
        close, fc, raw, regime = p["close"], p["fc"], p["raw"], p["regime"]
        n = len(close)
        for t in range(n):
            if fc[t] == 0:
                continue
            n_active += 1
            # 7-day rise: recorded raw value (sign = sign of the 7-day return); else from prices
            if np.isfinite(raw[t]):
                rise7 = raw[t] > 0
            elif t >= 7 and close[t - 7] > 0:
                rise7 = close[t] / close[t - 7] - 1 > 0
            else:
                rise7 = False
            # 30-day return > 0: from prices inside the window; before 30 bars, the detector's decision
            if t >= 30 and close[t - 30] > 0 and np.isfinite(close[t]):
                up30 = close[t] / close[t - 30] - 1 > 0
            else:
                up30 = regime[t] == "trending"
            if rise7 and up30 and fc[t] > 0:
                n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "mean unusual 14-bar move of the cases (return minus coin's normal 14-bar drift)"
    thr = "mean > 0 with day-clustered t >= 2 to confirm; t <= -2 rejects"
    sup_name = "OLS slope of drift-adjusted 14-bar forward return on forecast, grid cells with forecast > 0"
    reading = ("A case is the first bar of each non-overlapping 14-bar grid cell (positions 0,14,... per window) "
               "where the long forecast rises at least 2 points above its lowest level since its last bet "
               "(from 0 after a flat), kept only when 14 bars follow it in the window; the normal drift is the coin's "
               "mean 14-bar grid return over all its windows; the main t sums deviations per signal day "
               "(with a G/(G-1) factor); the supporting check reads the forecast on each grid cell's first bar, "
               "passes when the OLS slope is above 0, and its t is the ordinary OLS slope t; the 30-day return "
               "in the situation check is read from prices, or from the detector's 'trending' slot on a window's first 30 bars.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None, "active bars": n_active},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are long bars with a 7-day rise "
                           "and a positive 30-day return, as the Fidelity's situation states."),
            "reading": reading,
        }

    # ---------- 2. normal drift per coin ----------
    coin_grid = {}
    for (coin, w), p in prepared.items():
        close = p["close"]
        n = len(close)
        for t in range(0, n, H):
            if t + H < n and close[t] > 0 and np.isfinite(close[t + H]):
                coin_grid.setdefault(coin, []).append(close[t + H] / close[t] - 1)
    drift = {c: float(np.mean(v)) for c, v in coin_grid.items() if len(v) > 0}

    # ---------- 3. cases ----------
    case_u, case_day = [], []
    sx, sy = [], []
    for (coin, w), p in prepared.items():
        close, fc, ts = p["close"], p["fc"], p["ts"]
        n = len(close)
        if coin not in drift:
            continue
        bet = np.zeros(n, dtype=bool)
        ref = 0.0
        for t in range(n):
            f = fc[t]
            if f <= 0:
                ref = 0.0
                continue
            if f - ref >= BAND:
                bet[t] = True
                ref = f
            else:
                ref = min(ref, f)
        for start in range(0, n, H):
            end = min(start + H, n)
            idx = np.where(bet[start:end])[0]
            if len(idx) > 0:
                t = start + int(idx[0])
                if t + H < n and close[t] > 0 and np.isfinite(close[t + H]):
                    r = close[t + H] / close[t] - 1
                    case_u.append(r - drift[coin])
                    day = ts.iloc[t]
                    case_day.append(str(day.date()) if pd.notna(day) else "nat_%s_%s_%d" % (coin, w, t))
            # supporting check: grid cell's first bar
            t0 = start
            if fc[t0] > 0 and t0 + H < n and close[t0] > 0 and np.isfinite(close[t0 + H]):
                sx.append(fc[t0])
                sy.append(close[t0 + H] / close[t0] - 1 - drift[coin])

    n_cases = len(case_u)
    n_days = len(set(case_day))

    mean_u = float(np.mean(case_u)) if n_cases > 0 else None
    t_u = None
    if n_cases > 1:
        u = np.array(case_u)
        dev = pd.Series(u - u.mean()).groupby(pd.Series(case_day)).sum().values
        G = len(dev)
        if G > 1:
            var = (G / (G - 1)) * np.sum(dev ** 2) / (n_cases ** 2)
            if var > 0:
                t_u = float(mean_u / np.sqrt(var))

    slope = slope_t = None
    if len(sx) >= 3 and np.std(sx) > 0:
        lr = stats.linregress(np.array(sx, float), np.array(sy, float))
        slope = float(lr.slope)
        if lr.stderr is not None and lr.stderr > 0:
            slope_t = float(lr.slope / lr.stderr)
    sup_passed = None if slope is None else bool(slope > 0)

    counts = {"cases": n_cases, "distinct days": n_days, "grid cells with forecast > 0": len(sx)}

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided = "The plan's minimum of 30 cases on at least 30 distinct days is not reached (%d cases, %d days)." % (n_cases, n_days)
    elif (t_u is not None and t_u <= -2) or (slope_t is not None and slope_t <= -2):
        status = "rejected"
        decided = "Reject rule met: the mean unusual move has t <= -2 or the slope has t <= -2."
    elif mean_u is not None and mean_u > 0 and t_u is not None and t_u >= 2 and slope is not None and slope > 0:
        status = "confirmed"
        decided = "Confirm rule met: mean unusual move above 0 with t >= 2, and the slope above 0."
    else:
        status = "inconclusive"
        decided = "Neither rule met: the main t is between -2 and 2, or the main measure is positive with a slope at or below 0 that is not significant."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": mean_u,
                         "statistic": ({"name": "t of the mean, cases of one day together", "value": t_u}
                                       if t_u is not None else None),
                         "threshold": thr},
        "supporting_check": {"name": sup_name, "value": slope, "passed": sup_passed,
                             "slope_t": slope_t} if True else None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
