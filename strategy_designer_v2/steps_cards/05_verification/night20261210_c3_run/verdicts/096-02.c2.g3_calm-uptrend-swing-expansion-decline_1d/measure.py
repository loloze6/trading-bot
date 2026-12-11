import json
import numpy as np
import pandas as pd
from scipy import stats

H = 15
COMP = "swing_expansion"


def _raw_component(df):
    """Raw component value from the record, else recomputed from prices inside the window."""
    n = len(df)
    raw = pd.Series(np.nan, index=df.index, dtype=float)
    flat = f"debug_info.components.{COMP}.last_history_value"
    if flat in df.columns:
        raw = pd.to_numeric(df[flat], errors="coerce")
    elif "debug_info.components" in df.columns:
        vals = []
        for cell in df["debug_info.components"].tolist():
            v = np.nan
            c = cell
            if isinstance(c, str):
                try:
                    c = json.loads(c)
                except Exception:
                    c = None
            if isinstance(c, dict):
                comp = c.get(COMP)
                if isinstance(comp, str):
                    try:
                        comp = json.loads(comp)
                    except Exception:
                        comp = None
                if isinstance(comp, dict):
                    try:
                        v = float(comp.get("last_history_value"))
                    except Exception:
                        v = np.nan
            vals.append(v)
        raw = pd.Series(vals, index=df.index, dtype=float)
    # recompute where not recorded (within the window only)
    rel = (df["high"].astype(float) - df["low"].astype(float)) / df["close"].astype(float)
    rec = rel.rolling(10, min_periods=10).mean() / rel.rolling(90, min_periods=90).mean() - 1.0
    raw = raw.where(raw.notna(), rec)
    return raw


def measure(bars):
    # ---------- 1. situation check ----------
    active_total = 0
    active_agree = 0
    for coin in sorted(bars):
        for w in sorted(bars[coin]):
            df = bars[coin][w].reset_index(drop=True)
            if len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _raw_component(df)
            act = fc.notna() & (fc != 0)
            active_total += int(act.sum())
            agree = act & (raw > 0) & (fc < 0)
            active_agree += int(agree.sum())
    agreement = float(active_agree / active_total) if active_total > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "t of the slope of 15-day excess return on the forecast's size (-forecast), rising calm 15-bar grid"
    threshold = "confirm: slope negative with t <= -2 and supporting check passes; reject: slope positive with t >= +2"
    sup_name = "mean 15-day excess return on grid bars with forecast <= -2 is below 0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": active_total},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are short bars where the 10/90-day "
                           "mean relative range ratio minus 1 is above 0 (agreement "
                           f"{agreement if agreement is not None else 'n/a'}); no active bars" if agreement is None else
                           "Fewer than 90 % of the bars with a non-zero forecast are short bars where the 10/90-day "
                           f"mean relative range ratio minus 1 is above 0 (agreement {agreement:.3f})."),
            "reading": "The situation check compares active bars with raw expansion > 0 and a negative forecast; the regime is left to the regime columns.",
        }

    # ---------- 2. criterion ----------
    xs, ys = [], []
    for coin in sorted(bars):
        grid_rows = []
        coin_rets = []
        for w in sorted(bars[coin]):
            df = bars[coin][w].reset_index(drop=True)
            n = len(df)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                tr = str(df.at[i, "regime_trend"])
                ag = str(df.at[i, "regime_agitation"])
                if tr == "rising" and ag == "calm" and np.isfinite(fc[i]):
                    grid_rows.append((r, fc[i]))
        if not coin_rets:
            continue
        mu = float(np.mean(coin_rets))
        for r, f in grid_rows:
            ys.append(r - mu)
            xs.append(-f)

    xs = np.asarray(xs, dtype=float)
    ys = np.asarray(ys, dtype=float)
    n_grid = int(len(xs))
    strong = xs >= 2.0  # forecast <= -2
    n_strong = int(strong.sum())

    slope = None
    t = None
    if n_grid >= 3 and np.ptp(xs) > 0:
        lr = stats.linregress(xs, ys)
        slope = float(lr.slope)
        t = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    sup_val = float(np.mean(ys[strong])) if n_strong > 0 else None
    sup_pass = bool(sup_val < 0) if sup_val is not None else None

    counts = {"rising calm grid bars": n_grid, "grid cases with forecast <= -2": n_strong}

    if n_grid < 100 or n_strong < 30:
        status = "not observable"
        miss = []
        if n_grid < 100:
            miss.append(f"rising calm grid bars {n_grid} < 100")
        if n_strong < 30:
            miss.append(f"grid cases with forecast <= -2 {n_strong} < 30")
        decided = "Minimum count not reached: " + "; ".join(miss) + "."
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in the forecast's size), so the result is inconclusive."
    elif slope < 0 and t <= -2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope is negative with t <= -2 and the mean excess return on forecast <= -2 grid bars is below 0: confirm."
        else:
            status = "inconclusive"
            decided = "t <= -2 but the supporting check fails (mean excess return on forecast <= -2 grid bars not below 0): inconclusive."
    elif slope > 0 and t >= 2:
        status = "rejected"
        decided = "The slope is positive with t >= +2: reject."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and +2: inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "OLS slope t", "value": t} if t is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {"name": sup_name, "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": ("Pooled OLS over all coins of the rising calm grid bars (grid at positions 0, 15, 30... of each window, "
                    "forward return inside the window), with each coin's mean 15-day return taken over its full grid of all "
                    "windows; the plan's minimum counts are read as 'not observable' when unmet; the situation check uses the "
                    "recorded raw value (recomputed from in-window prices where not recorded) > 0 with a negative forecast."),
    }
