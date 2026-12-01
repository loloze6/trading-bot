import json
import numpy as np
import pandas as pd
from scipy import stats


COMP_ID = "scaled_fall"
HORIZON = 3
MIN_CASE_DAYS = 30
T_BAR = 2.0


def _raw_component(df, comp_id=COMP_ID, field="last_history_value"):
    """Raw component value per bar (NaN where not recorded)."""
    flat = f"debug_info.components.{comp_id}.{field}"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").astype(float).values
    out = np.full(len(df), np.nan)
    if "debug_info.components" not in df.columns:
        return out
    col = df["debug_info.components"].values
    for i, v in enumerate(col):
        d = v
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                d = None
        if isinstance(d, dict):
            c = d.get(comp_id)
            if isinstance(c, dict) and field in c:
                try:
                    out[i] = float(c[field])
                except Exception:
                    pass
    return out


def measure(bars):
    # ---------------- 1. situation check ----------------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float).values
            close = pd.to_numeric(df["close"], errors="coerce").astype(float).values
            raw = _raw_component(df)
            prev = np.concatenate([[np.nan], close[:-1]])
            price_down = close < prev  # within the window only
            down = np.where(np.isfinite(raw), raw < 0, price_down)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & down & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "mean unusual 3-day move after cases (forecast > 0), per-day clustered t"
    thr = "confirm: mean > 0 with t >= 2 over >= 30 case-days and slope > 0; reject: mean < 0 with t <= -2 over >= 30 case-days"
    reading = ("Down day read as the recorded raw scaled return < 0 (close below the previous close in the window where "
               "not recorded), side long = forecast > 0; cases are grid bars (positions 0,3,6,... per window) with "
               "forecast > 0 and a close 3 bars later in the same window; drift is the coin's mean 3-bar return on the "
               "same grid over all its windows; t uses the deviations from the mean summed per UTC day (cluster-robust "
               "standard error), and case-days count distinct UTC dates of cases.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"case-days": None},
            "decided_by": (f"Only {agreement:.1%} of the bars with a non-zero forecast are down days with a long "
                           "forecast, under the 90 % the plan's situation (long on down days only) requires."),
            "reading": reading,
        }

    # ---------------- 2. criterion ----------------
    case_dev, case_fc, case_day = [], [], []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float).values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            for t in range(0, n - HORIZON, HORIZON):
                c0, c1 = close[t], close[t + HORIZON]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                if np.isfinite(fc[t]) and fc[t] > 0 and not pd.isna(ts.iloc[t]):
                    coin_cases.append((r, float(fc[t]), ts.iloc[t].normalize()))
        if not grid_rets:
            continue
        drift = float(np.mean(grid_rets))
        for r, f, d in coin_cases:
            case_dev.append(r - drift)
            case_fc.append(f)
            case_day.append(d)

    n_cases = len(case_dev)
    n_days = len(set(case_day))
    mean_dev = float(np.mean(case_dev)) if n_cases else None

    t_val = None
    if n_cases > 0 and n_days > 1:
        x = np.array(case_dev)
        e = pd.Series(x - x.mean(), index=pd.Index(case_day))
        s = e.groupby(level=0).sum().values
        var = (np.sum(s ** 2) / n_cases ** 2) * (n_days / (n_days - 1))
        if var > 0:
            t_val = float(x.mean() / np.sqrt(var))

    slope = None
    if n_cases >= 2 and np.ptp(case_fc) > 0:
        slope = float(stats.linregress(np.array(case_fc), np.array(case_dev)).slope)
    slope_pass = None if slope is None else bool(slope > 0)

    counts = {"case-days": int(n_days), "cases": int(n_cases)}

    if n_days < MIN_CASE_DAYS:
        status = "not observable"
        decided = f"Fewer than 30 case-days ({n_days}): the plan's minimum count is not reached."
    elif t_val is not None and mean_dev > 0 and t_val >= T_BAR:
        if slope_pass:
            status = "confirmed"
            decided = "The mean unusual move is positive with t >= 2 over at least 30 case-days and the slope on the forecast is positive."
        else:
            status = "inconclusive"
            decided = "t >= 2 with a slope on the forecast at or below 0 (or not computable): inconclusive."
    elif t_val is not None and mean_dev < 0 and t_val <= -T_BAR:
        status = "rejected"
        decided = "The mean unusual move is negative with t <= -2 over at least 30 case-days."
    else:
        status = "inconclusive"
        decided = "t is between -2 and 2 (or not computable) over at least 30 case-days: inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_dev,
            "statistic": None if t_val is None else {"name": "t of the mean, same-day cases summed", "value": t_val},
            "threshold": thr,
        },
        "supporting_check": {"name": "least-squares slope of unusual move on forecast (> 0)",
                             "value": slope, "passed": slope_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
