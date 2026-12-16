import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.rise20_vs_year.last_history_value"

    # ---------- 1. Situation check ----------
    # Fidelity: the situation is a 20-day rise (raw 20-day return > 0), graded; side long.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            recomputed = close / close.shift(20) - 1.0
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
                raw = raw.where(raw.notna(), recomputed)
            else:
                raw = recomputed
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            ok = active & (fc > 0) & (raw > 0)
            n_agree += int(ok.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = ("Regression slope of 5-bar forward return minus coin's normal drift on the forecast, "
                 "rising-calm bars, non-overlapping 5-bar grid, coins pooled, t clustered by day")
    threshold = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; otherwise inconclusive"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in the situation on the long side": int(n_agree)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are bars with a positive 20-day "
                           "return and a positive (long) forecast, as the plan's situation requires."),
            "reading": "The situation is read as a positive raw 20-day return (recorded value, else recomputed from closes) with a long forecast.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_all_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            n = len(d)
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            rt = d["regime_trend"].astype(str).values
            ra = d["regime_agitation"].astype(str).values
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                coin_all_rets.append(r)
                if rt[i] == "rising" and ra[i] == "calm" and np.isfinite(fc[i]) and not pd.isna(ts.iloc[i]):
                    coin_rows.append((r, float(fc[i]), ts.iloc[i].normalize()))
        if coin_all_rets and coin_rows:
            drift = float(np.mean(coin_all_rets))
            for r, f, day in coin_rows:
                rows.append({"y": r - drift, "x": f, "day": day})

    data = pd.DataFrame(rows, columns=["y", "x", "day"])
    pos = data[data["x"] > 0] if len(data) else data
    n_pos = int(len(pos))
    n_days = int(pos["day"].nunique()) if n_pos else 0
    counts = {
        "grid cases with a forecast above 0 in the regime": n_pos,
        "distinct days": n_days,
        "rising-calm grid cases in the regression": int(len(data)),
    }

    reading = ("The regression uses every rising-calm grid bar (forecast 0 included) with the drift as each coin's "
               "mean 5-bar grid return over all its windows, the distinct days are counted on the cases with a "
               "forecast above 0, the plan's minimum counts are applied as 'not observable', and the day-clustered "
               "t uses the CR1 small-sample correction.")

    slope = None
    tval = None
    if len(data) >= 3 and data["x"].nunique() > 1:
        x = data["x"].values.astype(float)
        y = data["y"].values.astype(float)
        xm, ym = x.mean(), y.mean()
        xc = x - xm
        sxx = float(np.sum(xc ** 2))
        b = float(np.sum(xc * (y - ym)) / sxx)
        a = ym - b * xm
        e = y - a - b * x
        score = pd.Series(xc * e).groupby(data["day"].values).sum()
        G = len(score)
        N = len(x)
        if G > 1 and N > 2:
            corr = (G / (G - 1.0)) * ((N - 1.0) / (N - 2.0))
            var = corr * float(np.sum(score.values ** 2)) / (sxx ** 2)
            se = np.sqrt(var) if var > 0 else np.nan
            slope = b
            tval = float(b / se) if np.isfinite(se) and se > 0 else None
        else:
            slope = b

    main = {
        "name": main_name,
        "value": None if slope is None else float(slope),
        "statistic": None if tval is None else {"name": "slope t, deviations summed per day", "value": float(tval)},
        "threshold": threshold,
    }
    sc = {"agreement": None if agreement is None else float(agreement), "passed": True}

    if n_pos < 100 or n_days < 60:
        miss = []
        if n_pos < 100:
            miss.append(f"{n_pos} grid cases with a forecast above 0 in the regime (minimum 100)")
        if n_days < 60:
            miss.append(f"{n_days} distinct days (minimum 60)")
        return {"status": "not observable", "situation_check": sc, "main_measure": main,
                "supporting_check": None, "counts": counts,
                "decided_by": "Minimum count not reached: " + "; ".join(miss) + ".",
                "reading": reading}

    if slope is None or tval is None:
        return {"status": "inconclusive", "situation_check": sc, "main_measure": main,
                "supporting_check": None, "counts": counts,
                "decided_by": "The slope's t could not be computed, so neither the confirm nor the reject rule is met.",
                "reading": reading}

    if slope > 0 and tval >= 2:
        status, dec = "confirmed", "Confirm: the slope is positive with t >= 2."
    elif slope < 0 and tval <= -2:
        status, dec = "rejected", "Reject: the slope is negative with t <= -2."
    else:
        status, dec = "inconclusive", "Inconclusive: the slope's t lies between -2 and 2."

    return {"status": status, "situation_check": sc, "main_measure": main,
            "supporting_check": None, "counts": counts, "decided_by": dec, "reading": reading}
