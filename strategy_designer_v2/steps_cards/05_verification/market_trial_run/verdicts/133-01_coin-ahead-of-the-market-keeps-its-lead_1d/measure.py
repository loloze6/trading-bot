import numpy as np
import pandas as pd


def measure(bars):
    LEAD = "debug_info.components.lead20.last_history_value"
    REL = "debug_info.components.rel5.last_history_value"
    H = 5

    # ---------- 1. Situation check: forecast sign must follow the coin's 20-day lead over the market ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            f = pd.to_numeric(df["forecast"], errors="coerce")
            lead = pd.to_numeric(df[LEAD], errors="coerce") if LEAD in df.columns else pd.Series(np.nan, index=df.index)
            active = f.notna() & (f != 0)
            n_active += int(active.sum())
            agree = active & lead.notna() & (np.sign(lead) == np.sign(f)) & (lead != 0)
            n_agree += int(agree.sum())
    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.90)

    main_name = "slope of the next demeaned 5-day relative move on the forecast (5-bar grid, pooled)"
    thr_words = "confirm if slope t >= 2 and supporting mean > 0; reject if slope t <= -2; else inconclusive; at least 300 distinct days with cases"
    reading = ("Cases are grid bars (positions 0,5,10,... of each window) with a forecast and a recorded rel5 value 5 bars later "
               "in the same window; the next relative move is rel5's last_history_value at t+5 minus that coin's mean of these "
               "grid outcomes over all its windows; the slope is of that move on the forecast (the predictive direction), its t "
               "uses standard errors clustered by UTC day; the supporting mean is over all the same cases; the plan's 300-day "
               "minimum, if unmet, gives 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr_words},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": (f"Only {agreement:.1%} of the active bars have a forecast whose sign matches the sign of the coin's "
                           f"20-day lead over the market (lead20 raw value), below the 90% required."),
            "reading": reading,
        }

    # ---------- 2. Build cases on the non-overlapping 5-bar grid ----------
    rows = []
    for coin, wins in bars.items():
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0 or REL not in df.columns:
                continue
            d = df.reset_index(drop=True)
            f = pd.to_numeric(d["forecast"], errors="coerce").values
            rel = pd.to_numeric(d[REL], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for t in range(0, n, H):
                if t + H >= n:
                    break
                x = f[t]
                y = rel[t + H]
                if np.isnan(x) or np.isnan(y):
                    continue
                coin_rows.append((coin, ts.iloc[t].floor("D"), float(x), float(y)))
        if coin_rows:
            ys = np.array([r[3] for r in coin_rows])
            mu = float(ys.mean())
            for r in coin_rows:
                rows.append((r[0], r[1], r[2], r[3] - mu))

    n_cases = len(rows)
    days = [r[1] for r in rows]
    n_days = int(len(set(days)))
    counts = {"distinct days with cases": n_days, "cases": int(n_cases)}

    if n_cases < 3:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr_words},
            "supporting_check": {"name": "mean of sign(forecast) x next demeaned relative move", "value": None, "passed": None},
            "counts": counts,
            "decided_by": f"Only {n_days} distinct days with cases, fewer than the 300 the plan requires.",
            "reading": reading,
        }

    x = np.array([r[2] for r in rows])
    y = np.array([r[3] for r in rows])
    day_codes = pd.factorize(pd.Series(days))[0]

    # supporting check
    sup = float(np.mean(np.sign(x) * y))
    sup_pass = bool(sup > 0)

    # OLS slope with day-clustered SE
    xc = x - x.mean()
    sxx = float(np.sum(xc ** 2))
    slope = None
    tstat = None
    if sxx > 0:
        slope = float(np.sum(xc * (y - y.mean())) / sxx)
        a = y.mean() - slope * x.mean()
        e = y - a - slope * x
        score = pd.Series(xc * e).groupby(day_codes).sum().values
        G = len(score)
        meat = float(np.sum(score ** 2))
        k = 2
        N = len(y)
        corr = (G / (G - 1.0)) * ((N - 1.0) / (N - k)) if G > 1 and N > k else 1.0
        var = corr * meat / sxx ** 2
        tstat = float(slope / np.sqrt(var)) if var > 0 else None

    main = {
        "name": main_name,
        "value": slope,
        "statistic": {"name": "slope t, standard errors clustered by day", "value": tstat} if tstat is not None else None,
        "threshold": thr_words,
    }
    supporting = {"name": "mean of sign(forecast) x next demeaned relative move", "value": sup, "passed": sup_pass}

    if n_days < 300:
        status = "not observable"
        decided = f"Only {n_days} distinct days with cases, fewer than the 300 the plan requires."
    elif tstat is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in the forecast or residuals), so neither rule is met."
    elif tstat >= 2 and sup_pass:
        status = "confirmed"
        decided = f"The slope's t is {tstat:.2f} (2 or more) and the supporting mean is above 0 ({sup:.4g})."
    elif tstat <= -2:
        status = "rejected"
        decided = f"The slope's t is {tstat:.2f}, -2 or less."
    elif tstat >= 2:
        status = "inconclusive"
        decided = f"The slope's t is {tstat:.2f} (2 or more) but the supporting mean is at or below 0 ({sup:.4g})."
    else:
        status = "inconclusive"
        decided = f"The slope's t is {tstat:.2f}, between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
