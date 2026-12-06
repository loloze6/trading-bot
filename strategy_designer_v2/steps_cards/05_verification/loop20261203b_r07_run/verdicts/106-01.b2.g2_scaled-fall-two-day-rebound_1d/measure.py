import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    COMP = "scaled_fall"
    H = 2
    MIN_CASES = 30

    def _raw_values(df):
        """Raw component value (last_history_value) per row, NaN where not recorded."""
        flat = f"debug_info.components.{COMP}.last_history_value"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" not in df.columns:
            return out
        col = df["debug_info.components"].tolist()
        for i, v in enumerate(col):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(COMP)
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
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_values(df)
            prev = np.concatenate([[np.nan], close[:-1]])
            with np.errstate(divide="ignore", invalid="ignore"):
                r1 = close / prev - 1.0
            # down day: raw scaled return < 0 when recorded, else the in-window close-to-close return < 0
            down = np.where(~np.isnan(raw), raw < 0,
                            np.where(~np.isnan(r1), r1 < 0, False)).astype(bool)
            active = (~np.isnan(fc)) & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & down & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.90)

    main_name = "slope of excess 2-bar return on forecast (cases in choppy agitated, non-overlapping grid)"
    threshold = "confirm: slope t >= 2 and forecast-weighted mean excess > 0; reject: slope t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": None},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are down days with a long (positive) "
                           "forecast, so the config does not trade the plan's situation (a down day, long)."),
            "reading": "Down day read from the raw scaled return (< 0), or the in-window close-to-close return where it is not recorded.",
        }

    # ---------- 2. criterion ----------
    # coin's mean 2-bar return over all windows (non-overlapping grid, every grid bar)
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for i in range(0, len(close) - H, H):
                a, b = close[i], close[i + H]
                if np.isfinite(a) and np.isfinite(b) and a != 0:
                    rets.append(b / a - 1.0)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    xs, ys = [], []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            trend = df["regime_trend"].astype(str).to_numpy()
            agit = df["regime_agitation"].astype(str).to_numpy()
            for i in range(0, len(close) - H, H):
                f = fc[i]
                if not (np.isfinite(f) and f > 0):
                    continue
                if not (trend[i] == "choppy" and agit[i] == "agitated"):
                    continue
                a, b = close[i], close[i + H]
                if not (np.isfinite(a) and np.isfinite(b) and a != 0):
                    continue
                m = coin_mean.get(coin, np.nan)
                if not np.isfinite(m):
                    continue
                xs.append(float(f))
                ys.append(float(b / a - 1.0 - m))

    n = len(xs)
    x = np.array(xs, dtype=float)
    y = np.array(ys, dtype=float)

    wmean = float(np.sum(x * y) / np.sum(x)) if n > 0 and np.sum(x) > 0 else None
    slope, tval = None, None
    if n >= 3 and np.ptp(x) > 0:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        tval = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    sup_pass = None if wmean is None else bool(wmean > 0)

    if n < MIN_CASES:
        status = "not observable"
        decided = f"The plan's minimum of 30 cases is not reached ({n} cases)."
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t cannot be computed (no spread in the forecast), so neither confirm nor reject is met."
    elif tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the forecast-weighted mean excess return is above 0 (confirm rule)."
    elif tval <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less (reject rule)."
    elif tval >= 2:
        status = "inconclusive"
        decided = "Positive slope with t >= 2 but a forecast-weighted mean excess return of 0 or less (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if tval is None else {"name": "OLS slope t", "value": tval},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "forecast-weighted mean excess 2-bar return > 0",
            "value": wmean,
            "passed": sup_pass,
        },
        "counts": {"cases": int(n)},
        "decided_by": decided,
        "reading": ("The plan's 'fewer than 30 cases' is applied as its minimum count (status not observable); "
                    "cases are grid bars (positions 0, 2, 4, ... of each window) with forecast > 0, regime_trend "
                    "'choppy' and regime_agitation 'agitated', and a close 2 bars later in the same window; the coin's "
                    "mean 2-bar return is taken over every grid bar of all its windows; the slope's t is the OLS slope "
                    "over its standard error."),
    }
