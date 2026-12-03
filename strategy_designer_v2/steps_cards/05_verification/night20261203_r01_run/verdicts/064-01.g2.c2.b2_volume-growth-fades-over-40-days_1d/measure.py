import json
import numpy as np
import pandas as pd
from scipy import stats


COMP = "vol_growth"
H = 40


def _comp_values(df, comp_id, field):
    """Return a float Series of debug_info.components.<comp_id>.<field>, NaN where not recorded."""
    flat = f"debug_info.components.{comp_id}.{field}"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").astype(float)
    out = pd.Series(np.nan, index=df.index, dtype=float)
    if "debug_info.components" not in df.columns:
        return out
    vals = []
    for v in df["debug_info.components"].tolist():
        x = np.nan
        try:
            d = v
            if isinstance(d, str):
                d = json.loads(d)
            if isinstance(d, dict):
                c = d.get(comp_id)
                if isinstance(c, str):
                    c = json.loads(c)
                if isinstance(c, dict) and c.get(field) is not None:
                    x = float(c.get(field))
        except Exception:
            x = np.nan
        vals.append(x)
    return pd.Series(vals, index=df.index, dtype=float)


def _recompute_raw(df):
    """log(mean volume of last 30 bars incl. current / mean volume of the 30 bars before), inside the window."""
    vol = pd.to_numeric(df["volume"], errors="coerce").astype(float).reset_index(drop=True)
    short = vol.rolling(30, min_periods=30).mean()
    prev = vol.shift(30).rolling(30, min_periods=30).mean()
    with np.errstate(divide="ignore", invalid="ignore"):
        r = np.log(short / prev)
    r = r.replace([np.inf, -np.inf], np.nan)
    r.index = df.index
    return r


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp") if "timestamp" in df.columns else df
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float)
            raw = _comp_values(df, COMP, "last_history_value")
            if raw.isna().any():
                rec = _recompute_raw(df)
                raw = raw.where(raw.notna(), rec)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            expected = -np.sign(raw)  # growth -> short, shrinkage -> long
            agree = active & raw.notna() & (expected != 0) & (np.sign(fc) == expected)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of 40-bar excess return (over coin drift) on post_pipeline_value"
    threshold = "slope t >= 2 with supporting check passing confirms; t <= -2 rejects; minimum 30 grid cases"
    reading = ("Sample = bars at positions 0, 40, 80, ... of each window with forecast != 0 and a close 40 bars later "
               "in the same window, regressor = vol_growth post_pipeline_value (forecast where missing), drift = the coin's "
               "mean 40-bar return on the same non-overlapping grid over all its windows, slope t = slope / OLS standard error.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active, "grid cases": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short when 30-bar volume grew / long when "
                           "it shrank, as the Fidelity's situation and outcome require"
                           if n_active > 0 else "The record has no bar with a non-zero forecast."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    # coin drift: mean 40-bar return on the non-overlapping grid over all windows
    rows = []
    drift = {}
    for coin, wins in bars.items():
        all_rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp") if "timestamp" in df.columns else df
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float).values
            post = _comp_values(df, COMP, "post_pipeline_value").values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                f = fc[i]
                if np.isfinite(f) and f != 0:
                    x = post[i] if np.isfinite(post[i]) else f
                    rows.append((coin, r, float(x)))
        drift[coin] = float(np.mean(all_rets)) if all_rets else np.nan

    ex, xs = [], []
    for coin, r, x in rows:
        d = drift.get(coin, np.nan)
        if np.isfinite(d) and np.isfinite(r) and np.isfinite(x):
            ex.append(r - d)
            xs.append(x)
    ex = np.asarray(ex, dtype=float)
    xs = np.asarray(xs, dtype=float)
    n_cases = int(len(ex))

    slope = None
    t = None
    if n_cases >= 3 and np.ptp(xs) > 0:
        lr = stats.linregress(xs, ex)
        slope = float(lr.slope)
        t = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    pos = ex[xs > 0]
    neg = ex[xs < 0]
    if len(pos) > 0 and len(neg) > 0:
        diff = float(pos.mean() - neg.mean())
        sup_pass = bool(diff > 0)
    else:
        diff = None
        sup_pass = False

    counts = {"grid cases": n_cases, "positive-forecast cases": int(len(pos)),
              "negative-forecast cases": int(len(neg))}

    if n_cases < 30:
        status = "not observable"
        decided = f"Only {n_cases} grid cases in the regime, below the plan's minimum of 30."
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more, the positive-minus-negative excess difference is above 0, with at least 30 cases."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less, with at least 30 cases."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check fails (difference not above 0)."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": ({"name": "OLS slope t", "value": t} if t is not None else None),
                         "threshold": threshold},
        "supporting_check": {"name": "mean excess return, positive minus negative forecast cases",
                             "value": diff, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
