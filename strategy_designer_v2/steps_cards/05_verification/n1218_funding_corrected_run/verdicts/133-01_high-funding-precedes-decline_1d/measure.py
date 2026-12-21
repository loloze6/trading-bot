import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.funding_gap.last_history_value"

    # ---------- 1. Situation check ----------
    # The Fidelity line says the situation is funding above its 90-day usual level.
    # The component's raw value is (mean - today), so the situation is raw < 0.
    # The expected side is short.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw < 0) & (fc < 0)
            n_agree += int(agree.sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed_sit = agreement is not None and agreement >= 0.90

    main_name = "OLS slope of excess 5-bar return on forecast, non-overlapping grid"
    thr_text = "day-clustered t >= 2 to confirm (with the check passing); t <= -2 to reject"

    if not passed_sit:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr_text},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are bars where the day's "
                           "funding is above its prior 90-day mean with a short forecast (raw component < 0, forecast < 0)."
                           if n_active > 0 else "No bar has a non-zero forecast, so the situation cannot be matched."),
            "reading": "Active bars with a missing raw component value count as not agreeing.",
        }

    # ---------- 2. Build the grid sample ----------
    rows = []
    for coin, wins in bars.items():
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                coin_rows.append({
                    "coin": coin,
                    "ret": c1 / c0 - 1.0,
                    "fc": fc[i],
                    "day": ts.iloc[i].floor("D"),
                })
        if coin_rows:
            cdf = pd.DataFrame(coin_rows)
            cdf["excess"] = cdf["ret"] - cdf["ret"].mean()  # coin's mean 5-bar return over all its windows
            rows.append(cdf)

    if rows:
        g = pd.concat(rows, ignore_index=True)
        g = g[np.isfinite(g["fc"]) & np.isfinite(g["excess"])]
    else:
        g = pd.DataFrame(columns=["coin", "ret", "fc", "day", "excess"])

    neg = g[g["fc"] < 0]
    n_neg = int(len(neg))
    n_neg_days = int(neg["day"].nunique()) if n_neg else 0

    # ---------- Regression with day-clustered t ----------
    slope, t_cl = None, None
    if len(g) >= 3 and g["fc"].var() > 0:
        x = g["fc"].values.astype(float)
        y = g["excess"].values.astype(float)
        xm = x - x.mean()
        sxx = float(np.sum(xm ** 2))
        b = float(np.sum(xm * (y - y.mean())) / sxx)
        a = y.mean() - b * x.mean()
        e = y - a - b * x
        sc = pd.Series(xm * e).groupby(g["day"].values).sum().values
        G = len(sc)
        if G > 1:
            var_b = (G / (G - 1)) * float(np.sum(sc ** 2)) / sxx ** 2
            if var_b > 0:
                t_cl = float(b / np.sqrt(var_b))
        slope = b

    # ---------- Supporting check ----------
    strong = g[g["fc"] <= -10]
    sup_val = float(strong["excess"].mean()) if len(strong) else None
    sup_pass = bool(sup_val is not None and sup_val < 0)

    counts = {
        "grid bars with a forecast below 0": n_neg,
        "distinct days of those bars": n_neg_days,
        "grid bars": int(len(g)),
        "grid bars with forecast <= -10": int(len(strong)),
        "days (clusters) in the regression": int(g["day"].nunique()) if len(g) else 0,
    }

    reading = ("The regression is OLS with an intercept on all grid bars (positions 0,5,10,... of each window, "
               "needing a close 5 bars later in the same window); the t uses residual-times-centred-forecast sums per UTC day "
               "(cluster-robust, G/(G-1) correction); a supporting check with no bar at or below -10 counts as failed; "
               "the plan's minimums (100 negative-forecast grid bars, 30 days) give 'not observable'.")

    sup = {"name": "mean excess 5-bar return on grid bars with forecast <= -10, below 0",
           "value": sup_val, "passed": sup_pass}
    stat = {"name": "day-clustered t of the slope", "value": t_cl} if t_cl is not None else None
    mm = {"name": main_name, "value": slope, "statistic": stat, "threshold": thr_text}
    sc_out = {"agreement": agreement, "passed": True}

    if n_neg < 100 or n_neg_days < 30:
        status = "not observable"
        decided = (f"Minimum count not reached: {n_neg} grid bars with a forecast below 0 (need 100) "
                   f"on {n_neg_days} distinct days (need 30).")
    elif t_cl is None:
        status = "inconclusive"
        decided = "The slope's day-clustered t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_cl >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's day-clustered t is at least 2 and the mean excess return at forecast <= -10 is below 0."
    elif t_cl <= -2:
        status = "rejected"
        decided = "The slope's day-clustered t is -2 or less: the excess return is higher the higher funding is above usual."
    elif t_cl >= 2:
        status = "inconclusive"
        decided = "The slope's t is at least 2 but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's day-clustered t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": sc_out,
        "main_measure": mm,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
