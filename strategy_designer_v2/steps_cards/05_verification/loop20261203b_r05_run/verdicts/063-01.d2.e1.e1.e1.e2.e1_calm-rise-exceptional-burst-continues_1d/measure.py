import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 10
    RAW = "debug_info.components.burst.last_history_value"
    MIN_CASES = 100

    def raw_from_prices(close):
        # 5-day return over the mean absolute 5-day return of the last 30 days, minus 1 ("centred")
        r5 = close / close.shift(5) - 1.0
        base = r5.abs().rolling(30, min_periods=30).mean()
        out = r5 / base - 1.0
        return out.where(base > 0)

    # ---------- 1. situation check ----------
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
            missing = raw.isna()
            if missing.any():
                raw = raw.where(~missing, raw_from_prices(close))
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            # situation: 5-day rise above one usual 5-day move (raw centred value > 0); side: long
            agree = active & (raw > 0) & (fc > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.90)

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are long bars where the 5-day return "
                          "exceeds one usual 5-day move (raw centred value > 0), as the plan's situation requires.",
            "reading": None,
        }

    # ---------- 2. criterion ----------
    # coin's mean 10-bar return over all windows (non-overlapping grid of each window)
    coin_mean = {}
    grids = {}
    for coin, wins in bars.items():
        allr = []
        grids[coin] = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for i in range(0, n - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                allr.append(r)
                grids[coin].append((r, fc[i], ts.iloc[i].normalize()))
        coin_mean[coin] = float(np.mean(allr)) if allr else np.nan

    xs, fs, days = [], [], []
    for coin, rows in grids.items():
        m = coin_mean[coin]
        if not np.isfinite(m):
            continue
        for r, f, day in rows:
            if np.isfinite(f) and f > 0:
                xs.append(r - m)
                fs.append(f)
                days.append(day)

    n_cases = len(xs)
    n_days = len(set(days))
    counts = {"cases with forecast > 0": int(n_cases), "days": int(n_days)}
    sc = {"agreement": (float(agreement) if agreement is not None else None), "passed": True}
    main_name = "forecast-weighted mean excess 10-bar return (cases with forecast > 0)"
    thr = "confirm: > 0 with t >= 2 and slope > 0; reject: < 0 with t <= -2"

    if n_cases < MIN_CASES:
        return {
            "status": "not observable",
            "situation_check": sc,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": {"name": "OLS slope of excess return on forecast", "value": None, "passed": None},
            "counts": counts,
            "decided_by": f"Only {n_cases} cases with forecast > 0, below the plan's minimum of 100.",
            "reading": "Grid cases are bars at positions 0,10,20,... of each window with a full 10-bar return inside the "
                       "window; the coin's mean is the mean of all its grid 10-bar returns over all windows; days are UTC dates.",
        }

    x = np.array(xs, float)
    f = np.array(fs, float)
    W = f.sum()
    mw = float((f * x).sum() / W)
    # day-clustered standard error of the weighted mean
    dfc = pd.DataFrame({"u": f * (x - mw), "day": days})
    s = dfc.groupby("day")["u"].sum().values
    G = len(s)
    if G > 1:
        var = (s ** 2).sum() / W ** 2 * G / (G - 1)
        se = np.sqrt(var)
        t = float(mw / se) if se > 0 else float("nan")
    else:
        t = float("nan")

    if np.ptp(f) > 0:
        slope = float(stats.linregress(f, x).slope)
    else:
        slope = float("nan")
    slope_ok = bool(np.isfinite(slope) and slope > 0)

    if np.isfinite(t) and mw > 0 and t >= 2:
        if slope_ok:
            status = "confirmed"
            decided = "The weighted mean excess return is above 0 with t >= 2 and the slope is above 0."
        else:
            status = "inconclusive"
            decided = "The main measure meets the confirm rule but the slope is at or below 0."
    elif np.isfinite(t) and mw < 0 and t <= -2:
        status = "rejected"
        decided = "The weighted mean excess return is below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t of the weighted mean excess return lies between -2 and 2 (neither rule met)."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": {"name": main_name, "value": mw,
                         "statistic": {"name": "t of the weighted mean, cases of one day summed",
                                       "value": (t if np.isfinite(t) else None)},
                         "threshold": thr},
        "supporting_check": {"name": "OLS slope of excess 10-bar return on forecast",
                             "value": (slope if np.isfinite(slope) else None), "passed": slope_ok},
        "counts": counts,
        "decided_by": decided,
        "reading": "Grid cases are bars at positions 0,10,20,... of each window with a full 10-bar return inside the window "
                   "and forecast > 0; the coin's mean is over all its grid returns in all windows; the t clusters the weighted "
                   "deviations by UTC date; fewer than 100 cases is reported as not observable.",
    }
