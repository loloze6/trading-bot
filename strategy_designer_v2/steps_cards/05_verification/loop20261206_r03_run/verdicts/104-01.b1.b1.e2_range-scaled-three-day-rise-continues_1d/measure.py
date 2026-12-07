import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    RAW = "debug_info.components.rise_in_ranges.last_history_value"

    # ---------- 1. Situation check: a 3-day rise, long side ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            close = pd.to_numeric(d["close"], errors="coerce")
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)
            # 3-day return from prices, within the window only (fallback when raw is missing)
            ret3 = close / close.shift(H) - 1.0
            rise = np.where(raw.notna(), raw > 0, ret3 > 0)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & pd.Series(rise, index=d.index) & (fc > 0)).sum())
    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)

    main_name = ("OLS slope of 3-day forward return minus holding on the forecast, "
                 "non-overlapping 3-bar grid, rising agitated bars")
    threshold = "confirm: t >= 2 with supporting check passed; reject: t <= -2"
    reading = ("Holding is each coin's mean 3-day return over the non-overlapping grid of all its windows "
               "(all regimes); 'cases on the same day summed into one' is read as a day-clustered "
               "(sandwich) standard error of the slope with each day's score contributions summed; "
               "grid cases need a forecast and a forward return inside the window; the supporting check "
               "and all counts use in-regime grid cases; windows are counted by distinct window label.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of active bars are bars with a 3-day rise and a positive (long) forecast, "
                           "so the config does not do what the plan's situation and side say."),
            "reading": reading,
        }

    # ---------- 2. Grid cases ----------
    rows = []
    for coin, wins in bars.items():
        coin_all = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            trend = d["regime_trend"].astype(str).values
            agit = d["regime_agitation"].astype(str).values
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                coin_all.append(r)
                if trend[i] == "rising" and agit[i] == "agitated" and np.isfinite(fc[i]):
                    coin_rows.append({"coin": coin, "window": str(w),
                                      "day": ts.iloc[i].floor("D"), "fc": float(fc[i]), "r": r})
        if coin_all:
            hold = float(np.mean(coin_all))
            for cr in coin_rows:
                cr["x"] = cr["r"] - hold
                rows.append(cr)

    g = pd.DataFrame(rows, columns=["coin", "window", "day", "fc", "r", "x"])
    n_total = int(len(g))
    n_pos = int((g["fc"] > 0).sum()) if n_total else 0
    n_windows = int(g["window"].nunique()) if n_total else 0
    n_days = int(g["day"].nunique()) if n_total else 0
    counts = {
        "grid cases with forecast > 0": n_pos,
        "grid cases in the regime": n_total,
        "windows with grid cases in the regime": n_windows,
        "days with grid cases in the regime": n_days,
    }

    # ---------- Main measure ----------
    slope = None
    t = None
    if n_total >= 3 and g["fc"].nunique() > 1:
        x = g["fc"].values
        y = g["x"].values
        xm = x.mean()
        xc = x - xm
        sxx = float(np.sum(xc ** 2))
        b = float(np.sum(xc * (y - y.mean())) / sxx)
        a = float(y.mean() - b * xm)
        resid = y - a - b * x
        score = pd.Series(xc * resid).groupby(g["day"].values).sum().values
        var_b = float(np.sum(score ** 2)) / sxx ** 2
        slope = b
        if var_b > 0:
            t = float(b / np.sqrt(var_b))

    # ---------- Supporting check ----------
    sup_val = None
    sup_pass = None
    if n_pos > 0:
        sup_val = float(g.loc[g["fc"] > 0, "x"].mean())
        sup_pass = bool(sup_val > 0)

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "slope t, day-clustered", "value": t} if t is not None else None),
            "threshold": threshold}
    sup = {"name": "mean 3-day excess return over holding on grid cases with forecast > 0",
           "value": sup_val, "passed": sup_pass}

    # ---------- Decision ----------
    if n_pos < 100 or n_total < 300 or n_windows < 5:
        missing = []
        if n_pos < 100:
            missing.append(f"{n_pos} grid cases with forecast > 0 (< 100)")
        if n_total < 300:
            missing.append(f"{n_total} grid cases in the regime (< 300)")
        if n_windows < 5:
            missing.append(f"{n_windows} windows (< 5)")
        status = "not observable"
        decided = "Minimum count not reached: " + "; ".join(missing) + "."
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, which meets neither the confirm nor the reject rule."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the supporting check passes."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif t >= 2:
        status = "inconclusive"
        decided = "A confirming t with a failed supporting check is inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
