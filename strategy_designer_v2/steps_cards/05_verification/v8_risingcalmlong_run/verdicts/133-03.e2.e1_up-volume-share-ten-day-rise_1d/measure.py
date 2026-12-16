import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    RAW = "debug_info.components.up_vol_share.last_history_value"

    def _raw_from_prices(df):
        # UpDayVolumeShareComponent, period 10, centred: share of last 10 bars' volume on up closes, minus 0.5
        c = df["close"].astype(float)
        v = df["volume"].astype(float)
        up = (c.diff() > 0).astype(float)
        upv = (v * up).rolling(H, min_periods=H).sum()
        totv = v.rolling(H, min_periods=H).sum()
        share = upv / totv.replace(0, np.nan)
        return share - 0.5

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            raw = raw.fillna(_raw_from_prices(df))
            active = f.notna() & (f != 0)
            n_active += int(active.sum())
            # situation: more than half of the last 10 days' volume on up days; expected side: long
            agree = active & (raw > 0) & (f > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "slope of excess 10-bar forward return on forecast, in-regime 10-bar grid"
    threshold = "confirm: slope > 0 with t >= 2 and check passes; reject: slope < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars where more than half "
                           "of the last 10 days' volume traded on up days (or there are no active bars)."),
            "reading": "none",
        }

    # ---------- 2. criterion ----------
    # coin's mean 10-bar return over all windows (non-overlapping grid from each window's first row)
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = df["close"].astype(float).to_numpy()
            for i in range(0, len(c) - H, H):
                if c[i] > 0 and np.isfinite(c[i]) and np.isfinite(c[i + H]):
                    rets.append(c[i + H] / c[i] - 1.0)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).to_numpy()
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy()
            tr = df["regime_trend"].astype(str).str.lower().to_numpy()
            ag = df["regime_agitation"].astype(str).str.lower().to_numpy()
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for i in range(0, len(df), H):
                if i + H >= len(df):
                    continue
                if not (tr[i] == "rising" and ag[i] == "calm"):
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0 and np.isfinite(f[i])):
                    continue
                if not np.isfinite(coin_mean.get(coin, np.nan)):
                    continue
                ex = c[i + H] / c[i] - 1.0 - coin_mean[coin]
                rows.append((ts.iloc[i].floor("D"), float(f[i]), ex))

    cases = pd.DataFrame(rows, columns=["day", "x", "y"])
    n_cases = int(len(cases))
    n_pos = int((cases["x"] > 0).sum()) if n_cases else 0
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"in-regime grid cases": n_cases,
              "in-regime grid cases with forecast above 0": n_pos,
              "days": n_days}

    reading = ("Grid at positions 0,10,20,... of each window keeping only bars whose regime_trend is rising and "
               "regime_agitation calm with a 10-bar forward return inside the window, the coin's mean 10-bar return "
               "taken on the same grid over all its bars and windows, and the slope's t computed as OLS with a "
               "day-clustered standard error (each day's score contributions summed, G/(G-1) correction).")

    # supporting check
    pos = cases[cases["x"] > 0]["y"] if n_cases else pd.Series(dtype=float)
    sup_val = float(pos.mean()) if len(pos) else None
    sup_pass = bool(sup_val is not None and sup_val > 0)

    # slope and clustered t
    slope = None
    t = None
    if n_cases >= 3 and cases["x"].var() > 0:
        x = cases["x"].to_numpy()
        y = cases["y"].to_numpy()
        xm = x.mean()
        sxx = np.sum((x - xm) ** 2)
        b = np.sum((x - xm) * (y - y.mean())) / sxx
        a = y.mean() - b * xm
        e = y - a - b * x
        sc = pd.Series((x - xm) * e).groupby(cases["day"].to_numpy()).sum().to_numpy()
        G = len(sc)
        if G > 1:
            var = (G / (G - 1)) * np.sum(sc ** 2) / sxx ** 2
            if var > 0:
                t = float(b / np.sqrt(var))
        slope = float(b)

    main = {"name": main_name, "value": slope,
            "statistic": {"name": "slope t (day-clustered)", "value": t} if t is not None else None,
            "threshold": threshold}
    supporting = {"name": "mean excess 10-bar return of grid cases with forecast > 0",
                  "value": sup_val, "passed": sup_pass if sup_val is not None else None}

    if n_cases < 100 or n_pos < 30:
        status = "not observable"
        decided = ("Minimum counts not reached: at least 100 in-regime grid cases with at least 30 at a forecast "
                   "above 0 are needed (have %d and %d)." % (n_cases, n_pos))
    elif slope is None or t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in the forecast or a single day)."
    elif slope > 0 and t >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope is positive with t >= 2 and the supporting check passes."
        else:
            status = "inconclusive"
            decided = "A confirming slope (t >= 2) whose supporting check fails is inconclusive."
    elif slope < 0 and t <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
