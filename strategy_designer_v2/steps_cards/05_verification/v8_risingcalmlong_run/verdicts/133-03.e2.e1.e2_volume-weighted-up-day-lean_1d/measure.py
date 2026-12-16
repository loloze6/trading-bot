import numpy as np
import pandas as pd

RAW_COL = "debug_info.components.vw_lean.last_history_value"
H = 10
PERIOD = 10


def _recompute_lean(df):
    """10-bar volume-weighted mean daily return minus plain mean daily return, inside one window."""
    close = df["close"].astype(float).values
    vol = df["volume"].astype(float).values
    n = len(df)
    out = np.full(n, np.nan)
    r = np.full(n, np.nan)
    if n > 1:
        r[1:] = close[1:] / close[:-1] - 1.0
    for i in range(PERIOD, n):
        rr = r[i - PERIOD + 1:i + 1]
        vv = vol[i - PERIOD + 1:i + 1]
        if np.any(~np.isfinite(rr)) or np.any(~np.isfinite(vv)):
            continue
        sv = vv.sum()
        if sv <= 0:
            continue
        out[i] = (rr * vv).sum() / sv - rr.mean()
    return out


def measure(bars):
    # ---------------- 1. situation check ----------------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            if RAW_COL in df.columns:
                raw = pd.to_numeric(df[RAW_COL], errors="coerce").values.astype(float)
            else:
                raw = np.full(len(df), np.nan)
            if np.any(~np.isfinite(raw)):
                rec = _recompute_lean(df)
                raw = np.where(np.isfinite(raw), raw, rec)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            agree = active & np.isfinite(raw) & (raw > 0) & (fc > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = ("OLS slope of next-10-bar return minus the coin's mean 10-bar return, "
                 "on the forecast, rising-calm grid bars")
    threshold = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive"
    reading = ("Situation = raw lean > 0 with a positive forecast (recomputed from prices where the raw value "
               "is missing); the coin's mean 10-bar return is taken on every window's non-overlapping 10-bar grid "
               "(all bars, any regime); the day-clustered t sums the cases' score terms by UTC date with a "
               "G/(G-1) correction; a grid case needs a forward close in the same window and a finite forecast.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars where the "
                           "volume-weighted mean daily return exceeds the plain mean (raw lean > 0)"
                           if n_active > 0 else "No bar has a non-zero forecast."),
            "reading": reading,
        }

    # ---------------- 2. criterion ----------------
    # coin holding mean 10-bar return on the grid over all windows
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = df["close"].astype(float).values
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    rets.append(c[i + H] / c[i] - 1.0)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    xs, ys, days = [], [], []
    for coin, wins in bars.items():
        if not np.isfinite(coin_mean.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            tr = df["regime_trend"].astype(str).values
            ag = df["regime_agitation"].astype(str).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for i in range(0, len(df), H):
                if tr[i] != "rising" or ag[i] != "calm":
                    continue
                if i + H >= len(df):
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0 and np.isfinite(fc[i])):
                    continue
                xs.append(float(fc[i]))
                ys.append(c[i + H] / c[i] - 1.0 - coin_mean[coin])
                days.append(ts.iloc[i].strftime("%Y-%m-%d"))

    x = np.array(xs, dtype=float)
    y = np.array(ys, dtype=float)
    n_cases = int(len(x))
    n_pos = int((x > 0).sum())
    n_days = int(len(set(days)))
    counts = {"grid cases in the regime": n_cases,
              "grid cases with forecast above 0": n_pos,
              "days": n_days}

    if n_cases < 100 or n_pos < 30:
        which = ("fewer than 100 grid cases in the regime" if n_cases < 100
                 else "fewer than 30 grid cases with a forecast above 0")
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": f"The plan's minimum count is not reached: {which}.",
            "reading": reading,
        }

    xm = x.mean()
    xc = x - xm
    sxx = float((xc ** 2).sum())
    slope = None
    t = None
    if sxx > 0:
        slope = float((xc * (y - y.mean())).sum() / sxx)
        intercept = y.mean() - slope * xm
        e = y - intercept - slope * x
        sc = pd.Series(xc * e).groupby(np.array(days)).sum().values
        G = len(sc)
        if G > 1:
            var = (G / (G - 1.0)) * float((sc ** 2).sum()) / (sxx ** 2)
            if var > 0:
                t = float(slope / np.sqrt(var))

    if slope is not None and t is not None and slope > 0 and t >= 2:
        status = "confirmed"
        decided = "Confirm rule met: the slope is positive with t >= 2."
    elif slope is not None and t is not None and slope < 0 and t <= -2:
        status = "rejected"
        decided = "Reject rule met: the slope is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: -2 < t < 2 (neither confirm nor reject is met)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name,
                         "value": slope,
                         "statistic": ({"name": "OLS slope t, cases on the same day summed", "value": t}
                                       if t is not None else None),
                         "threshold": threshold},
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
