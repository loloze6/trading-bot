import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    BAND = 2.0
    MIN_DAYS = 30
    ATS_COL = "debug_info.components.small_trades.last_history_value"

    # ---------- 1. Situation check ----------
    n_active_known = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            rise = close / close.shift(3) - 1.0
            # Trade-size ratio: recorded raw value where present, else recomputed from volume and trade_count
            vol = pd.to_numeric(d["volume"], errors="coerce")
            tc = pd.to_numeric(d["trade_count"], errors="coerce") if "trade_count" in d.columns else pd.Series(np.nan, index=d.index)
            v3 = vol.rolling(3, min_periods=3).sum()
            t3 = tc.rolling(3, min_periods=3).sum()
            v30 = vol.rolling(30, min_periods=30).sum()
            t30 = tc.rolling(30, min_periods=30).sum()
            with np.errstate(divide="ignore", invalid="ignore"):
                ats_re = (v3 / t3) / (v30 / t30) - 1.0
            ats_re = ats_re.replace([np.inf, -np.inf], np.nan)
            if ATS_COL in d.columns:
                ats = pd.to_numeric(d[ATS_COL], errors="coerce").combine_first(ats_re)
            else:
                ats = ats_re
            active = fc != 0
            known = rise.notna() & ats.notna()
            situ = (rise > 0) & (ats < 0)
            mask = active & known
            n_active_known += int(mask.sum())
            n_agree += int((mask & situ & (fc > 0)).sum())

    agreement = (n_agree / n_active_known) if n_active_known > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    main_name = "mean excess 10-bar return of the bets over the coin's normal drift"
    thr = "confirm: t >= 2 over >= 30 independent days with slope > 0; reject: t <= -2 over >= 30 independent days"
    reading = ("Bars whose 3-bar rise or trade-size ratio cannot be computed inside their window are left out of the situation check; "
               "a bet is a rise of the long forecast of at least 2 points from its lowest level since the last bet (from 0 after a flat), "
               "the first bet of each 10-bar grid cell (counted from the window's first row) is the case, the case's forecast size is the "
               "forecast on its signal bar, the drift is the coin's mean 10-bar return on the same grid over all its windows, and the "
               "day-clustered t uses a D/(D-1) correction.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"independent days of cases": 0, "cases": 0},
            "decided_by": ("Only {:.1%} of the bars with a non-zero forecast are long bars of a 3-day rise with the 3-day trade size "
                           "below its 30-day norm, under the 90 % the plan's situation requires.").format(agreement),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    cases = []  # (coin, day, ret, forecast)
    drift_rets = {}
    for coin, wins in bars.items():
        rets_all = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            # normal drift grid
            for i in range(0, n, H):
                if i + H < n and np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0:
                    rets_all.append(close[i + H] / close[i] - 1.0)
            # bets
            low = 0.0
            bet_idx = []
            for i in range(n):
                f = fc[i]
                if f <= 0:
                    low = 0.0
                    continue
                if f - low >= BAND:
                    bet_idx.append(i)
                    low = f
                else:
                    low = min(low, f)
            seen_cells = set()
            for i in bet_idx:
                cell = i // H
                if cell in seen_cells:
                    continue
                seen_cells.add(cell)
                if i + H < n and np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0:
                    r = close[i + H] / close[i] - 1.0
                    cases.append((coin, ts.iloc[i].floor("D"), r, float(fc[i])))
        drift_rets[coin] = float(np.mean(rets_all)) if len(rets_all) > 0 else np.nan

    rows = [(c, day, r - drift_rets.get(c, np.nan), f) for (c, day, r, f) in cases]
    rows = [x for x in rows if np.isfinite(x[2])]
    n_cases = len(rows)
    days = sorted(set(x[1] for x in rows))
    D = len(days)

    mean_ex = None
    t = None
    slope = None
    if n_cases > 0:
        ex = np.array([x[2] for x in rows], dtype=float)
        fs = np.array([x[3] for x in rows], dtype=float)
        mean_ex = float(ex.mean())
        dev = ex - mean_ex
        day_sums = pd.Series(dev).groupby([x[1] for x in rows]).sum().values
        if D > 1:
            se = np.sqrt(D / (D - 1.0) * np.sum(day_sums ** 2)) / n_cases
            if se > 0:
                t = float(mean_ex / se)
        if n_cases >= 2 and np.unique(fs).size >= 2:
            slope = float(np.polyfit(fs, ex, 1)[0])

    slope_pass = None if slope is None else bool(slope > 0)

    if D < MIN_DAYS:
        status = "not observable"
        decided = "Fewer than 30 independent days of cases ({} days), the plan's minimum.".format(D)
    elif t is None:
        status = "inconclusive"
        decided = "The t of the mean excess return could not be computed, so neither rule is met."
    elif t >= 2:
        if slope_pass:
            status = "confirmed"
            decided = "The mean excess 10-bar return has a t of 2 or more over at least 30 independent days and the slope is above 0."
        else:
            status = "inconclusive"
            decided = "A t of 2 or more with a slope of 0 or below (or no slope) is inconclusive."
    elif t <= -2:
        status = "rejected"
        decided = "The mean excess 10-bar return has a t of -2 or less over at least 30 independent days."
    else:
        status = "inconclusive"
        decided = "A t strictly between -2 and 2 is inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_ex,
            "statistic": None if t is None else {"name": "t of the mean, cases of one day summed", "value": t},
            "threshold": thr,
        },
        "supporting_check": {"name": "OLS slope of excess return on forecast size", "value": slope, "passed": slope_pass},
        "counts": {"independent days of cases": int(D), "cases": int(n_cases)},
        "decided_by": decided,
        "reading": reading,
    }
