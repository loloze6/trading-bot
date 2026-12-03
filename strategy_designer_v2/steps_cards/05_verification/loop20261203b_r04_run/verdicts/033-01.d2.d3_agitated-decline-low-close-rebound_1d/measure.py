import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "low_close"
    FLAT_COL = "debug_info.components.%s.last_history_value" % COMP

    def _raw_from_components(cell):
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
        if not isinstance(c, dict):
            return np.nan
        v = c.get("last_history_value")
        try:
            return float(v) if v is not None else np.nan
        except Exception:
            return np.nan

    def _raw_position(df):
        if FLAT_COL in df.columns:
            raw = pd.to_numeric(df[FLAT_COL], errors="coerce")
        elif "debug_info.components" in df.columns:
            raw = df["debug_info.components"].apply(_raw_from_components).astype(float)
        else:
            raw = pd.Series(np.nan, index=df.index)
        # Fallback from prices where the component is not recorded:
        # position in the day's own range, -20 at the low, +20 at the high, 0 at the middle.
        hi = pd.to_numeric(df["high"], errors="coerce")
        lo = pd.to_numeric(df["low"], errors="coerce")
        cl = pd.to_numeric(df["close"], errors="coerce")
        rng = hi - lo
        pos = pd.Series(np.where(rng > 0, ((cl - lo) / rng.where(rng > 0) - 0.5) * 40.0, 0.0),
                        index=df.index)
        return raw.where(raw.notna(), pos)

    # ---------- 1. situation check (all bars, regime not part of it) ----------
    n_active = 0
    n_agree = 0
    # ---------- 2. collect cases for the criterion ----------
    rows = []
    for coin in sorted(bars.keys()):
        wins = bars[coin]
        coin_rets = []
        coin_rows = []
        for w in sorted(wins.keys()):
            df = wins[w]
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _raw_position(df)
            active = fc.notna() & (fc != 0)
            situ = raw.notna() & (raw < 0) & (fc > 0)
            n_active += int(active.sum())
            n_agree += int((active & situ).sum())

            cl = pd.to_numeric(df["close"], errors="coerce")
            nxt = cl.shift(-1) / cl - 1.0  # inside the window only
            coin_rets.append(nxt.dropna().values)
            reg = (df["regime_trend"].astype(str) == "falling") & \
                  (df["regime_agitation"].astype(str) == "agitated")
            sel = reg & (fc > 0) & nxt.notna()
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for i in np.where(sel.values)[0]:
                coin_rows.append((coin, ts.iloc[i].normalize(), float(fc.iloc[i]), float(nxt.iloc[i])))
        allr = np.concatenate(coin_rets) if coin_rets else np.array([])
        mu = float(np.mean(allr)) if len(allr) else np.nan
        for (c, d, f, r) in coin_rows:
            rows.append((c, d, f, r - mu))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.9)

    main_name = "forecast-weighted mean next-day excess return (over coin's all-window mean daily return)"
    thr = "confirm: > 0 with t >= 2 and check > 0; reject: < 0 with t <= -2; else inconclusive; < 30 active bars not observable"
    reading = ("Situation = raw low_close position < 0 (lower half) with forecast > 0, raw from last_history_value or from prices where unrecorded; "
               "active bars for the minimum = falling+agitated bars with forecast > 0 and a next-day return in the same window; "
               "t = weighted mean / clustered SE where per-day sums of w*(excess - mean) form the variance (D/(D-1) correction); "
               "halves split by forecast rank (stable sort, lower = first floor(n/2)); the plan's '<30 active bars' minimum is reported as not observable.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Only %.1f%% of bars with a non-zero forecast are long bars with the close in the lower half "
                           "of the day's range, below the 90%% required." % (100 * agreement)),
            "reading": reading,
        }

    n = len(rows)
    counts = {"active bars": int(n)}
    sit = {"agreement": (float(agreement) if agreement is not None else None), "passed": True}

    if n < 30:
        return {
            "status": "not observable",
            "situation_check": sit,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "Fewer than 30 active bars (pooled across coins and windows): %d." % n,
            "reading": reading,
        }

    cs = pd.DataFrame(rows, columns=["coin", "day", "f", "x"])
    W = cs["f"].sum()
    m = float((cs["f"] * cs["x"]).sum() / W)
    cs["u"] = cs["f"] * (cs["x"] - m)
    U = cs.groupby("day")["u"].sum().values
    D = len(U)
    if D > 1:
        var = (U ** 2).sum() / (W ** 2) * D / (D - 1)
        se = float(np.sqrt(var))
        t = float(m / se) if se > 0 else float("nan")
    else:
        t = float("nan")
    counts["days"] = int(D)

    order = np.argsort(cs["f"].values, kind="mergesort")
    k = n // 2
    low_idx = order[:k]
    up_idx = order[k:]
    diff = float(cs["x"].values[up_idx].mean() - cs["x"].values[low_idx].mean())
    check_pass = bool(diff > 0)

    if np.isfinite(t) and m > 0 and t >= 2 and check_pass:
        status = "confirmed"
        dec = "Forecast-weighted mean excess return above 0 with t >= 2, and upper-minus-lower half difference above 0."
    elif np.isfinite(t) and m < 0 and t <= -2:
        status = "rejected"
        dec = "Forecast-weighted mean excess return below 0 with t <= -2."
    elif np.isfinite(t) and m > 0 and t >= 2 and not check_pass:
        status = "inconclusive"
        dec = "Main measure meets the confirm rule but the supporting check is not above 0."
    else:
        status = "inconclusive"
        dec = "The t of the forecast-weighted mean excess return lies between -2 and 2 (or is undefined)."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": {"name": main_name, "value": m,
                         "statistic": {"name": "t of weighted mean (deviations summed per day)",
                                       "value": (t if np.isfinite(t) else None)},
                         "threshold": thr},
        "supporting_check": {"name": "mean excess return, upper half of forecasts minus lower half",
                             "value": diff, "passed": check_pass},
        "counts": counts,
        "decided_by": dec,
        "reading": reading,
    }
