import json
import ast
import numpy as np
import pandas as pd
from scipy import stats


def _component_value(cell, comp_id, key="last_history_value"):
    """Read a component's recorded value from a debug_info.components cell (dict or serialised dict)."""
    if cell is None:
        return np.nan
    if isinstance(cell, float) and np.isnan(cell):
        return np.nan
    d = cell
    if isinstance(cell, str):
        s = cell.strip()
        if not s:
            return np.nan
        try:
            d = json.loads(s)
        except Exception:
            try:
                d = ast.literal_eval(s)
            except Exception:
                return np.nan
    if not isinstance(d, dict):
        return np.nan
    c = d.get(comp_id)
    if not isinstance(c, dict):
        return np.nan
    v = c.get(key)
    try:
        v = float(v)
    except Exception:
        return np.nan
    return v


def _recorded_reclaim(df):
    flat_col = "debug_info.components.above_prefall.last_history_value"
    if flat_col in df.columns:
        return pd.to_numeric(df[flat_col], errors="coerce").to_numpy(dtype=float)
    if "debug_info.components" in df.columns:
        return np.array([_component_value(c, "above_prefall") for c in df["debug_info.components"]], dtype=float)
    return np.full(len(df), np.nan)


def _long_bets(fc):
    """Bars where the forecast rises on the long side by >= 2 points from its lowest level since the last bet."""
    bets = np.zeros(len(fc), dtype=bool)
    base = 0.0
    for i, f in enumerate(fc):
        if not np.isfinite(f) or f <= 0:
            base = 0.0
            continue
        if f - base >= 2.0:
            bets[i] = True
            base = f
        else:
            base = min(base, f)
    return bets


def measure(bars):
    H = 5
    BAND = 2.0
    MIN_DAYS = 30

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    n_active_unevaluable = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            r = close.pct_change()
            std20 = r.rolling(20, min_periods=20).std(ddof=1)
            maxfall = (-r).rolling(5, min_periods=5).max()
            fall = (maxfall / std20).to_numpy(dtype=float)
            prior_high = close.shift(1).rolling(5, min_periods=5).max()
            reclaim_px = (close / prior_high - 1.0).to_numpy(dtype=float)
            reclaim_rec = _recorded_reclaim(df)
            reclaim = np.where(np.isfinite(reclaim_rec), reclaim_rec, reclaim_px)
            for i in range(len(df)):
                if fc[i] == 0:
                    continue
                if not (np.isfinite(fall[i]) and np.isfinite(reclaim[i])):
                    n_active_unevaluable += 1
                    continue
                n_active += 1
                situ = (fall[i] >= 2.0) and (reclaim[i] > 0.0)
                if situ and fc[i] > 0:
                    n_agree += 1

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    check_reading = ("situation recomputed from closes inside each window (largest one-day fall of the last 5 bars over "
                     "the ddof-1 std of the last 20 one-day returns >= 2, and close above the max of the 5 prior closes, "
                     "the latter read from the recorded above_prefall raw value when present); active bars too close to "
                     "a window's start to recompute the fall (%d) are left out of the agreement" % n_active_unevaluable)

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": "mean excess 5-day return of long cases", "value": None,
                             "statistic": None, "threshold": "t >= 2 (confirm), t <= -2 (reject)"},
            "supporting_check": None,
            "counts": {"distinct days with cases": None},
            "decided_by": ("Only %.1f%% of the active bars are bars of a >=2-std fall in the last 5 days with the close above "
                           "the prior 5-day closing high and a long forecast, under the 90%% required." % (100 * agreement)),
            "reading": check_reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        # coin drift: mean 5-bar return on the non-overlapping grid of all its windows
        grid_rets = []
        prepared = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            n = len(df)
            for p in range(0, n - H, H):
                a, b = close[p], close[p + H]
                if np.isfinite(a) and np.isfinite(b) and a > 0:
                    grid_rets.append(b / a - 1.0)
            prepared.append((df, close))
        if not grid_rets:
            continue
        drift = float(np.mean(grid_rets))
        for df, close in prepared:
            n = len(df)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            bets = _long_bets(fc)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            for start in range(0, n, H):
                cell = np.where(bets[start:min(start + H, n)])[0]
                if len(cell) == 0:
                    continue
                t = start + int(cell[0])
                if t + H >= n:
                    continue
                a, b = close[t], close[t + H]
                if not (np.isfinite(a) and np.isfinite(b) and a > 0):
                    continue
                if pd.isna(ts.iloc[t]):
                    continue
                rows.append({"coin": coin, "day": ts.iloc[t].strftime("%Y-%m-%d"),
                             "excess": b / a - 1.0 - drift, "forecast": fc[t]})

    cases = pd.DataFrame(rows, columns=["coin", "day", "excess", "forecast"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    reading = (check_reading + "; a case is the first long bet (forecast rise >= 2 from its lowest positive level since "
               "the last bet, from 0 after a flat) in each 5-bar grid cell counted from each window's first row, its 5-bar "
               "return must end inside the window, the drift is the coin's mean 5-bar return on that grid over all its "
               "windows, the t uses per-day summed deviations with a D/(D-1) correction, and the slope is an OLS of "
               "excess on the signal bar's forecast.")

    threshold = "confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2"
    counts = {"distinct days with cases": n_days, "cases": n_cases}

    mean = float(cases["excess"].mean()) if n_cases else None
    tval = None
    if n_cases >= 2 and n_days >= 2:
        dev = cases["excess"] - mean
        S = dev.groupby(cases["day"]).sum().to_numpy(dtype=float)
        D = len(S)
        var = (D / (D - 1.0)) * np.sum(S ** 2) / (n_cases ** 2)
        if var > 0:
            tval = float(mean / np.sqrt(var))

    slope = None
    if n_cases >= 3 and cases["forecast"].nunique() > 1:
        slope = float(stats.linregress(cases["forecast"].to_numpy(float), cases["excess"].to_numpy(float)).slope)
    slope_passed = None if slope is None else bool(slope > 0)

    main = {"name": "mean excess 5-day return of long cases over the coin's drift",
            "value": mean,
            "statistic": {"name": "t of the mean, cases of one day pooled", "value": tval} if tval is not None else None,
            "threshold": threshold}
    support = {"name": "OLS slope of excess return on signal-bar forecast", "value": slope, "passed": slope_passed}
    sc = {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)}

    if n_days < MIN_DAYS:
        return {"status": "not observable", "situation_check": sc, "main_measure": main,
                "supporting_check": support, "counts": counts,
                "decided_by": "Only %d distinct days with cases, under the 30 the plan requires for a verdict." % n_days,
                "reading": reading}

    if tval is not None and mean > 0 and tval >= 2 and slope_passed:
        status = "confirmed"
        decided = "The mean excess 5-day return is positive with t >= 2 and the slope is positive."
    elif tval is not None and mean < 0 and tval <= -2:
        status = "rejected"
        decided = "The mean excess 5-day return is negative with t <= -2."
    else:
        status = "inconclusive"
        if tval is not None and mean > 0 and tval >= 2:
            decided = "The mean excess 5-day return is positive with t >= 2 but the slope is not positive."
        else:
            decided = "The t of the mean excess 5-day return lies between -2 and 2 (or could not be computed)."

    return {"status": status, "situation_check": sc, "main_measure": main,
            "supporting_check": support, "counts": counts,
            "decided_by": decided, "reading": reading}
