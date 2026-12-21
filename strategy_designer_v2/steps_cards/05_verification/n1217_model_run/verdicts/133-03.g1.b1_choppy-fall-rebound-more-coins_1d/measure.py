import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    RAW = "debug_info.components.scaled_fall.last_history_value"
    T_CONFIRM = 2.0
    T_REJECT = -2.0
    MIN_CASES = 300
    MIN_DAYS = 150

    # ---------- 1. situation check: a down day, long side ----------
    n_active = 0
    n_agree = 0
    frames = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.sort_values("timestamp").reset_index(drop=True).copy()
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            raw = pd.to_numeric(d[RAW], errors="coerce") if RAW in d.columns else pd.Series(np.nan, index=d.index)
            prev_ret = close / close.shift(1) - 1.0          # inside this window only
            next_ret = close.shift(-1) / close - 1.0         # inside this window only

            raw_ok = raw.isna() | (raw > 0)
            price_ok = prev_ret.isna() | (prev_ret < 0)
            has_info = raw.notna() | prev_ret.notna()
            situation = raw_ok & price_ok & has_info

            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

            d["_fc"] = fc
            d["_next_ret"] = next_ret
            frames.setdefault(coin, []).append(d)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.90)

    main_name = "slope of next-day excess return on forecast (choppy, forecast > 0)"
    threshold = "confirm: t >= 2 with mean excess return > 0; reject: t <= -2; otherwise inconclusive"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"down-day bars in the choppy regime": None, "distinct days": None},
            "decided_by": "Fewer than 90 % of the bars with a non-zero forecast are long bars on a down day "
                          "(raw scaled fall above 0 and close below the previous close), as the Fidelity's situation requires.",
            "reading": "The situation is a bar that closed down (raw component above 0 and, where a previous close in the window exists, a lower close), on the long side; the regime is left out of this check.",
        }

    # ---------- 2. the criterion ----------
    xs, ys, days = [], [], []
    for coin, dlist in frames.items():
        all_next = pd.concat([d["_next_ret"] for d in dlist]).dropna()
        coin_mean = float(all_next.mean()) if len(all_next) else np.nan
        for d in dlist:
            sel = (d["regime_trend"].astype(str) == "choppy") & (d["_fc"] > 0) & d["_next_ret"].notna()
            if not sel.any() or not np.isfinite(coin_mean):
                continue
            sub = d.loc[sel]
            xs.append(sub["_fc"].to_numpy(dtype=float))
            ys.append(sub["_next_ret"].to_numpy(dtype=float) - coin_mean)
            days.append(pd.to_datetime(sub["timestamp"], utc=True).dt.floor("D").astype(str).to_numpy())

    if xs:
        x = np.concatenate(xs); y = np.concatenate(ys); day = np.concatenate(days)
    else:
        x = np.array([]); y = np.array([]); day = np.array([], dtype=str)

    n_cases = int(len(x))
    n_days = int(len(np.unique(day))) if n_cases else 0
    counts = {"down-day bars in the choppy regime": n_cases, "distinct days": n_days}

    mean_excess = float(np.mean(y)) if n_cases else None
    slope = None
    t_slope = None
    if n_cases >= 3:
        xm = x.mean(); ym = y.mean()
        xd = x - xm
        sxx = float(np.sum(xd ** 2))
        if sxx > 0:
            slope = float(np.sum(xd * (y - ym)) / sxx)
            resid = (y - ym) - slope * xd
            sc = pd.Series(xd * resid).groupby(day).sum().to_numpy()
            G = len(sc)
            if G > 1:
                var = (G / (G - 1)) * float(np.sum(sc ** 2)) / sxx ** 2
                if var > 0:
                    t_slope = float(slope / np.sqrt(var))

    sup_passed = None if mean_excess is None else bool(mean_excess > 0)
    supporting = {"name": "mean next-day excess return on choppy bars with forecast > 0",
                  "value": mean_excess, "passed": sup_passed}
    statistic = {"name": "slope t, day-clustered (each day's cases summed into one)",
                 "value": t_slope} if t_slope is not None else None

    reading = ("Horizon 1 bar so every bar is its own case; the down-day bars in the choppy regime are the bars with "
               "regime_trend 'choppy', forecast above 0 and a next close in the same window (the fitted sample); the excess "
               "return removes the coin's mean 1-day return over all its windows; the slope's t uses a day-clustered sandwich "
               "error (sums of x-deviation times residual per UTC day, with a G/(G-1) correction); the plan's minimum counts, "
               "listed under inconclusive, are applied as 'not observable' per the workflow.")

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided_by = (f"Minimum counts not reached: {n_cases} down-day bars in the choppy regime (need 300) "
                      f"and {n_days} distinct days (need 150).")
    elif t_slope is None:
        status = "inconclusive"
        decided_by = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_slope >= T_CONFIRM and sup_passed:
        status = "confirmed"
        decided_by = "The slope's t is 2 or more and the mean excess return on down-day bars is above 0."
    elif t_slope <= T_REJECT:
        status = "rejected"
        decided_by = "The slope's t is -2 or less."
    elif t_slope >= T_CONFIRM:
        status = "inconclusive"
        decided_by = "The slope's t is 2 or more but the mean excess return is 0 or below."
    else:
        status = "inconclusive"
        decided_by = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": {"name": main_name, "value": slope, "statistic": statistic, "threshold": threshold},
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
