import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    SIT_THRESHOLD = 2.0
    VOL_PERIOD = 20
    CASE_LEVEL = -2.0
    MIN_DAYS = 30

    def _comp_value(df, cid, key):
        flat = f"debug_info.components.{cid}.{key}"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" not in df.columns:
            return out
        for i, cell in enumerate(df["debug_info.components"].tolist()):
            d = cell
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(cid)
                if isinstance(c, str):
                    try:
                        c = json.loads(c)
                    except Exception:
                        c = None
                if isinstance(c, dict):
                    v = c.get(key)
                    try:
                        out[i] = float(v)
                    except (TypeError, ValueError):
                        pass
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            vol = pd.to_numeric(df["volume"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy()
            r1 = close.pct_change()
            sd = r1.rolling(VOL_PERIOD, min_periods=VOL_PERIOD).std()
            sharp = (r1 / sd).replace([np.inf, -np.inf], np.nan).to_numpy()
            active = fc != 0
            computable = ~np.isnan(sharp)
            sel = active & computable
            n_active += int(sel.sum())
            n_agree += int((sel & (sharp >= SIT_THRESHOLD - 1e-12) & (fc < 0)).sum())
            # volume ratio fallback: volume / mean of prior 20 volumes
            vr_re = (vol / vol.shift(1).rolling(20, min_periods=20).mean()).to_numpy()
            vr = _comp_value(df, "heavy_volume", "last_history_value")
            vr = np.where(np.isnan(vr), vr_re, vr)
            prepared.setdefault(coin, {})[w] = (df, close.to_numpy(dtype=float), fc, vr)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "mean short-direction 5-day return beyond the coin's drift on cases (forecast <= -2, once per 5-bar cell)"
    main_threshold = "t >= 2 (short direction) confirms with heavy-minus-light > 0; t <= -2 rejects; otherwise inconclusive"
    reading_sit = ("The situation was recomputed from closes as the 1-day return over the standard deviation (ddof 1) of the "
                   "last 20 one-day returns including the bar, situation when >= 2 with a short forecast; active bars whose "
                   "first 20 bars of window leave it uncomputable are left out of the agreement")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_threshold},
            "supporting_check": None,
            "counts": {"active bars checked": n_active},
            "decided_by": (f"Only {agreement:.1%} of active bars are short bars with a 1-day return of at least 2 of its "
                           f"20-day swings, below the 90 % the plan's situation requires."),
            "reading": reading_sit + ".",
        }

    # ---------- 2. criterion ----------
    cases = []  # (date, unusual_short, volume_ratio)
    for coin, wins in prepared.items():
        # drift: mean 5-bar return on the non-overlapping grid over all windows
        grid_rets = []
        for w, (df, close, fc, vr) in wins.items():
            n = len(close)
            for t in range(0, n - H, H):
                if np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] != 0:
                    grid_rets.append(close[t + H] / close[t] - 1.0)
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))
        for w, (df, close, fc, vr) in wins.items():
            n = len(close)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for start in range(0, n, H):
                end = min(start + H, n)
                for t in range(start, end):
                    if fc[t] <= CASE_LEVEL:
                        if t + H < n and np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] != 0:
                            ret = close[t + H] / close[t] - 1.0
                            unusual = -(ret - drift)
                            cases.append((ts.iloc[t].normalize(), unusual, vr[t]))
                        break  # one reading per grid cell

    n_cases = len(cases)
    if n_cases > 0:
        cdf = pd.DataFrame(cases, columns=["day", "u", "vr"])
        mean_u = float(cdf["u"].mean())
        day_sums = cdf.groupby("day")["u"].sum()
        n_days = int(len(day_sums))
        if n_days >= 2 and day_sums.std(ddof=1) > 0:
            t_val = float(day_sums.mean() / (day_sums.std(ddof=1) / np.sqrt(n_days)))
        else:
            t_val = None
        sub = cdf.dropna(subset=["vr"])
        diff = None
        if len(sub) > 0:
            med = float(sub["vr"].median())
            heavy = sub.loc[sub["vr"] > med, "u"]
            light = sub.loc[sub["vr"] <= med, "u"]
            if len(heavy) > 0 and len(light) > 0:
                diff = float(heavy.mean() - light.mean())
    else:
        mean_u, t_val, n_days, diff = None, None, 0, None

    sup_passed = None if diff is None else bool(diff > 0)
    counts = {"distinct case days": n_days, "cases": n_cases}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} distinct case days, fewer than the plan's minimum of 30."
    elif t_val is not None and t_val >= 2 and sup_passed:
        status = "confirmed"
        decided = "The main t is 2 or more in the short direction and the heavy-minus-light difference is above 0."
    elif t_val is not None and t_val <= -2:
        status = "rejected"
        decided = "The main t is -2 or less: sharp rallies in this regime are followed by rises beyond the drift."
    elif t_val is not None and t_val >= 2:
        status = "inconclusive"
        decided = "The main t is 2 or more but the heavy-minus-light difference is at or below 0."
    else:
        status = "inconclusive"
        decided = "The main t lies between -2 and 2."

    reading = (reading_sit + "; a case is the first bar of each 5-bar grid cell (from each window's first row) with "
               "forecast <= -2 and a full 5-bar return inside its window, the drift is the coin's mean 5-bar return on that "
               "grid over all its windows, the t is on per-day sums of the cases' deviations, the heavy half is above the "
               "median volume ratio and the light half at or below it (ratio recomputed from volumes where unrecorded), "
               "and the plan's 'fewer than 30 distinct case days' is treated as a minimum count, so it gives "
               "'not observable'.")

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": {
            "name": main_name,
            "value": mean_u,
            "statistic": None if t_val is None else {"name": "t of the mean, cases summed per day", "value": t_val},
            "threshold": main_threshold,
        },
        "supporting_check": {
            "name": "heavy-minus-light mean short-direction unusual move (split at median volume ratio)",
            "value": diff,
            "passed": sup_passed,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
