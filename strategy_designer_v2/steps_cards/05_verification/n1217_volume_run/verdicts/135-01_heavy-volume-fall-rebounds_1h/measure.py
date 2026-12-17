import numpy as np
import pandas as pd


def measure(bars):
    H = 48
    RAW = "debug_info.components.fall_volume.last_history_value"

    # ---------------- 1. Situation check ----------------
    # Fidelity: the situation is a fall (24-bar return < 0), and the side is long.
    # A bar is a fall when the component's raw value is negative. That raw value is the
    # 24-bar return in usual moves times a positive volume ratio. Where the raw value is
    # missing, the fall is read from the window's own closes over 24 rows.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce").to_numpy(dtype=float)
            else:
                raw = np.full(len(df), np.nan)
            ret24 = np.full(len(df), np.nan)
            if len(df) > 24:
                ret24[24:] = close[24:] / close[:-24] - 1.0
            fall = np.where(~np.isnan(raw), raw < 0,
                            np.where(~np.isnan(ret24), ret24 < 0, False))
            active = (~np.isnan(fc)) & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & fall & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "slope of drift-adjusted 48-bar forward return on forecast (forecast > 0 cases)"
    thr = ("confirm: slope t >= 2 and top-third mean > 0; reject: slope t <= -2; "
           "both need at least 200 cases on at least 100 days")
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement),
                                "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"cases": None, "days": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars after "
                           "a 24-bar fall, which the Fidelity's situation and long side require."
                           if n_active > 0 else
                           "The record has no bars with a non-zero forecast, so no bar shows the "
                           "Fidelity's situation on its long side."),
            "reading": "A fall is a negative raw component value, or a negative 24-row return from closes where the raw value is missing.",
        }

    # ---------------- 2. Criterion ----------------
    xs, ys_raw, coins_l, days = [], [], [], []
    for coin, wins in bars.items():
        drift_rets = []
        c_x, c_r, c_d = [], [], []
        for w, df in wins.items():
            if df is None or len(df) <= H:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            dstr = ts.dt.strftime("%Y-%m-%d").to_numpy()
            for i in range(0, len(df) - H, H):
                r = close[i + H] / close[i] - 1.0
                if not np.isfinite(r):
                    continue
                drift_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] > 0:
                    c_x.append(fc[i])
                    c_r.append(r)
                    c_d.append(dstr[i])
        if len(drift_rets) == 0:
            continue
        drift = float(np.mean(drift_rets))
        for x, r, d in zip(c_x, c_r, c_d):
            xs.append(x)
            ys_raw.append(r - drift)
            coins_l.append(coin)
            days.append(d)

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys_raw, dtype=float)
    n = int(len(x))
    n_days = int(len(set(days)))

    slope = None
    t = None
    if n >= 3 and np.var(x) > 0:
        xm = x.mean()
        dx = x - xm
        sxx = float(np.sum(dx * dx))
        slope = float(np.sum(dx * (y - y.mean())) / sxx)
        a = y.mean() - slope * xm
        e = y - a - slope * x
        score = pd.Series(dx * e).groupby(np.asarray(days)).sum().to_numpy()
        G = len(score)
        if G > 1:
            var_b = (G / (G - 1.0)) * float(np.sum(score ** 2)) / (sxx ** 2)
            if var_b > 0:
                t = float(slope / np.sqrt(var_b))

    top_mean = None
    if n >= 3:
        order = np.lexsort((np.arange(n), -x))  # forecast descending, ties by order
        k = n // 3
        if k > 0:
            top_mean = float(np.mean(y[order[:k]]))
    sup_pass = None if top_mean is None else bool(top_mean > 0)

    if n < 200 or n_days < 100:
        status = "not observable"
        decided = (f"The plan's minimum of 200 cases on 100 days is not reached "
                   f"({n} cases on {n_days} days).")
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the top-third mean is above 0, with at least 200 cases on at least 100 days."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less, with at least 200 cases on at least 100 days."
    elif t >= 2:
        status = "inconclusive"
        decided = "The t is 2 or more but the top-third mean is at or below 0."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if t is None else {"name": "slope t, day-clustered", "value": t},
            "threshold": thr,
        },
        "supporting_check": {
            "name": "mean drift-adjusted 48-bar return of top third by forecast",
            "value": top_mean,
            "passed": sup_pass,
        },
        "counts": {"cases": n, "days": n_days},
        "decided_by": decided,
        "reading": ("Several readings were taken literally: the regression pools all coins' cases on the grid of rows 0, 48, 96 ... of each window; each coin's drift is the mean 48-bar return over its whole grid in all windows; the slope's standard error is clustered by UTC day, with the G/(G-1) factor; the top third is the n//3 cases with the highest forecast."),
    }
