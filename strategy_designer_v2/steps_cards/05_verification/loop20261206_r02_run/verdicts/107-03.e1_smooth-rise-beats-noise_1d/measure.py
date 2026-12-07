import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    RAW = "debug_info.components.smooth_rise.last_history_value"
    MIN_CASES = 100

    def _prep(df):
        d = df.copy()
        d["timestamp"] = pd.to_datetime(d["timestamp"], utc=True)
        d = d.sort_values("timestamp").reset_index(drop=True)
        for c in ["close", "forecast", "postRebalance_total_value", RAW]:
            if c in d.columns:
                d[c] = pd.to_numeric(d[c], errors="coerce")
            else:
                d[c] = np.nan
        d["rc"] = (d["regime_trend"].astype(str) == "rising") & (d["regime_agitation"].astype(str) == "calm")
        return d

    data = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            data[(coin, w)] = _prep(df)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for (coin, w), d in data.items():
        close = d["close"].values
        raw = d[RAW].values.astype(float)
        # fallback for a missing raw value: the ratio's sign is the sign of the 20-bar return
        ret20 = pd.Series(close).pct_change(20).values
        raw_used = np.where(np.isnan(raw), ret20, raw)
        f = d["forecast"].values
        active = np.isfinite(f) & (f != 0)
        situ = np.isfinite(raw_used) & (raw_used > 0)
        n_active += int(active.sum())
        n_agree += int((active & situ & (f > 0)).sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "OLS slope of next 5-day return minus coin's mean 5-day return on the forecast (rising-calm grid bars)"
    thr = "confirm: slope > 0 with t >= 2 and supporting check passes; reject: slope < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars with a positive 20-day "
                           "volatility-scaled return, so the config does not take the plan's situation on its side."
                           if n_active > 0 else "The record has no bar with a non-zero forecast."),
            "reading": "The situation is a positive raw ratio (long side); the regime is left to the regime columns as instructed.",
        }

    # ---------- 2. main measure ----------
    grid_rows = []
    for (coin, w), d in data.items():
        close = d["close"].values
        n = len(d)
        for i in range(0, n, H):
            if i + H < n and np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0:
                grid_rows.append({
                    "coin": coin,
                    "day": d["timestamp"].iloc[i].floor("D"),
                    "ret": close[i + H] / close[i] - 1.0,
                    "f": d["forecast"].iloc[i],
                    "rc": bool(d["rc"].iloc[i]),
                })
    g = pd.DataFrame(grid_rows, columns=["coin", "day", "ret", "f", "rc"])
    coin_mean = g.groupby("coin")["ret"].mean() if len(g) else pd.Series(dtype=float)
    if len(g):
        g["y"] = g["ret"] - g["coin"].map(coin_mean)
    else:
        g["y"] = []
    s = g[g["rc"] & np.isfinite(g["f"]) & np.isfinite(g["y"])].copy()
    n_pos = int((s["f"] > 0).sum())
    n_cases = int(len(s))
    n_days = int(s["day"].nunique()) if n_cases else 0

    slope = None
    tval = None
    if n_cases >= 3 and s["f"].var() > 0:
        x = s["f"].values.astype(float)
        y = s["y"].values.astype(float)
        xm, ym = x.mean(), y.mean()
        sxx = np.sum((x - xm) ** 2)
        b = np.sum((x - xm) * (y - ym)) / sxx
        a = ym - b * xm
        e = y - a - b * x
        s["score"] = (x - xm) * e
        per_day = s.groupby("day")["score"].sum().values
        G = len(per_day)
        if G > 1:
            var_b = (G / (G - 1)) * np.sum(per_day ** 2) / sxx ** 2
            if var_b > 0:
                tval = float(b / np.sqrt(var_b))
        slope = float(b)

    # ---------- supporting check ----------
    rows = []
    for (coin, w), d in data.items():
        v = d["postRebalance_total_value"].values
        c = d["close"].values
        for i in range(len(d) - 1):
            if not d["rc"].iloc[i]:
                continue
            if np.isfinite(v[i]) and np.isfinite(v[i + 1]) and v[i] > 0 and np.isfinite(c[i]) and np.isfinite(c[i + 1]) and c[i] > 0:
                rows.append({"day": d["timestamp"].iloc[i].floor("D"),
                             "book": v[i + 1] / v[i] - 1.0,
                             "hold": c[i + 1] / c[i] - 1.0})
    sup_val = None
    sup_pass = None
    if rows:
        r = pd.DataFrame(rows).groupby("day")[["book", "hold"]].mean()

        def sharpe(x):
            x = np.asarray(x, float)
            if len(x) < 2 or np.std(x, ddof=1) == 0:
                return None
            return float(np.mean(x) / np.std(x, ddof=1) * np.sqrt(365))

        sb, sh = sharpe(r["book"]), sharpe(r["hold"])
        if sb is not None and sh is not None:
            sup_val = sb - sh
            sup_pass = bool(sup_val > 0)

    counts = {"grid cases on rising-calm bars with a forecast above 0": n_pos,
              "grid cases on rising-calm bars": n_cases,
              "days of the grid cases": n_days}

    if n_pos < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_pos} grid cases on rising-calm bars with a forecast above 0, below the required 100."
    elif slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed (no spread of the forecast or a single day)."
    elif slope > 0 and tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 and the book's Sharpe minus holding's on regime days is above 0."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2."
    elif slope > 0 and tval >= 2:
        status = "inconclusive"
        decided = "A positive slope with t >= 2 whose supporting check fails."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": ({"name": "OLS slope t, day-clustered", "value": tval} if tval is not None else None),
                         "threshold": thr},
        "supporting_check": {"name": "book Sharpe minus holding Sharpe on rising-calm days", "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": ("The regression uses every rising-calm grid bar (forecast 0 included) with the coin's mean taken over all its grid "
                    "returns, the t sums the score terms per UTC day (cluster-robust with a G/(G-1) factor), the book's regime-day return is "
                    "postRebalance_total_value from that close to the next, and a missing minimum count gives 'not observable' as the workflow requires."),
    }
