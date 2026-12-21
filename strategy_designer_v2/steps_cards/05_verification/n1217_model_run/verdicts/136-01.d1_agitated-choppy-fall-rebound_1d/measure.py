import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "scaled_fall"
    H = 2
    BAND = 2.0
    MIN_DAYS = 30

    def _parse_comp(cell):
        """Return the scaled_fall component's last_history_value from a debug_info.components cell."""
        if cell is None:
            return np.nan
        if isinstance(cell, float) and np.isnan(cell):
            return np.nan
        d = cell
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(COMP)
        if isinstance(c, dict):
            v = c.get("last_history_value")
            try:
                return float(v) if v is not None else np.nan
            except Exception:
                return np.nan
        return np.nan

    def _raw_series(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        if "debug_info.components" in df.columns:
            return np.array([_parse_comp(x) for x in df["debug_info.components"]], dtype=float)
        return np.full(len(df), np.nan)

    def _cluster_t_mean(x, days):
        n = len(x)
        if n < 2:
            return np.nan, np.nan
        m = float(np.mean(x))
        dev = pd.Series(x - m).groupby(np.asarray(days)).sum().to_numpy()
        D = len(dev)
        if D < 2:
            return m, np.nan
        var = (D / (D - 1.0)) * float(np.sum(dev ** 2)) / (n ** 2)
        if var <= 0:
            return m, np.nan
        return m, m / np.sqrt(var)

    def _cluster_slope(xf, y, days):
        n = len(y)
        if n < 3:
            return np.nan, np.nan
        fb = float(np.mean(xf))
        yb = float(np.mean(y))
        dx = xf - fb
        sxx = float(np.sum(dx ** 2))
        if sxx <= 0:
            return np.nan, np.nan
        b = float(np.sum(dx * (y - yb))) / sxx
        a = yb - b * fb
        e = y - a - b * xf
        g = pd.Series(dx * e).groupby(np.asarray(days)).sum().to_numpy()
        D = len(g)
        if D < 2:
            return b, np.nan
        var = (D / (D - 1.0)) * float(np.sum(g ** 2)) / (sxx ** 2)
        if var <= 0:
            return b, np.nan
        return b, b / np.sqrt(var)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_series(df)
            prev = np.concatenate([[np.nan], close[:-1]])
            price_down = np.where(np.isnan(prev), False, close < prev)
            situ = np.where(~np.isnan(raw), raw > 0, price_down)
            active = (~np.isnan(fc)) & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.90)

    main_name = "mean excess 2-day return of the cases (coin return minus its mean 2-day return over all windows)"
    thr = "confirm: mean > 0 with t >= 2 over at least 30 independent days and slope check passed; reject: mean < 0 with t <= -2 over at least 30 independent days"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on the long side": int(n_agree)},
            "decided_by": "Fewer than 90 % of the bars with a non-zero forecast are long bars after a down day (positive scaled fall), the plan's situation and side.",
            "reading": "The situation is a positive raw scaled fall (or a close below the prior close where the raw value is not recorded), on the long side, regardless of regime.",
        }

    # ---------- 2. criterion ----------
    rets_all, fcs_all, days_all = [], [], []
    for coin, wins in bars.items():
        # coin drift: mean 2-day return over all windows, non-overlapping grid
        grid_rets = []
        prepared = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for p in range(0, len(close) - H, H):
                r = close[p + H] / close[p] - 1.0
                if np.isfinite(r):
                    grid_rets.append(r)
            prepared.append((df, close))
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))

        for df, close in prepared:
            n = len(df)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            day = ts.dt.floor("D").astype(str).to_numpy()
            rt = df["regime_trend"].astype(str).to_numpy()
            ra = df["regime_agitation"].astype(str).to_numpy()

            # bets: long-side rises of the forecast of at least BAND from its lowest level since last bet
            ref = 0.0
            prev_f = 0.0
            bet = np.zeros(n, dtype=bool)
            for i in range(n):
                f = fc[i]
                if f > 0:
                    if prev_f <= 0:
                        ref = 0.0
                    ref = min(ref, f) if prev_f > 0 else ref
                    if f - ref >= BAND:
                        bet[i] = True
                        ref = f
                else:
                    ref = 0.0
                prev_f = f

            seen_cells = set()
            for i in range(n):
                if not bet[i]:
                    continue
                if not (rt[i] == "choppy" and ra[i] == "agitated"):
                    continue
                cell = i // H
                if cell in seen_cells:
                    continue
                seen_cells.add(cell)
                if i + H >= n:
                    continue
                r = close[i + H] / close[i] - 1.0
                if not np.isfinite(r):
                    continue
                rets_all.append(r - drift)
                fcs_all.append(fc[i])
                days_all.append(day[i])

    y = np.array(rets_all, dtype=float)
    xf = np.array(fcs_all, dtype=float)
    days = np.array(days_all)
    n_cases = int(len(y))
    n_days = int(len(set(days_all)))

    mean, t = (np.nan, np.nan)
    if n_cases >= 2:
        mean, t = _cluster_t_mean(y, days)
    elif n_cases == 1:
        mean = float(y[0])
    slope, slope_t = _cluster_slope(xf, y, days) if n_cases >= 3 else (np.nan, np.nan)

    def _num(v):
        return None if v is None or not np.isfinite(v) else float(v)

    slope_pass = bool(np.isfinite(slope) and np.isfinite(slope_t) and slope > 0 and slope_t >= 1)

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = "Fewer than 30 independent days with cases (%d), the plan's minimum count." % n_days
    elif np.isfinite(t) and mean > 0 and t >= 2:
        if slope_pass:
            status = "confirmed"
            decided = "The mean excess 2-day return is positive with t >= 2 over at least 30 independent days, and the supporting slope is positive with t >= 1."
        else:
            status = "inconclusive"
            decided = "A main t >= 2 whose slope check fails: inconclusive."
    elif np.isfinite(t) and mean < 0 and t <= -2:
        status = "rejected"
        decided = "The mean excess 2-day return is negative with t <= -2 over at least 30 independent days."
    else:
        status = "inconclusive"
        decided = "The main t lies between -2 and 2: neither confirm nor reject."

    return {
        "status": status,
        "situation_check": {"agreement": _num(agreement) if agreement is not None else None, "passed": bool(passed)},
        "main_measure": {
            "name": main_name,
            "value": _num(mean),
            "statistic": {"name": "t of the mean, cases of one day summed (day-clustered)", "value": _num(t)} if np.isfinite(t) else None,
            "threshold": thr,
        },
        "supporting_check": {
            "name": "slope of excess 2-day return on forecast at signal bar (day-clustered t >= 1, slope > 0)",
            "value": _num(slope),
            "passed": slope_pass if np.isfinite(slope) else None,
        },
        "counts": {"independent days": n_days, "cases": n_cases},
        "decided_by": decided,
        "reading": "Cases are long bets (forecast rising at least 2 points from its lowest level since the last bet, reset at 0) on bars whose regime_trend is choppy and regime_agitation agitated, the first per 2-bar grid cell from each window's first row, needing the close 2 bars later in the same window; the drift is the coin's mean 2-day return on the non-overlapping grid of all its windows; the day-clustered t's use a D/(D-1) correction; independent days are distinct UTC dates of the signal bars.",
    }
