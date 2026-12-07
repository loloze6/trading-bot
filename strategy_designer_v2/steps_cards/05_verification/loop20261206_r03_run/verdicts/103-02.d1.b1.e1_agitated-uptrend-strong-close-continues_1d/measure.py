import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    RAW = "debug_info.components.scaled_gain.last_history_value"

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            close = pd.to_numeric(d["close"], errors="coerce").values
            ret1 = np.full(len(d), np.nan)
            if len(d) > 1:
                ret1[1:] = close[1:] / close[:-1] - 1.0
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce").values
            else:
                raw = np.full(len(d), np.nan)
            gain = np.where(np.isfinite(raw), raw, ret1)
            situation = np.isfinite(gain) & (gain > 0)
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "slope of 3-day forward return minus coin's normal 3-day drift on forecast, rising agitated grid bars"
    thr = "t >= 2 confirms (with mean excess of forecast>0 grid bars above 0); t <= -2 rejects"
    sup_name = "mean 3-day return minus normal drift on grid bars with forecast > 0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("The forecast is active on bars that are not up days on the long side "
                           "(or is never active): fewer than 90% of active bars are a day's "
                           "close-to-close gain with a positive forecast."),
            "reading": "The situation is a positive raw scaled gain (or, where unrecorded, a positive close-to-close return), expected long; the regime is not part of this check.",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        drift_samples = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            n = len(d)
            idx = np.arange(0, n, H)
            for i in idx:
                if i + H >= n:
                    continue
                r = close[i + H] / close[i] - 1.0
                if not np.isfinite(r):
                    continue
                drift_samples.append(r)
                tr = str(d.at[i, "regime_trend"])
                ag = str(d.at[i, "regime_agitation"])
                if tr == "rising" and ag == "agitated":
                    f = pd.to_numeric(pd.Series([d.at[i, "forecast"]]), errors="coerce").iloc[0]
                    if not np.isfinite(f):
                        continue
                    day = pd.Timestamp(d.at[i, "timestamp"])
                    if day.tzinfo is not None:
                        day = day.tz_convert("UTC").tz_localize(None)
                    coin_rows.append((coin, day.normalize(), float(f), float(r)))
        if len(drift_samples) == 0:
            continue
        drift = float(np.mean(drift_samples))
        for c, day, f, r in coin_rows:
            rows.append((c, day, f, r - drift))

    tab = pd.DataFrame(rows, columns=["coin", "day", "forecast", "excess"])
    pos = tab[tab["forecast"] > 0] if len(tab) else tab
    n_pos = int(len(pos))
    n_pos_days = int(pos["day"].nunique()) if n_pos else 0
    counts = {
        "grid bars with forecast above 0": n_pos,
        "distinct days": n_pos_days,
        "regime grid bars": int(len(tab)),
    }

    mean_exc = float(pos["excess"].mean()) if n_pos else None
    sup_pass = bool(mean_exc is not None and mean_exc > 0)

    slope = None
    t = None
    if len(tab) >= 3:
        x = tab["forecast"].values
        y = tab["excess"].values
        xm = x.mean()
        dx = x - xm
        sxx = float(np.sum(dx ** 2))
        if sxx > 0:
            slope = float(np.sum(dx * (y - y.mean())) / sxx)
            a = y.mean() - slope * xm
            e = y - a - slope * x
            sc = pd.Series(dx * e).groupby(tab["day"].values).sum().values
            G = len(sc)
            if G > 1:
                var = (G / (G - 1)) * float(np.sum(sc ** 2)) / sxx ** 2
                if var > 0:
                    t = float(slope / np.sqrt(var))

    reading = ("Grid is positions 0,3,6,... of each window kept when regime_trend is rising and regime_agitation "
               "is agitated, all such bars (forecast 0 included) enter the OLS slope, the normal drift is the coin's "
               "mean non-overlapping 3-bar return over all its windows, and the t uses day-clustered standard errors "
               "(residual-weighted deviations summed per UTC day, G/(G-1) correction).")

    if n_pos < 100 or n_pos_days < 60:
        status = "not observable"
        decided = (f"Minimum count not reached: {n_pos} grid bars with forecast above 0 (need 100) "
                   f"on {n_pos_days} distinct days (need 60).")
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in the forecast or too few days)."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the mean excess return of forecast>0 grid bars is above 0."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the mean excess return of forecast>0 grid bars is 0 or below."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "day-clustered OLS slope t", "value": t} if t is not None else None),
            "threshold": thr,
        },
        "supporting_check": {"name": sup_name, "value": mean_exc,
                             "passed": (sup_pass if mean_exc is not None else None)},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
