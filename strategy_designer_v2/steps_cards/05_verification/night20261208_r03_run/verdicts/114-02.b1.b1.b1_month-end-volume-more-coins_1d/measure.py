import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 4
    T_CONF = 2.0
    T_REJ = -2.0
    MIN_CASES = 200
    MIN_DATES = 40

    reading = ("A case is every month-end bar (the bar's UTC date is the last day of its calendar month) "
               "with forecast > 0 and a close 4 rows later in the same window; the drift is the coin's mean "
               "4-bar return on the non-overlapping grid (rows 0,4,8,...) of all its windows pooled; the slope "
               "is OLS of excess return on forecast with a cluster-robust standard error that sums the cases' "
               "score terms per month-end date (G/(G-1) correction); the plan's 'at least 200 cases on 40 dates' "
               "minimum is reported as 'not observable'.")

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    frames = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy()
            ts = pd.to_datetime(d["timestamp"], utc=True)
            d["_ts"] = ts
            d["_date"] = ts.dt.tz_convert("UTC").dt.normalize().dt.tz_localize(None)
            d["_month_end"] = (ts.dt.day == ts.dt.days_in_month).values
            f = pd.to_numeric(d["forecast"], errors="coerce")
            d["_f"] = f
            d["_close"] = pd.to_numeric(d["close"], errors="coerce")
            d = d.reset_index(drop=True)
            frames.setdefault(coin, {})[w] = d
            active = f.notna() & (f != 0)
            n_active += int(active.sum())
            n_agree += int((active & d["_month_end"] & (f > 0)).sum())

    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)

    main_name = "slope of 4-bar excess return on forecast, month-end cases"
    threshold = "confirm: t >= 2 with forecast-weighted mean excess > 0; reject: t <= -2"

    if not passed:
        msg = ("No bar has a non-zero forecast, so the long month-end book the Fidelity describes is absent."
               if n_active == 0 else
               f"Only {agreement:.1%} of the bars with a non-zero forecast are long month-end bars, "
               "whereas the Fidelity says the book is long only on the calendar month's last daily bar.")
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation": n_agree},
            "decided_by": msg,
            "reading": reading,
        }

    # ---------- drift per coin ----------
    drift = {}
    for coin, wins in frames.items():
        rets = []
        for w, d in wins.items():
            c = d["_close"].values
            for i in range(0, len(c) - H, H):
                a, b = c[i], c[i + H]
                if np.isfinite(a) and np.isfinite(b) and a != 0:
                    rets.append(b / a - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------- cases ----------
    xs, ys, dates = [], [], []
    for coin, wins in frames.items():
        if not np.isfinite(drift.get(coin, np.nan)):
            continue
        for w, d in wins.items():
            c = d["_close"].values
            f = d["_f"].values
            me = d["_month_end"].values
            n = len(d)
            for i in range(n):
                if not me[i] or not np.isfinite(f[i]) or f[i] <= 0:
                    continue
                if i + H >= n:
                    continue
                a, b = c[i], c[i + H]
                if not (np.isfinite(a) and np.isfinite(b)) or a == 0:
                    continue
                xs.append(float(f[i]))
                ys.append(b / a - 1.0 - drift[coin])
                dates.append(d["_date"].iloc[i])

    x = np.array(xs, dtype=float)
    y = np.array(ys, dtype=float)
    n_cases = int(len(x))
    n_dates = int(len(set(dates)))
    counts = {"cases": n_cases, "distinct month-end dates": n_dates}

    slope = None
    t = None
    wmean = None
    if n_cases >= 2 and np.var(x) > 0:
        xm = x.mean()
        sxx = float(np.sum((x - xm) ** 2))
        slope = float(np.sum((x - xm) * (y - y.mean())) / sxx)
        intercept = y.mean() - slope * xm
        e = y - intercept - slope * x
        score = (x - xm) * e
        g = pd.Series(score).groupby(pd.Series(dates).values).sum().values
        G = len(g)
        if G > 1:
            var = (G / (G - 1)) * float(np.sum(g ** 2)) / sxx ** 2
            if var > 0:
                t = float(slope / np.sqrt(var))
    if n_cases > 0 and np.sum(x) > 0:
        wmean = float(np.sum(x * y) / np.sum(x))

    sup_pass = None if wmean is None else bool(wmean > 0)
    main = {"name": main_name, "value": slope,
            "statistic": None if t is None else {"name": "slope t, cases summed by date (cluster-robust)", "value": t},
            "threshold": threshold}
    sup = {"name": "forecast-weighted mean excess 4-bar return", "value": wmean, "passed": sup_pass}
    sc = {"agreement": agreement, "passed": True}

    if n_cases < MIN_CASES or n_dates < MIN_DATES:
        return {"status": "not observable", "situation_check": sc, "main_measure": main,
                "supporting_check": sup, "counts": counts,
                "decided_by": f"The plan needs at least {MIN_CASES} cases on at least {MIN_DATES} distinct "
                              f"month-end dates; the record has {n_cases} cases on {n_dates} dates.",
                "reading": reading}

    if t is None:
        status = "inconclusive"
        dec = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t >= T_CONF and wmean is not None and wmean > 0:
        status = "confirmed"
        dec = "Confirm: the slope's t is at least 2 and the forecast-weighted mean excess return is above 0."
    elif t <= T_REJ:
        status = "rejected"
        dec = "Reject: the slope's t is -2 or less."
    elif t >= T_CONF:
        status = "inconclusive"
        dec = "Inconclusive: the slope's t is 2 or more but the weighted mean excess return is at or below 0."
    else:
        status = "inconclusive"
        dec = "Inconclusive: the slope's t is between -2 and 2."

    return {"status": status, "situation_check": sc, "main_measure": main,
            "supporting_check": sup, "counts": counts, "decided_by": dec, "reading": reading}
