import json
import numpy as np
import pandas as pd
from scipy import stats


def _component_raw(df, comp_id):
    """Recorded raw value (last_history_value) of a strategy component, NaN where not recorded."""
    flat = f"debug_info.components.{comp_id}.last_history_value"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").reset_index(drop=True)
    out = np.full(len(df), np.nan)
    if "debug_info.components" in df.columns:
        col = df["debug_info.components"].reset_index(drop=True)
        for i, v in enumerate(col):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(comp_id)
                if isinstance(c, str):
                    try:
                        c = json.loads(c)
                    except Exception:
                        c = None
                if isinstance(c, dict):
                    val = c.get("last_history_value")
                    try:
                        out[i] = float(val) if val is not None else np.nan
                    except Exception:
                        out[i] = np.nan
    return pd.Series(out)


def _log_volume_ratio(volume):
    """log(mean volume t-4..t / mean volume t-34..t-5), inside one window."""
    v = pd.Series(np.asarray(volume, dtype=float))
    short = v.rolling(5, min_periods=5).mean()
    long_ = v.shift(5).rolling(30, min_periods=30).mean()
    with np.errstate(divide="ignore", invalid="ignore"):
        r = np.log(short / long_)
    r[~np.isfinite(r)] = np.nan
    return r


def measure(bars):
    H = 5

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            rec = _component_raw(d, "vol_spell").values
            recomputed = _log_volume_ratio(d["volume"]).values
            ratio = np.where(np.isfinite(rec), rec, recomputed)
            active = fc != 0
            situ = np.isfinite(ratio) & (ratio > 0)
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc > 0)).sum())

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": None},
            "main_measure": {"name": "OLS slope t of excess 5-bar return on forecast (forecast > 0, grid bars)",
                             "value": None, "statistic": None,
                             "threshold": "t >= 2 confirms (with check), t <= -2 rejects"},
            "supporting_check": None,
            "counts": {"grid cases with a forecast above 0": 0},
            "decided_by": "No bar has a nonzero forecast, so the plan's minimum of 100 grid cases with a forecast above 0 is not reached.",
            "reading": "The situation is the 5-day over prior-30-day log volume ratio above 0 on the long side (the rising regime is checked by code, not here).",
        }

    agreement = n_agree / n_active
    passed = agreement >= 0.9
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": (f"Only {agreement:.1%} of the active bars have a long forecast while the 5-day mean volume "
                           "is above the prior 30-day mean (log ratio > 0), below the 90 % required."),
            "reading": "The situation is the 5-day over prior-30-day log volume ratio above 0 on the long side, read from the recorded vol_spell raw value or recomputed from volume where not recorded.",
        }

    # ---------- 2. criterion ----------
    # Per coin: grid 5-bar returns over all windows, coin mean over all windows.
    per_coin = {}
    for coin, wins in bars.items():
        rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                rows.append((c1 / c0 - 1.0, fc[i]))
        if rows:
            per_coin[coin] = np.array(rows, dtype=float)

    xs, ys = [], []
    for coin, arr in per_coin.items():
        mean_ret = np.nanmean(arr[:, 0])
        excess = arr[:, 0] - mean_ret
        f = arr[:, 1]
        m = np.isfinite(f) & np.isfinite(excess) & (f > 0)
        xs.append(f[m])
        ys.append(excess[m])
    x = np.concatenate(xs) if xs else np.array([])
    y = np.concatenate(ys) if ys else np.array([])
    n_cases = int(len(x))

    mean_excess = float(np.mean(y)) if n_cases > 0 else None
    slope = None
    t_slope = None
    if n_cases >= 3 and np.std(x) > 0:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        t_slope = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    check_pass = (mean_excess is not None) and (mean_excess > 0)

    main = {
        "name": "OLS slope of excess 5-bar return on forecast (grid bars, forecast > 0)",
        "value": slope,
        "statistic": {"name": "OLS slope t", "value": t_slope} if t_slope is not None else None,
        "threshold": "t >= 2 confirms (with the supporting check), t <= -2 rejects, otherwise inconclusive",
    }
    supp = {"name": "mean excess 5-bar return on grid bars with forecast > 0 above 0",
            "value": mean_excess, "passed": bool(check_pass) if mean_excess is not None else None}
    counts = {"grid cases with a forecast above 0": n_cases}
    reading = ("The coin's mean 5-bar return is the mean of all its non-overlapping grid returns (positions 0,5,10,... of each "
               "window) over all windows; the slope is an OLS fit with intercept of excess return on forecast, pooled over coins; "
               "the situation is the log volume ratio above 0 on the long side; the plan's minimum of 100 cases, if unmet, gives 'not observable'.")

    if n_cases < 100:
        status = "not observable"
        decided = f"Only {n_cases} grid cases with a forecast above 0, below the plan's minimum of 100."
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in the forecast), so neither rule is met."
    elif t_slope >= 2 and check_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the mean excess 5-bar return on forecast > 0 grid bars is above 0."
    elif t_slope <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check (mean excess return above 0) fails."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
