import json
import re

import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    COMP = "market_move"
    EPS = 1e-12

    def _parse_comp(cell, key):
        if cell is None:
            return np.nan
        if isinstance(cell, float) and np.isnan(cell):
            return np.nan
        d = cell
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(COMP)
        if isinstance(c, str):
            try:
                c = json.loads(c)
            except Exception:
                return np.nan
        if not isinstance(c, dict):
            return np.nan
        v = c.get(key)
        try:
            return float(v)
        except Exception:
            return np.nan

    def _raw_component(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            raw = pd.to_numeric(df[flat], errors="coerce")
        elif "debug_info.components" in df.columns:
            raw = df["debug_info.components"].apply(lambda c: _parse_comp(c, "last_history_value"))
            raw = pd.to_numeric(raw, errors="coerce")
        else:
            raw = pd.Series(np.nan, index=df.index)
        # Fallback where not recorded: the run's coins' mean 3-bar log move, inside the window.
        if raw.isna().any():
            close_cols = ["close"] + [c for c in df.columns if re.fullmatch(r"other_close_\d+", str(c))]
            moves = []
            for c in close_cols:
                p = pd.to_numeric(df[c], errors="coerce")
                p = p.where(p > 0)
                moves.append(np.log(p / p.shift(H)))
            rec = pd.concat(moves, axis=1).mean(axis=1, skipna=True)
            raw = raw.fillna(rec)
        return raw.values

    # ---------- prepare windows ----------
    prepared = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True).copy()
            d["_ts"] = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            d["_close"] = pd.to_numeric(d["close"], errors="coerce")
            d["_fc"] = pd.to_numeric(d["forecast"], errors="coerce")
            d["_raw"] = _raw_component(d)
            prepared[(coin, w)] = d

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    for d in prepared.values():
        fc = d["_fc"].values
        raw = d["_raw"].values
        active = np.isfinite(fc) & (np.abs(fc) > EPS)
        n_active += int(active.sum())
        ok = active & np.isfinite(raw) & (np.abs(raw) > EPS) & (np.sign(raw) == np.sign(fc))
        n_agree += int(ok.sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "mean forecast-weighted unusual 3-day return"
    threshold = "confirm: mean > 0 with day-clustered t >= 2; reject: mean < 0 with day-clustered t <= -2; else inconclusive; at least 100 distinct grid days with cases in the rising regime"
    reading = ("Situation = market_move raw value nonzero with forecast sign equal to its sign (regime left to the regime columns); "
               "cases are grid bars (positions 0,3,6,... of each window) with regime_trend 'rising', nonzero forecast and a 3-bar forward close inside the window; "
               "the coin's mean 3-bar return is over all grid bars of all its windows; days are UTC calendar dates of the case bars; "
               "day-clustered t = mean / (sqrt(G/(G-1) * sum over days of summed deviations squared) / n).")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in the situation on its side": int(n_agree)},
            "decided_by": ("Only %.1f%% of the bars with a nonzero forecast have a nonzero 3-day market move with the forecast on its side "
                           "(long after a broad rise, short after a broad fall), below 90%%." % (100.0 * agreement)),
            "reading": reading,
        }

    # ---------- coin normal drift: mean non-overlapping 3-bar return over all windows ----------
    coin_rets = {}
    for (coin, w), d in prepared.items():
        c = d["_close"].values
        n = len(c)
        for i in range(0, n, H):
            if i + H < n and np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                coin_rets.setdefault(coin, []).append(c[i + H] / c[i] - 1.0)
    coin_mean = {k: float(np.mean(v)) for k, v in coin_rets.items() if len(v) > 0}

    # ---------- cases ----------
    vals = []
    days = []
    for (coin, w), d in prepared.items():
        if coin not in coin_mean:
            continue
        c = d["_close"].values
        fc = d["_fc"].values
        rt = d["regime_trend"].astype(str).values
        ts = d["_ts"]
        n = len(c)
        for i in range(0, n, H):
            if i + H >= n:
                continue
            if rt[i] != "rising":
                continue
            if not (np.isfinite(fc[i]) and abs(fc[i]) > EPS):
                continue
            if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                continue
            if pd.isna(ts.iloc[i]):
                continue
            r = c[i + H] / c[i] - 1.0
            vals.append((fc[i] / 10.0) * (r - coin_mean[coin]))
            days.append(ts.iloc[i].floor("D"))

    n_cases = len(vals)
    n_days = len(set(days))
    mean_val = float(np.mean(vals)) if n_cases > 0 else None

    t_val = None
    if n_cases > 0 and n_days > 1:
        x = np.asarray(vals, dtype=float)
        dev = pd.Series(x - x.mean()).groupby(pd.Series(days)).sum().values
        G = len(dev)
        var = (G / (G - 1.0)) * float(np.sum(dev ** 2)) / (n_cases ** 2)
        if var > 0:
            t_val = float(x.mean() / np.sqrt(var))

    counts = {"distinct grid days holding cases in the rising regime": int(n_days), "cases": int(n_cases)}
    statistic = {"name": "day-clustered t", "value": t_val} if t_val is not None else None
    sit = {"agreement": (float(agreement) if agreement is not None else None), "passed": True}

    if n_days < 100:
        status = "not observable"
        decided = "Fewer than 100 distinct grid days hold cases in the rising regime (%d), the plan's minimum." % n_days
    elif t_val is None:
        status = "inconclusive"
        decided = "The day-clustered t could not be computed, so the result meets neither the confirm nor the reject rule."
    elif mean_val > 0 and t_val >= 2:
        status = "confirmed"
        decided = "The mean forecast-weighted unusual 3-day return is above 0 with a day-clustered t of 2 or more."
    elif mean_val < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean forecast-weighted unusual 3-day return is below 0 with a day-clustered t of -2 or less."
    else:
        status = "inconclusive"
        decided = "The day-clustered t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": {"name": main_name, "value": mean_val, "statistic": statistic, "threshold": threshold},
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
