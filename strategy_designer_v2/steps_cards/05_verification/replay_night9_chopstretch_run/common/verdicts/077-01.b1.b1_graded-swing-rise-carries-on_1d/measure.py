import json
import numpy as np
import pandas as pd

COMP_ID = "swing_rise"
H = 7
PERIOD = 14


def _to_utc(ts):
    s = pd.Series(ts)
    if pd.api.types.is_numeric_dtype(s):
        mx = float(np.nanmax(np.abs(s.values.astype(float)))) if len(s) else 0.0
        unit = "ms" if mx > 1e11 else "s"
        return pd.to_datetime(s, unit=unit, utc=True)
    return pd.to_datetime(s, utc=True)


def _raw_values(df):
    col = "debug_info.components.%s.last_history_value" % COMP_ID
    if col in df.columns:
        return pd.to_numeric(df[col], errors="coerce").values.astype(float)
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
            c = d.get(COMP_ID)
            if isinstance(c, str):
                try:
                    c = json.loads(c)
                except Exception:
                    c = None
            if isinstance(c, dict):
                try:
                    out[i] = float(c.get("last_history_value"))
                except (TypeError, ValueError):
                    pass
    return out


def _clustered_t_slope(x, y, g):
    n = len(x)
    if n < 3:
        return None, None
    xm = x.mean()
    dx = x - xm
    sxx = float(np.sum(dx * dx))
    if sxx <= 0:
        return None, None
    b = float(np.sum(dx * (y - y.mean())) / sxx)
    a = y.mean() - b * xm
    e = y - a - b * x
    sc = pd.Series(dx * e).groupby(g).sum().values
    G = len(sc)
    if G < 2:
        return b, None
    var = float(np.sum(sc ** 2)) / sxx ** 2 * G / (G - 1)
    if var <= 0:
        return b, None
    return b, b / np.sqrt(var)


def _clustered_t_mean(y, g):
    n = len(y)
    if n < 2:
        return (float(y.mean()) if n else None), None
    m = float(y.mean())
    sc = pd.Series(y - m).groupby(g).sum().values
    G = len(sc)
    if G < 2:
        return m, None
    var = float(np.sum(sc ** 2)) / n ** 2 * G / (G - 1)
    if var <= 0:
        return m, None
    return m, m / np.sqrt(var)


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values.astype(float)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            raw = _raw_values(df)
            # fallback where the raw value is missing: its sign is the sign of the 14-bar return
            ret14 = np.full(len(df), np.nan)
            if len(df) > PERIOD:
                ret14[PERIOD:] = close[PERIOD:] / close[:-PERIOD] - 1.0
            raw_sign = np.where(np.isfinite(raw), np.sign(raw), np.sign(ret14))
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & (fc > 0) & (raw_sign > 0)).sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("the forecast is not active on bars where the 14-day swing-scaled return is positive "
                           "on the long side for at least 90 % of its active bars" if n_active > 0 else
                           "the forecast is never active, so the config does not take the plan's long position "
                           "on positive swing-scaled rises"),
            "reading": "Situation = raw swing_rise value > 0 with forecast > 0; the profile is left to the regime check.",
        }

    # ---------- 2. criterion ----------
    rows = []
    drift = {}
    for coin, wins in bars.items():
        all_fwd = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values.astype(float)
            ts = _to_utc(df["timestamp"]).dt.floor("D").values
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                f = close[i + H] / close[i] - 1.0
                if not np.isfinite(f):
                    continue
                all_fwd.append(f)
                if rt[i] == "choppy" and ra[i] == "calm" and np.isfinite(fc[i]):
                    coin_rows.append((coin, ts[i], fc[i], f))
        if all_fwd:
            drift[coin] = float(np.mean(all_fwd))
            for c, d, f_, r in coin_rows:
                rows.append((c, d, f_, r - drift[c]))

    if rows:
        tab = pd.DataFrame(rows, columns=["coin", "day", "forecast", "unusual"])
    else:
        tab = pd.DataFrame(columns=["coin", "day", "forecast", "unusual"])

    pos = tab[tab["forecast"] > 0] if len(tab) else tab
    n_pos = int(len(pos))
    n_pos_days = int(pos["day"].nunique()) if n_pos else 0
    n_grid = int(len(tab))

    slope, t_slope = (None, None)
    if n_grid >= 3:
        slope, t_slope = _clustered_t_slope(tab["forecast"].values.astype(float),
                                            tab["unusual"].values.astype(float),
                                            tab["day"].values)
    sup_mean, sup_t = (None, None)
    if n_pos > 0:
        sup_mean, sup_t = _clustered_t_mean(pos["unusual"].values.astype(float), pos["day"].values)
    sup_pass = None if sup_mean is None else bool(sup_mean > 0)

    counts = {
        "grid cases with forecast > 0": n_pos,
        "distinct days of grid cases with forecast > 0": n_pos_days,
        "in-profile grid cases": n_grid,
    }

    if n_pos < 100 or n_pos_days < 50:
        status = "not observable"
        decided = ("Fewer than the plan's minimum of 100 grid cases with forecast > 0 on at least 50 distinct days "
                   "(%d cases on %d days)." % (n_pos, n_pos_days))
    elif slope is None or t_slope is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and t_slope >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 and the supporting mean unusual move is above 0."
    elif slope < 0 and t_slope <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2."
    elif slope > 0 and t_slope >= 2:
        status = "inconclusive"
        decided = "The slope is positive with t >= 2 but the supporting mean unusual move is at or below 0."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": "slope of 7-bar unusual move (forward return minus drift) on forecast, in-profile grid bars",
            "value": None if slope is None else float(slope),
            "statistic": None if t_slope is None else {"name": "t with deviations summed per day",
                                                       "value": float(t_slope)},
            "threshold": "confirm: slope > 0 with t >= 2 (and supporting mean > 0); reject: slope < 0 with t <= -2",
        },
        "supporting_check": {
            "name": "mean unusual 7-bar move over grid cases with forecast > 0 above 0",
            "value": None if sup_mean is None else float(sup_mean),
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": ("The slope is an OLS fit with intercept over all in-profile grid bars (regime_trend 'choppy' and "
                    "regime_agitation 'calm', forecast 0 included), the drift is the coin's mean 7-bar return on the "
                    "non-overlapping grid of all its windows, the per-day clustered variance carries a G/(G-1) "
                    "correction, and a missed minimum count gives 'not observable'."),
    }
