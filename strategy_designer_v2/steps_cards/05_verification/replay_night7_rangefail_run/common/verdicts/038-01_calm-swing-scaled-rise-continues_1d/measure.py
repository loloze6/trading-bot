import json
import ast
import numpy as np
import pandas as pd
from scipy import stats


def _parse_components(val):
    if val is None:
        return None
    if isinstance(val, float) and np.isnan(val):
        return None
    if isinstance(val, dict):
        return val
    if isinstance(val, str):
        s = val.strip()
        if not s:
            return None
        try:
            return json.loads(s)
        except Exception:
            try:
                return ast.literal_eval(s)
            except Exception:
                return None
    return None


def _raw_values(df, comp_id="scaled_rise"):
    """Raw component value (last_history_value) per bar, NaN where not recorded."""
    flat = f"debug_info.components.{comp_id}.last_history_value"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
    out = np.full(len(df), np.nan)
    if "debug_info.components" in df.columns:
        for i, v in enumerate(df["debug_info.components"].to_numpy()):
            d = _parse_components(v)
            if not isinstance(d, dict):
                continue
            c = d.get(comp_id)
            if isinstance(c, dict):
                x = c.get("last_history_value")
                try:
                    out[i] = float(x) if x is not None else np.nan
                except Exception:
                    pass
    return out


def measure(bars):
    H = 5
    COMP = "scaled_rise"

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
            raw = _raw_values(df, COMP)
            # fallback sign of the component from prices: the 5-day return (std > 0 keeps the sign)
            ret5 = np.full(len(df), np.nan)
            if len(df) > H:
                ret5[H:] = close[H:] / close[:-H] - 1.0
            for i in range(len(df)):
                if not np.isfinite(fc[i]) or fc[i] == 0:
                    continue
                n_active += 1
                r = raw[i] if np.isfinite(raw[i]) else ret5[i]
                situation = np.isfinite(r) and r > 0
                if situation and fc[i] > 0:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    main_name = "slope t of 5-bar excess return on forecast (grid bars with forecast > 0)"
    threshold = "confirm if slope t >= 2 and mean excess return > 0; reject if slope t <= -2; else inconclusive; at least 100 grid cases with forecast > 0"
    reading = ("Situation = raw scaled_rise value > 0 (a 5-day rise) with forecast > 0 (long), falling back to the in-window 5-day "
               "price return sign where the raw value is not recorded; the coin's mean 5-bar return is the mean of its non-overlapping "
               "grid returns (positions 0,5,10,... of each window) over all its windows; the grid is not filtered by regime beyond "
               "forecast > 0; 'cases on the same date pooled' is read as a date-clustered standard error of the OLS slope "
               "(per-date sums of centred-forecast x residual, with G/(G-1) correction); the plan's 'fewer than 100 grid cases' "
               "minimum is reported as not observable.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"grid cases with forecast > 0": None, "active bars": int(n_active)},
            "decided_by": (f"Only {agreement:.1%} of the {n_active} active bars are bars after a 5-day rise with a long forecast, "
                           "below the 90 % the plan's situation (rises only, long) requires."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    xs, ys, dates = [], [], []
    for coin, wins in bars.items():
        # coin's mean 5-bar return over all windows (non-overlapping grid)
        all_rets = []
        per_window = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                per_window.append((fc[i], r, ts.iloc[i].floor("D")))
        if not all_rets:
            continue
        mu = float(np.mean(all_rets))
        for f, r, d in per_window:
            if np.isfinite(f) and f > 0:
                xs.append(float(f))
                ys.append(r - mu)
                dates.append(d)

    n_cases = len(xs)
    n_dates = len(set(dates))
    counts = {"grid cases with forecast > 0": int(n_cases), "dates of those cases": int(n_dates)}

    if n_cases < 100:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "mean 5-bar excess return on grid bars > 0",
                                 "value": float(np.mean(ys)) if n_cases > 0 else None, "passed": None},
            "counts": counts,
            "decided_by": f"Only {n_cases} grid cases with forecast > 0, fewer than the plan's minimum of 100.",
            "reading": reading,
        }

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    d = pd.Series(dates)
    xc = x - x.mean()
    sxx = float(np.sum(xc ** 2))
    mean_excess = float(np.mean(y))
    slope = None
    t_slope = None
    if sxx > 0:
        slope = float(np.sum(xc * (y - y.mean())) / sxx)
        intercept = y.mean() - slope * x.mean()
        resid = y - intercept - slope * x
        score = pd.Series(xc * resid).groupby(d.values).sum().to_numpy()
        G = len(score)
        if G > 1:
            var = (G / (G - 1)) * float(np.sum(score ** 2)) / (sxx ** 2)
            if var > 0:
                t_slope = slope / np.sqrt(var)

    sup_pass = bool(mean_excess > 0)

    if t_slope is None or not np.isfinite(t_slope):
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in the forecast or a single date), so the result is inconclusive."
    elif t_slope >= 2 and sup_pass:
        status = "confirmed"
        decided = f"Slope t = {t_slope:.2f} >= 2 and mean excess return {mean_excess:.4%} > 0 over {n_cases} cases: confirm rule met."
    elif t_slope <= -2:
        status = "rejected"
        decided = f"Slope t = {t_slope:.2f} <= -2 over {n_cases} cases: reject rule met."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = f"Slope t = {t_slope:.2f} >= 2 but mean excess return {mean_excess:.4%} is not positive: inconclusive by the plan's rule."
    else:
        status = "inconclusive"
        decided = f"Slope t = {t_slope:.2f} lies between -2 and 2: inconclusive by the plan's rule."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {"name": main_name,
                         "value": slope,
                         "statistic": None if t_slope is None else {"name": "OLS slope t, date-clustered", "value": float(t_slope)},
                         "threshold": threshold},
        "supporting_check": {"name": "mean 5-bar excess return on grid bars > 0", "value": mean_excess, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
