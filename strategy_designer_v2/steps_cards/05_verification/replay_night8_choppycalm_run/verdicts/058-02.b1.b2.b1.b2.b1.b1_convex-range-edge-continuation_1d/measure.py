import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    COMP = "range_pos"
    MIN_CASES = 100

    def _get_comp(row_val, key):
        v = row_val
        if v is None:
            return np.nan
        if isinstance(v, float) and np.isnan(v):
            return np.nan
        if isinstance(v, str):
            try:
                v = json.loads(v)
            except Exception:
                return np.nan
        if not isinstance(v, dict):
            return np.nan
        c = v.get(COMP)
        if isinstance(c, str):
            try:
                c = json.loads(c)
            except Exception:
                return np.nan
        if not isinstance(c, dict):
            return np.nan
        x = c.get(key)
        try:
            return float(x)
        except Exception:
            return np.nan

    def raw_values(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        if "debug_info.components" in df.columns:
            return np.array([_get_comp(v, "last_history_value") for v in df["debug_info.components"]], dtype=float)
        return np.full(len(df), np.nan)

    def price_position(df):
        # Donchian position, bar t included, 20 bars, within the window only
        hh = df["high"].astype(float).rolling(20, min_periods=20).max()
        ll = df["low"].astype(float).rolling(20, min_periods=20).min()
        c = df["close"].astype(float)
        half = (hh - ll) / 2.0
        mid = (hh + ll) / 2.0
        pos = (c - mid) / half.replace(0, np.nan)
        return pos.to_numpy(dtype=float)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            raw = raw_values(df)
            pp = price_position(df)
            sit = np.where(np.isfinite(raw), raw, pp)
            act = f != 0
            n_active += int(act.sum())
            ok = act & np.isfinite(sit) & (np.sign(sit) == np.sign(f)) & (sit != 0)
            n_agree += int(ok.sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "pooled slope of 10-bar forward return minus coin's mean 10-bar return on the forecast"
    thr = "confirm: slope > 0 with t >= 2 (and top third of |forecast| beats bottom third); reject: slope < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("No active bars to check." if n_active == 0 else
                           "Fewer than 90% of bars with a non-zero forecast have its sign equal to the side of the close's "
                           "position in its 20-bar high-low range (long upper half, short lower half)."),
            "reading": "The situation's side is the sign of the raw range position (recomputed from prices where not recorded).",
        }

    # ---------- 2. criterion ----------
    rows = []
    coin_all = {}
    for coin, wins in bars.items():
        allr = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            c = df["close"].astype(float).to_numpy()
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for i in range(0, len(df) - H, H):
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H])) or c[i] <= 0:
                    continue
                r = c[i + H] / c[i] - 1.0
                allr.append(r)
                rows.append((coin, f[i], r, ts.iloc[i].floor("D")))
        coin_all[coin] = float(np.mean(allr)) if allr else np.nan

    d = pd.DataFrame(rows, columns=["coin", "f", "r", "day"])
    if len(d):
        d["mean"] = d["coin"].map(coin_all)
        d["ex"] = d["r"] - d["mean"]
        d = d[(d["f"] != 0) & np.isfinite(d["ex"]) & np.isfinite(d["f"])].copy()
    n_cases = int(len(d))
    n_days = int(d["day"].nunique()) if n_cases else 0
    counts = {"non-overlapping grid cases with a non-zero forecast": n_cases, "days": n_days}

    reading = ("Grid at positions 0,10,20,... of each window; coin's mean = mean of all its non-overlapping 10-bar grid returns "
               "over all windows; t = OLS slope with standard error clustered by UTC day (G/(G-1) correction); thirds = "
               "cases sorted by |forecast|, bottom and top n//3; the plan's 'else inconclusive' for too few cases is reported "
               "as 'not observable' per the workflow.")

    if n_cases < MIN_CASES:
        return {
            "status": "not observable",
            "situation_check": {"agreement": float(agreement), "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "Fewer than 100 non-overlapping grid cases with a non-zero forecast.",
            "reading": reading,
        }

    x = d["f"].to_numpy(float)
    y = d["ex"].to_numpy(float)
    xc = x - x.mean()
    sxx = float(np.sum(xc ** 2))
    slope = float(np.sum(xc * (y - y.mean())) / sxx) if sxx > 0 else np.nan
    if np.isfinite(slope):
        a = y.mean() - slope * x.mean()
        e = y - a - slope * x
        g = pd.Series(xc * e).groupby(d["day"].to_numpy()).sum().to_numpy()
        G = len(g)
        var = (G / (G - 1.0) if G > 1 else 1.0) * float(np.sum(g ** 2)) / sxx ** 2
        t = float(slope / np.sqrt(var)) if var > 0 else np.nan
    else:
        t = np.nan

    # supporting check
    dd = d.assign(af=np.abs(d["f"]), dirx=np.sign(d["f"]) * d["ex"]).sort_values("af", kind="mergesort")
    k = n_cases // 3
    bot = float(dd["dirx"].iloc[:k].mean()) if k > 0 else np.nan
    top = float(dd["dirx"].iloc[-k:].mean()) if k > 0 else np.nan
    diff = top - bot if (np.isfinite(top) and np.isfinite(bot)) else np.nan
    sup_pass = bool(np.isfinite(diff) and diff > 0)
    counts["top third cases"] = int(k)
    counts["bottom third cases"] = int(k)

    if np.isfinite(t) and slope > 0 and t >= 2 and sup_pass:
        status = "confirmed"
        dec = "The slope is positive with t >= 2 and the top third of |forecast| earns more in its direction than the bottom third."
    elif np.isfinite(t) and slope < 0 and t <= -2:
        status = "rejected"
        dec = "The slope is negative with t <= -2."
    else:
        status = "inconclusive"
        if np.isfinite(t) and slope > 0 and t >= 2:
            dec = "A positive slope with t >= 2 that fails the supporting check."
        else:
            dec = "A slope with |t| < 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {"name": main_name,
                         "value": None if not np.isfinite(slope) else float(slope),
                         "statistic": {"name": "t of OLS slope, clustered by day",
                                       "value": None if not np.isfinite(t) else float(t)},
                         "threshold": thr},
        "supporting_check": {"name": "top-third minus bottom-third |forecast| mean excess return in forecast's direction",
                             "value": None if not np.isfinite(diff) else float(diff),
                             "passed": sup_pass},
        "counts": counts,
        "decided_by": dec,
        "reading": reading,
    }
