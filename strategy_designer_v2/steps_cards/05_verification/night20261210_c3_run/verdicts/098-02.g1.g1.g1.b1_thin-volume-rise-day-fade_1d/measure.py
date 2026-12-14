import json
import numpy as np
import pandas as pd
from scipy import stats


def _comp_value(cell, comp_id, key="last_history_value"):
    """Read a component's value from a debug_info.components cell (dict or JSON string)."""
    if cell is None:
        return np.nan
    if isinstance(cell, float) and np.isnan(cell):
        return np.nan
    d = cell
    if isinstance(cell, str):
        try:
            d = json.loads(cell)
        except Exception:
            return np.nan
    if not isinstance(d, dict):
        return np.nan
    c = d.get(comp_id)
    if not isinstance(c, dict):
        return np.nan
    v = c.get(key)
    try:
        return float(v)
    except Exception:
        return np.nan


def measure(bars):
    H = 2
    MIN_DAYS = 30

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    n_active_uncomputable = 0

    # ---------- 2. criterion data ----------
    case_rows = []   # (coin, day, excess_short, size)

    for coin in sorted(bars.keys()):
        coin_windows = bars[coin]
        grid_rets_all = []
        coin_cases = []
        for w in sorted(coin_windows.keys()):
            df = coin_windows[w]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float)
            high = pd.to_numeric(df["high"], errors="coerce").astype(float)
            low = pd.to_numeric(df["low"], errors="coerce").astype(float)
            vol = pd.to_numeric(df["volume"], errors="coerce").astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float)

            # raw component values: day return (recorded as 'rise' where active, else from prices)
            day_ret = close / close.shift(1) - 1.0
            rise_raw = pd.Series(np.nan, index=df.index)
            flat_col = "debug_info.components.rise.last_history_value"
            if flat_col in df.columns:
                rise_raw = pd.to_numeric(df[flat_col], errors="coerce").astype(float)
            elif "debug_info.components" in df.columns:
                rise_raw = df["debug_info.components"].apply(lambda c: _comp_value(c, "rise"))
            day_ret = day_ret.where(day_ret.notna(), rise_raw)

            rng = high - low
            close_loc = (close - low) / rng.where(rng != 0)
            prior_mean_vol = vol.shift(1).rolling(20, min_periods=20).mean()
            vol_ratio = vol / prior_mean_vol.where(prior_mean_vol != 0)

            computable = day_ret.notna() & close_loc.notna() & vol_ratio.notna()
            situation = (day_ret > 0) & (close_loc > 0.5) & (vol_ratio < 1.0)

            active = fc.notna() & (fc != 0)
            act_comp = active & computable
            n_active += int(act_comp.sum())
            n_active_uncomputable += int((active & ~computable).sum())
            n_agree += int((act_comp & situation & (fc < 0)).sum())

            # grid of 2 bars from each window's first row
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            fwd = close.shift(-H) / close - 1.0
            for i in range(0, len(df), H):
                r = fwd.iloc[i]
                if pd.isna(r):
                    continue
                grid_rets_all.append(float(r))
                f = fc.iloc[i]
                if pd.notna(f) and f < 0 and pd.notna(ts.iloc[i]):
                    coin_cases.append((ts.iloc[i].floor("D"), float(r), abs(float(f))))

        if len(grid_rets_all) == 0:
            continue
        coin_mean = float(np.mean(grid_rets_all))
        for day, r, size in coin_cases:
            case_rows.append((coin, day, -(r - coin_mean), size))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "mean short-direction 2-day excess return over coin mean, per case day"
    threshold = "confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2; at least 30 case days"
    reading = ("Detector components rebuilt from prices inside each window (day return, close location (close-low)/(high-low), "
               "volume over the mean of the 20 prior bars), active bars whose values cannot be computed (window start) "
               "left out of the agreement; cases are grid bars with forecast < 0, the coin mean is over all its grid 2-bar returns, "
               "the slope is the least-squares slope of per-case excess on |forecast|, and the plan's 30 case days minimum is treated as a minimum count (not observable).")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars checked": n_active, "active bars not computable": n_active_uncomputable},
            "decided_by": ("Fewer than 90% of active bars are up days closing in the upper half of the range on volume below the "
                           "prior 20-day mean with a short forecast" if n_active > 0 else "No active bar could be checked against the situation."),
            "reading": reading,
        }

    cases = pd.DataFrame(case_rows, columns=["coin", "day", "excess", "size"])
    n_cases = int(len(cases))
    if n_cases > 0:
        daily = cases.groupby("day")["excess"].sum()
    else:
        daily = pd.Series(dtype=float)
    n_days = int(len(daily))

    mean_val = float(daily.mean()) if n_days > 0 else None
    t_val = None
    if n_days >= 2:
        sd = float(daily.std(ddof=1))
        if sd > 0:
            t_val = float(mean_val / (sd / np.sqrt(n_days)))

    slope = None
    if n_cases >= 3 and cases["size"].nunique() > 1:
        lr = stats.linregress(cases["size"].values, cases["excess"].values)
        slope = float(lr.slope)
    slope_pass = (slope > 0) if slope is not None else None

    counts = {"independent case days": n_days, "cases": n_cases}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} independent case days, below the plan's minimum of 30."
    elif t_val is None:
        status = "inconclusive"
        decided = "The t of the mean could not be computed (no dispersion across case days)."
    elif mean_val > 0 and t_val >= 2 and slope_pass is True:
        status = "confirmed"
        decided = "Mean short-direction excess 2-day return above 0 with t >= 2 and a positive slope on forecast size."
    elif mean_val < 0 and t_val <= -2:
        status = "rejected"
        decided = "Mean short-direction excess 2-day return below 0 with t <= -2."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the supporting slope is at or below 0 (or not computable)."
    else:
        status = "inconclusive"
        decided = "t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_val,
            "statistic": ({"name": "t of the mean over case days", "value": t_val} if t_val is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {"name": "slope of short excess 2-day return on |forecast|", "value": slope, "passed": slope_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
