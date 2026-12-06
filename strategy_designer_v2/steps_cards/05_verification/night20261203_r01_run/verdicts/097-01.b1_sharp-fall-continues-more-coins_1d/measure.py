import json
import numpy as np
import pandas as pd
from scipy import stats

COMP_ID = "scaled_fall_3d"
H = 10
BAND = 2.0


def _raw_component(df):
    """Raw value of the config's component (last_history_value); NaN where not recorded."""
    flat = "debug_info.components.%s.last_history_value" % COMP_ID
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
    out = np.full(len(df), np.nan)
    if "debug_info.components" in df.columns:
        for i, v in enumerate(df["debug_info.components"].to_numpy()):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(COMP_ID)
                if isinstance(c, dict):
                    x = c.get("last_history_value")
                    try:
                        out[i] = float(x)
                    except (TypeError, ValueError):
                        pass
    return out


def _recompute_raw(close):
    """3-day return over 20-day std of daily returns (times sqrt(3)); sign is what matters."""
    s = pd.Series(close)
    r1 = s.pct_change()
    r3 = s / s.shift(3) - 1.0
    sd = r1.rolling(20).std()
    return (r3 / sd * np.sqrt(3)).to_numpy(dtype=float)


def _short_bets(fc):
    """Bars where the short forecast rises in size by >= BAND from its lowest level on that side since the last bet."""
    s = np.where(fc < 0, -fc, 0.0)
    bets = np.zeros(len(fc), dtype=bool)
    ref = 0.0
    for i in range(len(fc)):
        if not np.isfinite(fc[i]) or s[i] <= 0:
            ref = 0.0
            continue
        if s[i] - ref >= BAND:
            bets[i] = True
            ref = s[i]
        else:
            ref = min(ref, s[i])
    return bets


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_component(df)
            rec = _recompute_raw(close)
            raw = np.where(np.isfinite(raw), raw, rec)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & np.isfinite(raw) & (raw < 0) & (fc < 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "mean short-direction unusual 10-bar move per short bet"
    threshold = "confirm: mean > 0 with day-grouped t >= 2 and slope check passed; reject: mean < 0 with t <= -2"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": 0, "distinct days": 0, "active bars": n_active},
            "decided_by": ("No active bars in the record." if agreement is None else
                           "Only %.1f%% of the active bars are short bars after a 3-day fall (scaled 3-day return < 0), below 90%%." % (100 * agreement)),
            "reading": "Situation taken as a negative raw scaled 3-day return with a short forecast; the regime is left to the regime columns.",
        }

    # ---------- 2. criterion ----------
    cases = []  # (coin, day, ret, |forecast|)
    drift = {}
    for coin, wins in bars.items():
        grid_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for p in range(0, n - H, H):
                a, b = close[p], close[p + H]
                if np.isfinite(a) and np.isfinite(b) and a > 0:
                    grid_rets.append(b / a - 1.0)
            bets = _short_bets(fc)
            for start in range(0, n, H):
                idx = np.where(bets[start:start + H])[0]
                if len(idx) == 0:
                    continue
                t = start + int(idx[0])
                if t + H >= n:
                    continue
                a, b = close[t], close[t + H]
                if not (np.isfinite(a) and np.isfinite(b) and a > 0):
                    continue
                cases.append((coin, ts.iloc[t].strftime("%Y-%m-%d"), b / a - 1.0, abs(fc[t])))
        drift[coin] = float(np.mean(grid_rets)) if grid_rets else np.nan

    rows = [(c, d, -(r - drift[c]), f) for (c, d, r, f) in cases if np.isfinite(drift.get(c, np.nan))]
    n_cases = len(rows)
    days = sorted(set(r[1] for r in rows))
    n_days = len(days)
    counts = {"cases": n_cases, "distinct days": n_days}

    reading = ("A case is the first short bet (forecast size rising >= 2 points from its lowest short level since the last bet) "
               "in each 10-bar grid cell of a window, with no extra regime filter since the forecast is already flat outside it; "
               "the main t uses day-clustered deviations, the slope t is the ordinary OLS t, and too few cases give 'not observable'.")

    if n_cases < 30 or n_days < 30:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": (float(np.mean([r[2] for r in rows])) if rows else None),
                             "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "The plan's minimum of 30 cases on 30 distinct days is not reached (%d cases on %d days)." % (n_cases, n_days),
            "reading": reading,
        }

    u = np.array([r[2] for r in rows], dtype=float)
    f = np.array([r[3] for r in rows], dtype=float)
    dkeys = np.array([r[1] for r in rows])
    m = float(u.mean())
    dev = pd.Series(u - m).groupby(dkeys).sum().to_numpy()
    G = len(dev)
    var = (dev ** 2).sum() / (n_cases ** 2) * (G / (G - 1.0))
    t_main = float(m / np.sqrt(var)) if var > 0 else 0.0

    slope_val, slope_t, slope_ok = None, None, False
    if np.ptp(f) > 0:
        lr = stats.linregress(f, u)
        slope_val = float(lr.slope)
        slope_t = float(lr.slope / lr.stderr) if lr.stderr > 0 else 0.0
        slope_ok = bool(slope_val > 0 and slope_t >= 1.0)

    if m > 0 and t_main >= 2 and slope_ok:
        status = "confirmed"
        decided = "Mean short-direction unusual move is positive with t >= 2 and the slope on |forecast| is positive with t >= 1."
    elif m < 0 and t_main <= -2:
        status = "rejected"
        decided = "Mean short-direction unusual move is negative with t <= -2: the coins rebound beyond their normal drift."
    elif m > 0 and t_main >= 2:
        status = "inconclusive"
        decided = "Main t >= 2 but the slope check failed (slope not > 0 with t >= 1), which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "Main t is between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": m,
                         "statistic": {"name": "t of the mean, cases grouped by day", "value": t_main},
                         "threshold": threshold},
        "supporting_check": {"name": "slope of unusual move on |forecast| (OLS t >= 1)",
                             "value": slope_val, "slope_t": slope_t, "passed": slope_ok},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
