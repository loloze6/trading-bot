import numpy as np
import pandas as pd


def measure(bars):
    H = 14
    RAW = "debug_info.components.lead.last_history_value"

    def lead_from_prices(df):
        # The coin's 14-bar log move minus the average 14-bar log move of the run's coins.
        # The coin itself is included in that average, as the component does.
        own = np.log(df["close"].astype(float) / df["close"].astype(float).shift(H))
        moves = [own]
        for c in df.columns:
            if c.startswith("other_close_"):
                oc = pd.to_numeric(df[c], errors="coerce").astype(float)
                moves.append(np.log(oc / oc.shift(H)))
        avg = pd.concat(moves, axis=1).mean(axis=1, skipna=True)
        return own - avg

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            raw = raw.where(raw.notna(), lead_from_prices(df))
            active = f != 0
            n_active += int(active.sum())
            # Situation: the coin leads the market (raw lead > 0). Expected side: long.
            n_agree += int((active & (raw > 0) & (f > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": "forecast-weighted mean 14-bar excess return",
                             "value": None, "statistic": None,
                             "threshold": "> 0 with t >= 2 to confirm; < 0 with t <= -2 to reject"},
            "supporting_check": None,
            "counts": {"grid cells with forecast > 0": None, "distinct dates": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars on which "
                           "the coin's 14-day return leads the market's average (raw lead > 0)"
                           if n_active > 0 else "The record has no bar with a non-zero forecast."),
            "reading": "none",
        }

    # ---------- 2. Criterion ----------
    # Grid cells: positions 0, 14, 28, ... of each window, with a 14-bar forward return inside the window.
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            f = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0):
                    continue
                rows.append({"coin": coin,
                             "date": ts.iloc[i].normalize(),
                             "f": f[i],
                             "ret": close[i + H] / close[i] - 1.0})
    cells = pd.DataFrame(rows, columns=["coin", "date", "f", "ret"])

    # Normal drift: the coin's mean 14-bar return over all its grid cells, in all windows.
    drift = cells.groupby("coin")["ret"].mean() if len(cells) else pd.Series(dtype=float)
    sig = cells[(cells["f"] > 0) & cells["f"].notna()].copy()
    sig["excess"] = sig["ret"] - sig["coin"].map(drift)
    sig = sig[np.isfinite(sig["excess"])]

    n_cells = int(len(sig))
    n_dates = int(sig["date"].nunique()) if n_cells else 0
    counts = {"grid cells with forecast > 0": n_cells, "distinct dates": n_dates}
    threshold = "> 0 with t >= 2 (and slope > 0) to confirm; < 0 with t <= -2 to reject"
    reading = ("Normal drift is each coin's mean 14-bar return over all its non-overlapping grid cells in all "
               "windows. The t of the forecast-weighted mean uses a date-clustered standard error, "
               "sqrt(G/(G-1) * sum over dates of (sum of f*(excess-mean))^2) / sum(f). Following the workflow, "
               "the plan's minimum counts, if not reached, give 'not observable'.")

    if n_cells < 100 or n_dates < 50:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": "forecast-weighted mean 14-bar excess return",
                             "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "OLS slope of excess return on forecast", "value": None, "passed": None},
            "counts": counts,
            "decided_by": "The plan needs at least 100 grid cells with forecast > 0 on at least 50 distinct dates; "
                          "this record has %d cells on %d dates." % (n_cells, n_dates),
            "reading": reading,
        }

    wts = sig["f"].values.astype(float)
    e = sig["excess"].values.astype(float)
    W = wts.sum()
    m = float((wts * e).sum() / W)
    dev = pd.Series(wts * (e - m), index=sig.index).groupby(sig["date"].values).sum().values
    G = len(dev)
    var = (G / (G - 1.0)) * float((dev ** 2).sum()) / (W ** 2) if G > 1 else np.nan
    se = np.sqrt(var) if np.isfinite(var) else np.nan
    t = float(m / se) if (np.isfinite(se) and se > 0) else None

    if np.var(wts) > 0:
        slope = float(np.polyfit(wts, e, 1)[0])
    else:
        slope = None
    slope_ok = (slope is not None) and (slope > 0)

    if t is not None and m > 0 and t >= 2:
        if slope_ok:
            status = "confirmed"
            decided = "The forecast-weighted mean excess return is > 0 with t >= 2 and the slope is > 0."
        else:
            status = "inconclusive"
            decided = "The main measure confirms (> 0, t >= 2) but the slope is <= 0, which the plan calls inconclusive."
    elif t is not None and m < 0 and t <= -2:
        status = "rejected"
        decided = "The forecast-weighted mean excess return is < 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t of the forecast-weighted mean excess return is between -2 and 2 (or undefined)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": "forecast-weighted mean 14-bar excess return",
                         "value": m,
                         "statistic": {"name": "t of the weighted mean, same-date cells summed",
                                       "value": t},
                         "threshold": threshold},
        "supporting_check": {"name": "OLS slope of excess return on forecast", "value": slope,
                             "passed": bool(slope_ok)},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
