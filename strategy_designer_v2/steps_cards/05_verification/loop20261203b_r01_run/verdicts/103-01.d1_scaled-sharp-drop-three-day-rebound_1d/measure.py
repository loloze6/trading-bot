import json
import numpy as np
import pandas as pd
from scipy import stats


def _component_raw(df, comp_id="scaled_fall"):
    """Raw value (last_history_value) of the component, NaN where not recorded."""
    flat = f"debug_info.components.{comp_id}.last_history_value"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce")
    out = pd.Series(np.nan, index=df.index, dtype=float)
    if "debug_info.components" not in df.columns:
        return out
    vals = []
    for v in df["debug_info.components"].values:
        x = np.nan
        try:
            d = v
            if isinstance(d, str):
                d = json.loads(d)
            if isinstance(d, dict):
                c = d.get(comp_id)
                if isinstance(c, str):
                    c = json.loads(c)
                if isinstance(c, dict) and c.get("last_history_value") is not None:
                    x = float(c.get("last_history_value"))
        except Exception:
            x = np.nan
        vals.append(x)
    return pd.Series(vals, index=df.index, dtype=float)


def _recompute_raw(df):
    """MeanAbsScaledReturn(period 1, window 20), inside the window only."""
    close = pd.to_numeric(df["close"], errors="coerce")
    r = close.pct_change()
    base = r.abs().rolling(20, min_periods=20).mean()
    with np.errstate(divide="ignore", invalid="ignore"):
        raw = r / base
    raw[~np.isfinite(raw)] = np.nan
    return raw


def measure(bars):
    H = 3
    # ---------------- 1. situation check ----------------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _component_raw(df)
            rec = _recompute_raw(df)
            raw = raw.where(raw.notna(), rec)
            # fallback on the sign of the day's return when the scaled value cannot be built
            close = pd.to_numeric(df["close"], errors="coerce")
            day_ret = close.pct_change()
            fall = (raw < 0) | (raw.isna() & (day_ret < 0))
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & fall & (fc > 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "t of the OLS slope of excess 3-day return on forecast, pooled, regime grid bars"
    threshold = "t >= 2 confirms (with the check), t <= -2 rejects, otherwise inconclusive"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement) if agreement is not None else None,
                                "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars on a one-day "
                           "fall (negative scaled return), as the plan's situation requires"
                           if n_active > 0 else "The record has no bar with a non-zero forecast."),
            "reading": "The situation is a negative raw scaled one-day return with a positive forecast; the regime is not part of this check.",
        }

    # ---------------- 2. criterion ----------------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            tr = df["regime_trend"].astype(str).str.strip().str.lower().values
            ag = df["regime_agitation"].astype(str).str.strip().str.lower().values
            n = len(df)
            for t in range(0, n - H, H):
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                ret = c1 / c0 - 1.0
                coin_rets.append(ret)
                coin_rows.append((ret, fc[t], tr[t] == "choppy" and ag[t] == "agitated"))
        if not coin_rets:
            continue
        mu = float(np.mean(coin_rets))
        for ret, f, inreg in coin_rows:
            if inreg and np.isfinite(f):
                rows.append((ret - mu, float(f)))

    data = pd.DataFrame(rows, columns=["excess", "forecast"])
    n_grid = int(len(data))
    pos = data[data["forecast"] > 0].sort_values("forecast", ascending=False, kind="mergesort")
    n_pos = int(len(pos))
    n_top = int(n_pos // 4)

    slope = None
    t_slope = None
    if n_grid >= 3 and data["forecast"].nunique() > 1:
        lr = stats.linregress(data["forecast"].values, data["excess"].values)
        slope = float(lr.slope)
        if lr.stderr is not None and np.isfinite(lr.stderr) and lr.stderr > 0:
            t_slope = float(lr.slope / lr.stderr)

    top_mean = rest_mean = diff = None
    check_passed = None
    if n_top > 0 and n_pos - n_top > 0:
        top_mean = float(pos["excess"].iloc[:n_top].mean())
        rest_mean = float(pos["excess"].iloc[n_top:].mean())
        diff = top_mean - rest_mean
        check_passed = bool(top_mean > rest_mean)

    counts = {
        "grid bars in the regime": n_grid,
        "grid bars in the regime with forecast above 0": n_pos,
        "top quarter": n_top,
    }

    main = {
        "name": main_name,
        "value": t_slope,
        "statistic": ({"name": "OLS slope t", "value": t_slope} if t_slope is not None else None),
        "threshold": threshold,
    }
    support = {"name": "mean excess 3-day return, top quarter minus other three quarters (forecast > 0)",
               "value": diff, "passed": check_passed}

    if n_pos < 100:
        status = "not observable"
        decided = f"Only {n_pos} grid bars in the regime with forecast above 0, fewer than the plan's minimum of 100."
    elif n_top < 25:
        status = "not observable"
        decided = f"Only {n_top} bars in the top quarter, fewer than the plan's minimum of 25."
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_slope >= 2 and check_passed:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the top quarter's mean excess return is above the other three quarters'."
    elif t_slope <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": ("The coin's mean 3-day return is taken over the full non-overlapping grid of all its windows; "
                    "the regression is on every in-regime grid bar, zero forecasts included; the top quarter is the "
                    "floor(n/4) highest-forecast bars among the in-regime grid bars with forecast above 0; and the plan's "
                    "'fewer cases' rule is reported as not observable."),
    }
