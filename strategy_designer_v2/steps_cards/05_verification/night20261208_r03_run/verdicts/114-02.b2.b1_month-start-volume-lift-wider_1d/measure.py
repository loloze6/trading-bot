import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    WVR_COL = "debug_info.components.excess_volume.last_history_value"

    def _ts(df):
        return pd.to_datetime(df["timestamp"], utc=True)

    def _ratio(df, ts):
        # recorded raw value of the same-weekday volume ratio (weeks 12, step 7) where present,
        # else recomputed from the window's own volumes (same weekday, 12 prior weeks)
        rec = pd.to_numeric(df[WVR_COL], errors="coerce") if WVR_COL in df.columns else pd.Series(np.nan, index=df.index)
        vol = pd.to_numeric(df["volume"], errors="coerce").values
        dates = ts.dt.floor("D")
        vmap = dict(zip(dates.values, vol))
        out = rec.values.astype(float).copy()
        for i in range(len(df)):
            if np.isfinite(out[i]):
                continue
            d = dates.iloc[i]
            past = []
            for k in range(1, 13):
                v = vmap.get((d - pd.Timedelta(days=7 * k)).to_datetime64())
                if v is None or not np.isfinite(v):
                    past = None
                    break
                past.append(v)
            if past:
                m = float(np.mean(past))
                if m > 0 and np.isfinite(vol[i]):
                    out[i] = vol[i] / m
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            ts = _ts(df)
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            dom = ts.dt.day.values
            ratio = _ratio(df, ts)
            situ = (dom == 1) & np.isfinite(ratio) & (ratio >= 1.0 - 1e-9)
            active = f != 0
            n_active += int(active.sum())
            n_agree += int((active & situ & (f > 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "forecast-weighted mean excess 3-bar return of first-of-month cases with forecast >= 2"
    thr = "confirm: > 0 with t >= 2 (and correlation > 0); reject: < 0 with t <= -2"
    reading = ("Cases are first-of-month bars (UTC date) with forecast >= 2 and a full 3-bar forward return inside their window; "
               "the coin's mean 3-bar return is taken on the non-overlapping grid (positions 0,3,6,...) of all its windows; "
               "the t of the weighted mean clusters by date (per-date sums of weight x deviation from the weighted mean, "
               "SE = sqrt(D/(D-1) * sum of squared date sums) / sum of weights); the correlation is Pearson over cases; "
               "the minimum counts are read on cases with a valid return, and fewer than the minimums gives 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars on a month's first day "
                           "with same-weekday volume ratio >= 1, as the Fidelity's situation and side require."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    # coin's mean 3-bar return over all its windows (non-overlapping grid)
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values
            for p in range(0, len(c) - H, H):
                r = c[p + H] / c[p] - 1.0
                if np.isfinite(r):
                    rets.append(r)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            ts = _ts(df)
            f = pd.to_numeric(df["forecast"], errors="coerce").values
            c = pd.to_numeric(df["close"], errors="coerce").values
            dom = ts.dt.day.values
            dates = ts.dt.floor("D")
            for i in range(len(df)):
                if dom[i] != 1 or not np.isfinite(f[i]) or f[i] < 2:
                    continue
                if i + H >= len(df):
                    continue
                r = c[i + H] / c[i] - 1.0
                if not np.isfinite(r) or not np.isfinite(coin_mean.get(coin, np.nan)):
                    continue
                rows.append((dates.iloc[i], float(f[i]), r - coin_mean[coin]))

    n_cases = len(rows)
    n_dates = len(set(r[0] for r in rows))
    counts = {"cases": n_cases, "distinct month-start dates": n_dates}

    value = None
    tval = None
    corr = None
    if n_cases > 0:
        d = pd.DataFrame(rows, columns=["date", "f", "x"])
        sw = d["f"].sum()
        value = float((d["f"] * d["x"]).sum() / sw)
        d["dev"] = d["f"] * (d["x"] - value)
        g = d.groupby("date")["dev"].sum().values
        D = len(g)
        if D > 1:
            se = np.sqrt(D / (D - 1) * np.sum(g ** 2)) / sw
            tval = float(value / se) if se > 0 else None
        if n_cases > 2 and d["f"].std() > 0 and d["x"].std() > 0:
            corr = float(np.corrcoef(d["f"], d["x"])[0, 1])

    sup_pass = None if corr is None else bool(corr > 0)
    supporting = {"name": "correlation of forecast with excess 3-bar return", "value": corr, "passed": sup_pass}
    statistic = {"name": "t of weighted mean, clustered by date", "value": tval} if tval is not None else None

    if n_cases < 100 or n_dates < 30:
        status = "not observable"
        decided = f"Minimum counts not reached: {n_cases} cases (need 100) over {n_dates} month-start dates (need 30)."
    elif tval is None:
        status = "inconclusive"
        decided = "The t of the weighted mean could not be computed, so neither the confirm nor the reject rule is met."
    elif value > 0 and tval >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "Weighted mean excess return above 0 with t >= 2 and correlation above 0: the confirm rule."
        else:
            status = "inconclusive"
            decided = "A confirming t whose correlation is not above 0: the inconclusive rule."
    elif value < 0 and tval <= -2:
        status = "rejected"
        decided = "Weighted mean excess return below 0 with t <= -2: the reject rule."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2: the inconclusive rule."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": value, "statistic": statistic, "threshold": thr},
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
