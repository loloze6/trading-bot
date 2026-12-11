import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    COMP = "scaled_rise"
    FLAT_COL = "debug_info.components.%s.last_history_value" % COMP

    def _raw_from_components(cell):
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
        if isinstance(c, str):
            try:
                c = json.loads(c)
            except Exception:
                return np.nan
        if not isinstance(c, dict):
            return np.nan
        v = c.get("last_history_value")
        try:
            return float(v)
        except Exception:
            return np.nan

    def _raw_series(df):
        if FLAT_COL in df.columns:
            raw = pd.to_numeric(df[FLAT_COL], errors="coerce")
        elif "debug_info.components" in df.columns:
            raw = df["debug_info.components"].apply(_raw_from_components).astype(float)
        else:
            raw = pd.Series(np.nan, index=df.index)
        # Fallback where not recorded: recompute from prices inside the window.
        # The sign of the swing-scaled rise is the sign of the 5-day return.
        close = df["close"].astype(float)
        r1 = close.pct_change()
        sd = r1.rolling(20, min_periods=20).std()
        recomputed = (close / close.shift(H) - 1.0) / (sd * np.sqrt(H))
        recomputed = recomputed.where(sd > 0)
        raw = raw.where(raw.notna(), recomputed)
        return raw.values

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            raw = _raw_series(df)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            good = active & (fc > 0) & np.isfinite(raw) & (raw > 0)
            n_agree += int(good.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "slope of next-5-bar excess return on the recorded forecast (grid cases, forecast > 0), before costs"
    threshold_txt = "confirm: t >= 2 with top-third mean excess > 0; reject: t <= -2; inconclusive otherwise or with fewer than 30 independent days"
    reading = ("The situation is the recorded raw swing-scaled 5-day rise above 0 (recomputed from prices only where not recorded) on long bars; "
               "the slope is ordinary least squares over the cases with a standard error clustered by day (each day's score contributions summed into one piece of evidence), "
               "the top third is the cases with a forecast at or above the 2/3 quantile of the cases' forecasts, "
               "and 'fewer than 30 independent days' is treated as the plan's minimum count, giving 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "agreeing bars": int(n_agree)},
            "decided_by": ("Only %.1f%% of the bars with a non-zero forecast are long bars after a positive swing-scaled 5-day rise, "
                           "below the 90%% the plan's situation requires." % (100.0 * agreement)),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    xs, ys, days = [], [], []
    for coin, wins in bars.items():
        # holding: coin's mean 5-bar return over all its windows, on the non-overlapping grid
        hold_rets = []
        per_window = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n, H):
                if i + H < n and np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0:
                    r = close[i + H] / close[i] - 1.0
                    hold_rets.append(r)
                    per_window.append((fc[i], r, ts.iloc[i].normalize()))
        if len(hold_rets) == 0:
            continue
        hold_mean = float(np.mean(hold_rets))
        for f, r, d in per_window:
            if np.isfinite(f) and f > 0 and np.isfinite(r):
                xs.append(float(f))
                ys.append(float(r - hold_mean))
                days.append(d)

    x = np.array(xs, dtype=float)
    y = np.array(ys, dtype=float)
    n_cases = int(len(x))
    day_keys = pd.Series(days)
    n_days = int(day_keys.nunique()) if n_cases > 0 else 0

    slope = None
    t_stat = None
    if n_cases >= 3 and np.var(x) > 0:
        xm = x.mean()
        ym = y.mean()
        sxx = float(np.sum((x - xm) ** 2))
        slope = float(np.sum((x - xm) * (y - ym)) / sxx)
        intercept = ym - slope * xm
        resid = y - intercept - slope * x
        score = (x - xm) * resid
        g = pd.Series(score).groupby(day_keys.values).sum().values
        G = len(g)
        if G > 1:
            corr = (G / (G - 1.0)) * ((n_cases - 1.0) / max(n_cases - 2.0, 1.0))
            var = corr * float(np.sum(g ** 2)) / (sxx ** 2)
            if var > 0:
                t_stat = float(slope / np.sqrt(var))

    top_mean = None
    n_top = 0
    if n_cases > 0:
        q = float(np.quantile(x, 2.0 / 3.0))
        top = x >= q
        n_top = int(top.sum())
        if n_top > 0:
            top_mean = float(np.mean(y[top]))
    top_passed = None if top_mean is None else bool(top_mean > 0)

    counts = {"independent days of cases": n_days, "cases": n_cases, "top-third cases": n_top}

    if n_days < 30:
        status = "not observable"
        decided = "Fewer than 30 independent days of cases (%d), the plan's minimum." % n_days
    elif t_stat is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so the result meets neither the confirm nor the reject rule."
    elif t_stat >= 2 and top_passed:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the top-third mean excess return is above 0."
    elif t_stat <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif t_stat >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the top-third mean excess return is at or below 0."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if t_stat is None else {"name": "slope t, day-clustered", "value": t_stat},
            "threshold": threshold_txt,
        },
        "supporting_check": {"name": "top-third mean excess 5-bar return above 0", "value": top_mean, "passed": top_passed},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
