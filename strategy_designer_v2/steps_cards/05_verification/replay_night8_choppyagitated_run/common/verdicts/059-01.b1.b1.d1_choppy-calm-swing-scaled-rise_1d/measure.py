import json
import numpy as np
import pandas as pd
from scipy import stats

HORIZON = 14
BAND = 2.0
COMP_ID = "scaled_rise"
SIT_THRESHOLD = 1.0
MIN_DAYS = 30


def _component_raw(df):
    """Raw value of the strategy component scaled_rise (last_history_value), NaN where not recorded."""
    n = len(df)
    out = np.full(n, np.nan)
    flat = f"debug_info.components.{COMP_ID}.last_history_value"
    if flat in df.columns:
        out = pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        return out
    if "debug_info.components" in df.columns:
        col = df["debug_info.components"].tolist()
        for i, v in enumerate(col):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(COMP_ID)
                if isinstance(c, str):
                    try:
                        c = json.loads(c)
                    except Exception:
                        c = None
                if isinstance(c, dict):
                    val = c.get("last_history_value")
                    try:
                        out[i] = float(val)
                    except Exception:
                        pass
    return out


def _recompute_raw(close):
    """7-bar return over the mean absolute overlapping 7-bar return of the last 30 bars (inside the window only)."""
    r7 = close / close.shift(7) - 1.0
    base = r7.abs().rolling(30, min_periods=30).mean()
    v = r7 / base
    v[base == 0] = np.nan
    return v.to_numpy(dtype=float)


def _bets(f):
    """Long bets: a rise of the forecast of at least BAND from its lowest long level since the last bet (from 0 after flat/short)."""
    n = len(f)
    bet = np.zeros(n, dtype=bool)
    ref = None
    prev_long = False
    for i in range(n):
        x = f[i]
        if x > 0:
            if not prev_long:
                ref = 0.0
            if x - ref >= BAND - 1e-12:
                bet[i] = True
                ref = x
            else:
                ref = min(ref, x)
            prev_long = True
        else:
            prev_long = False
            ref = None
    return bet


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            raw = _component_raw(df)
            rec = _recompute_raw(close)
            val = np.where(np.isnan(raw), rec, raw)
            active = f != 0
            sit = (~np.isnan(val)) & (val >= SIT_THRESHOLD - 1e-9)
            n_active += int(active.sum())
            n_agree += int((active & sit & (f > 0)).sum())
            ts = pd.to_datetime(df["timestamp"], utc=True)
            prepared[(coin, w)] = (close.to_numpy(dtype=float), f, ts)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean 14-bar unusual move of the long cases (return minus the coin's normal 14-bar drift)"
    thr = "confirm: mean > 0 with day-clustered t >= 2 and slope > 0; reject: mean < 0 with t <= -2"
    sup_name = "least-squares slope of the 14-bar unusual move on the forecast at the signal bar"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active_bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars where the 7-day return "
                           "scaled by its mean absolute 7-day return over 30 bars is at least 1"
                           if n_active > 0 else "No bar has a non-zero forecast, so the plan's long situation is never traded"),
            "reading": "none",
        }

    # ---------- 2. criterion ----------
    # normal drift per coin: mean of non-overlapping 14-bar returns over all its windows
    drift_samples = {}
    for (coin, w), (c, f, ts) in prepared.items():
        n = len(c)
        for p in range(0, n - HORIZON, HORIZON):
            r = c[p + HORIZON] / c[p] - 1.0
            if np.isfinite(r):
                drift_samples.setdefault(coin, []).append(r)
    drift = {k: float(np.mean(v)) for k, v in drift_samples.items() if len(v) > 0}

    cases_u, cases_f, cases_day = [], [], []
    for (coin, w), (c, f, ts) in prepared.items():
        if coin not in drift:
            continue
        n = len(c)
        bet = _bets(f)
        for start in range(0, n, HORIZON):
            idx = np.where(bet[start:min(start + HORIZON, n)])[0]
            if len(idx) == 0:
                continue
            t = start + int(idx[0])
            if t + HORIZON >= n:
                continue
            r = c[t + HORIZON] / c[t] - 1.0
            if not np.isfinite(r):
                continue
            cases_u.append(r - drift[coin])
            cases_f.append(f[t])
            cases_day.append(ts.iloc[t].normalize())

    u = np.asarray(cases_u, dtype=float)
    fv = np.asarray(cases_f, dtype=float)
    n_cases = int(len(u))
    n_days = int(len(set(cases_day)))

    mean_u = float(u.mean()) if n_cases > 0 else None
    t_stat = None
    if n_cases > 0 and n_days >= 2:
        dev = pd.Series(u - u.mean()).groupby(pd.Series(cases_day)).sum().to_numpy()
        G = len(dev)
        se = np.sqrt(G / (G - 1) * np.sum(dev ** 2)) / n_cases
        if se > 0:
            t_stat = float(mean_u / se)

    slope = None
    if n_cases >= 2 and np.unique(fv).size >= 2:
        slope = float(stats.linregress(fv, u).slope)
    slope_pass = None if slope is None else bool(slope > 0)

    counts = {"cases on distinct days": n_days, "cases": n_cases}
    reading = ("A case is the first long bet (forecast rise of at least 2 points from its lowest long level since the "
               "last bet, from 0 after flat) in each 14-bar grid cell counted from each window's first row, dropped if "
               "its 14-bar return leaves the window; the normal drift is the coin's mean non-overlapping 14-bar return "
               "on the same grid over all its windows; the day-clustered t uses the G/(G-1) correction so it equals the "
               "ordinary t with one case per day.")

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"The cases fall on {n_days} distinct days, fewer than the plan's minimum of 30."
    elif t_stat is not None and mean_u > 0 and t_stat >= 2 and slope_pass is True:
        status = "confirmed"
        decided = "The mean unusual move is positive with t >= 2 and the supporting slope is above 0."
    elif t_stat is not None and mean_u < 0 and t_stat <= -2:
        status = "rejected"
        decided = "The mean unusual move is negative with t <= -2."
    elif t_stat is not None and t_stat >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting slope is not positive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_u,
            "statistic": None if t_stat is None else {"name": "t of the mean, cases of one day taken together", "value": t_stat},
            "threshold": thr,
        },
        "supporting_check": {"name": sup_name, "value": slope, "passed": slope_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
