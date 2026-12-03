import json
import math

import numpy as np
import pandas as pd


def measure(bars):
    COMP = "range_pos"
    H = 5
    PERIOD = 20

    # ---------- helpers ----------
    def _parse_comp(cell):
        if cell is None:
            return np.nan
        if isinstance(cell, float) and np.isnan(cell):
            return np.nan
        d = cell
        if isinstance(cell, str):
            try:
                d = json.loads(cell)
            except Exception:
                return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(COMP)
        if isinstance(c, dict):
            v = c.get("last_history_value")
            try:
                return float(v) if v is not None else np.nan
            except Exception:
                return np.nan
        return np.nan

    def _raw_series(df):
        col = "debug_info.components.%s.last_history_value" % COMP
        if col in df.columns:
            raw = pd.to_numeric(df[col], errors="coerce").astype(float)
        elif "debug_info.components" in df.columns:
            raw = df["debug_info.components"].apply(_parse_comp).astype(float)
        else:
            raw = pd.Series(np.nan, index=df.index, dtype=float)
        # fallback: recompute the 20-bar high-low position from prices, inside the window
        hi = pd.to_numeric(df["high"], errors="coerce")
        lo = pd.to_numeric(df["low"], errors="coerce")
        cl = pd.to_numeric(df["close"], errors="coerce")
        hh = hi.rolling(PERIOD, min_periods=PERIOD).max()
        ll = lo.rolling(PERIOD, min_periods=PERIOD).min()
        half = (hh - ll) / 2.0
        mid = (hh + ll) / 2.0
        rec = ((cl - mid) / half.replace(0, np.nan) * 20.0).clip(-20, 20)
        raw = raw.where(raw.notna(), rec)
        return raw.reset_index(drop=True)

    # ---------- pass 1: situation check, coin means, cases ----------
    n_active = 0
    n_agree = 0
    coin_grid_returns = {}
    cases = []  # (coin, day, forecast, ret, raw)

    for coin, wins in bars.items():
        rets_all = []
        for w, df0 in wins.items():
            if df0 is None or len(df0) == 0:
                continue
            df = df0.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float)
            cl = pd.to_numeric(df["close"], errors="coerce").astype(float).values
            raw = _raw_series(df)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")

            # situation check on all active bars
            act = fc.notna() & (fc != 0)
            n_active += int(act.sum())
            agree = act & raw.notna() & (raw != 0) & (np.sign(raw) == np.sign(fc))
            n_agree += int(agree.sum())

            # non-overlapping grid
            n = len(df)
            for t in range(0, n, H):
                if t + H >= n:
                    continue
                c0, c1 = cl[t], cl[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                rets_all.append(r)
                f = fc.iloc[t]
                if np.isfinite(f) and f != 0:
                    day = ts.iloc[t]
                    day = day.strftime("%Y-%m-%d") if pd.notna(day) else "%s_%s_%d" % (coin, w, t)
                    cases.append((coin, day, float(f), r, float(raw.iloc[t]) if pd.notna(raw.iloc[t]) else np.nan))
        coin_grid_returns[coin] = float(np.mean(rets_all)) if rets_all else np.nan

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = (agreement is not None) and (agreement >= 0.9)

    main_name = "|forecast|-weighted mean signed excess 5-bar return"
    thr = "confirm: mean > 0 with t >= 2 and convexity check passes; reject: mean < 0 with t <= -2"
    reading = ("Situation side taken as the sign of the raw 20-day range position (positive = long, negative = short), "
               "recomputed from prices where unrecorded; the coin's mean 5-bar return is over all its grid bars in all "
               "windows; the day-pooled t uses per-day summed weighted deviations with a G/(G-1) correction; the "
               "supporting check splits cases into |raw| >= median (upper) and < median (lower) and compares "
               "mean signed excess divided by mean |raw| in each half; unmet minimum counts give 'not observable'.")

    if n_active > 0 and not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"grid cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of active bars have a forecast whose sign matches the side of the close's "
                           "position in its 20-day range (long above the middle, short below)."),
            "reading": reading,
        }

    # ---------- main measure ----------
    rows = []
    for coin, day, f, r, rw in cases:
        mu = coin_grid_returns.get(coin, np.nan)
        if not np.isfinite(mu):
            continue
        ex = r - mu
        rows.append((day, f, np.sign(f) * ex, rw))
    cdf = pd.DataFrame(rows, columns=["day", "f", "sx", "raw"])
    n_cases = int(len(cdf))
    n_days = int(cdf["day"].nunique()) if n_cases else 0
    counts = {"grid cases": n_cases, "distinct days": n_days}
    sc = {"agreement": float(agreement) if agreement is not None else None, "passed": bool(passed) if n_active > 0 else None}

    if n_cases < 100 or n_days < 60:
        return {
            "status": "not observable",
            "situation_check": sc,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "The plan's minimum of 100 grid cases on 60 distinct days is not reached (%d cases on %d days)."
                          % (n_cases, n_days),
            "reading": reading,
        }

    w = cdf["f"].abs().values
    x = cdf["sx"].values
    W = w.sum()
    m = float((w * x).sum() / W)
    dev = pd.Series(w * (x - m)).groupby(cdf["day"].values).sum().values
    G = len(dev)
    var = (G / (G - 1.0)) * float((dev ** 2).sum()) / (W ** 2) if G > 1 else np.nan
    se = math.sqrt(var) if np.isfinite(var) else np.nan
    t = float(m / se) if (np.isfinite(se) and se > 0) else 0.0

    # ---------- supporting check ----------
    s = cdf[cdf["raw"].notna()].copy()
    s["ar"] = s["raw"].abs()
    sup_val = None
    sup_pass = False
    if len(s) > 0:
        med = float(s["ar"].median())
        up = s[s["ar"] >= med]
        lo = s[s["ar"] < med]
        if len(up) > 0 and len(lo) > 0 and up["ar"].mean() > 0 and lo["ar"].mean() > 0:
            u = float(up["sx"].mean() / up["ar"].mean())
            l = float(lo["sx"].mean() / lo["ar"].mean())
            sup_val = u - l
            sup_pass = bool(u > l)
    supporting = {"name": "upper minus lower half: mean signed excess per unit |raw position|",
                  "value": sup_val, "passed": sup_pass}

    if m > 0 and t >= 2:
        if sup_pass:
            status = "confirmed"
            dec = "The weighted mean signed excess return is above 0 with t >= 2 and the convexity check passes."
        else:
            status = "inconclusive"
            dec = "The main measure meets the confirm rule but the convexity check fails, which the plan calls inconclusive."
    elif m < 0 and t <= -2:
        status = "rejected"
        dec = "The weighted mean signed excess return is below 0 with t <= -2."
    else:
        status = "inconclusive"
        dec = "The t of the weighted mean signed excess return lies between -2 and 2."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": {"name": main_name, "value": m,
                         "statistic": {"name": "t, cases of one day pooled", "value": t},
                         "threshold": thr},
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": dec,
        "reading": reading,
    }
