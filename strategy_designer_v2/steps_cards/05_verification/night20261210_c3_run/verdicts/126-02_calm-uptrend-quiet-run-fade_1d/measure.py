import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 2
    COMP = "run_length"
    RAW_COL = "debug_info.components.%s.last_history_value" % COMP

    def _extract_raw(df):
        # Recorded raw value of the strategy component (only on bars where its regime was active).
        if RAW_COL in df.columns:
            return pd.to_numeric(df[RAW_COL], errors="coerce")
        if "debug_info.components" in df.columns:
            out = []
            for v in df["debug_info.components"].values:
                val = np.nan
                d = v
                if isinstance(d, str):
                    try:
                        d = json.loads(d)
                    except Exception:
                        d = None
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, dict):
                        x = c.get("last_history_value")
                        try:
                            val = float(x) if x is not None else np.nan
                        except Exception:
                            val = np.nan
                out.append(val)
            return pd.Series(out, index=df.index, dtype=float)
        return pd.Series(np.nan, index=df.index, dtype=float)

    def _recompute_run(df):
        # Consecutive days up to today whose volume is under their 20-day mean (current bar included), capped at 60.
        vol = pd.to_numeric(df["volume"], errors="coerce")
        avg = vol.rolling(20, min_periods=20).mean()
        below = (vol < avg).fillna(False).values
        run = np.zeros(len(df))
        c = 0
        for i, b in enumerate(below):
            c = c + 1 if b else 0
            run[i] = min(c, 60)
        return pd.Series(run, index=df.index)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            raw = _extract_raw(df)
            rec = _recompute_run(df)
            run = raw.where(raw.notna(), rec)
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & (run >= 2) & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean excess 2-day fall after short cases (coin's 2-day return minus its mean, short direction)"
    threshold = "confirm: mean > 0 with t >= 2 and positive slope; reject: mean < 0 with t <= -2"
    reading = ("Raw run length is read from the recorded run_length last_history_value and recomputed from volume "
               "(20-day mean including the current bar) where not recorded; the t sums case deviations per calendar "
               "day (UTC) with a G/(G-1) correction; the slope is ordinary least squares of excess fall on |forecast| "
               "over all cases; the 30-case minimum is counted in distinct days.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars inside a quiet run "
                           "of 2 or more days, as the Fidelity's situation and side require."
                           if n_active > 0 else "The record has no bar with a non-zero forecast."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    cases = []  # (day, excess_fall, abs_forecast)
    for coin, wins in bars.items():
        grid_rets = []
        per_win = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for i in range(0, len(df) - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                per_win.append((ts.iloc[i].floor("D"), r, fc[i]))
        if not grid_rets:
            continue
        mu = float(np.mean(grid_rets))
        for day, r, f in per_win:
            if np.isfinite(f) and f < 0:
                cases.append((day, -(r - mu), abs(float(f))))

    n_cases = len(cases)
    days = sorted(set(c[0] for c in cases))
    n_days = len(days)
    counts = {"independent cases (days)": n_days, "cases": n_cases}

    mean_ex = None
    t = None
    slope = None
    if n_cases > 0:
        x = np.array([c[1] for c in cases])
        mean_ex = float(x.mean())
        if n_days >= 2:
            dev = pd.Series(x - mean_ex, index=[c[0] for c in cases]).groupby(level=0).sum().values
            G = len(dev)
            se = np.sqrt(G / (G - 1.0) * np.sum(dev ** 2)) / n_cases
            t = float(mean_ex / se) if se > 0 else None
        a = np.array([c[2] for c in cases])
        if n_cases >= 2 and np.ptp(a) > 0:
            slope = float(stats.linregress(a, x).slope)

    slope_pass = None if slope is None else bool(slope > 0)

    if n_days < 30:
        status = "not observable"
        decided = "Fewer than the plan's minimum of 30 independent cases (days): %d." % n_days
    elif t is None:
        status = "inconclusive"
        decided = "The t of the mean excess fall could not be computed, so neither confirm nor reject is met."
    elif mean_ex > 0 and t >= 2 and slope_pass:
        status = "confirmed"
        decided = "Mean excess fall above 0 with t >= 2 and a positive slope on |forecast| (confirm rule)."
    elif mean_ex < 0 and t <= -2:
        status = "rejected"
        decided = "Mean excess fall below 0 with t <= -2 (reject rule)."
    elif t >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the slope on |forecast| is not positive (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "t lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_ex,
            "statistic": None if t is None else {"name": "t of the mean, cases of one day taken together", "value": t},
            "threshold": threshold,
        },
        "supporting_check": {"name": "OLS slope of excess fall on |forecast|", "value": slope, "passed": slope_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
