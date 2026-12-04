import json
import numpy as np
import pandas as pd
from scipy import stats

H = 10
COMP = "lower_wick"
MIN_CASES = 100


def _parse_comp(cell, key):
    if cell is None:
        return np.nan
    if isinstance(cell, float) and np.isnan(cell):
        return np.nan
    d = cell
    if isinstance(d, str):
        try:
            d = json.loads(d)
        except Exception:
            return np.nan
    if not isinstance(d, dict):
        return np.nan
    c = d.get(COMP)
    if isinstance(c, str):
        try:
            c = json.loads(c)
        except Exception:
            return np.nan
    if not isinstance(c, dict):
        return np.nan
    v = c.get(key)
    try:
        return float(v) if v is not None else np.nan
    except Exception:
        return np.nan


def _component(df, key):
    flat = "debug_info.components.%s.%s" % (COMP, key)
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").reset_index(drop=True)
    if "debug_info.components" in df.columns:
        return pd.Series([_parse_comp(x, key) for x in df["debug_info.components"]], dtype=float)
    return pd.Series(np.nan, index=range(len(df)), dtype=float)


def _prepare(df):
    df = df.reset_index(drop=True)
    o = pd.to_numeric(df["open"], errors="coerce")
    h = pd.to_numeric(df["high"], errors="coerce")
    l = pd.to_numeric(df["low"], errors="coerce")
    c = pd.to_numeric(df["close"], errors="coerce")
    # raw value recomputed from prices (inside the window only)
    shadow = np.minimum(o, c) - l
    rng = (h - l).rolling(20, min_periods=20).mean()
    raw_px = shadow / rng.replace(0, np.nan)
    raw_rec = _component(df, "last_history_value")
    raw = raw_rec.where(raw_rec.notna(), raw_px)
    # post-pipeline value rebuilt where not recorded: standardise(60, min 20, bar t left out), clip min 0
    denom = raw.abs().shift(1).rolling(60, min_periods=20).mean()
    std = raw * 10.0 / denom
    std = std.where(denom != 0, 0.0).clip(-20, 20).clip(lower=0.0)
    post_rec = _component(df, "post_pipeline_value")
    post = post_rec.where(post_rec.notna(), std)
    fc = pd.to_numeric(df["forecast"], errors="coerce")
    fwd = c.shift(-H) / c - 1.0
    in_reg = (df["regime_trend"].astype(str) == "rising") & (df["regime_agitation"].astype(str) == "agitated")
    return pd.DataFrame({"raw": raw, "post": post, "fc": fc, "fwd": fwd, "in_reg": in_reg.values})


def measure(bars):
    reading = ("Situation bars are bars whose recorded raw lower_wick (recomputed from prices where not recorded) is above 0, "
               "on the long side; in-regime means regime_trend 'rising' and regime_agitation 'agitated'; grid cases need a "
               "10-bar return inside the window and a lower_wick post_pipeline_value (rebuilt from the raw values where not "
               "recorded); the coin's mean 10-bar return is the mean over its non-overlapping grid of all windows; the top "
               "third is the floor(n/3) cases with the largest lower_wick values.")

    prepared = {}
    n_active = 0
    n_agree = 0
    for coin in sorted(bars.keys()):
        for w in sorted(bars[coin].keys()):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            p = _prepare(df)
            prepared[(coin, w)] = p
            act = p["fc"].notna() & (p["fc"] != 0)
            n_active += int(act.sum())
            ok = act & (p["fc"] > 0) & (p["raw"] > 0)
            n_agree += int(ok.sum())

    main_name = "t of the slope of 10-bar excess return on lower_wick post_pipeline_value (pooled OLS)"
    thr = "slope t >= 2 with positive supporting check confirms; t <= -2 rejects; at least 100 in-regime grid cases"
    sup_name = "mean excess 10-bar return of top third by lower_wick minus mean of all in-regime cases"

    if n_active == 0:
        return {"status": "mismatch",
                "situation_check": {"agreement": None, "passed": False},
                "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
                "supporting_check": None,
                "counts": {"in-regime grid cases": 0},
                "decided_by": "The forecast is never non-zero, so the config never takes the long position on the lower-shadow situation the plan keeps.",
                "reading": reading}

    agreement = n_agree / n_active
    if agreement < 0.9:
        return {"status": "mismatch",
                "situation_check": {"agreement": float(agreement), "passed": False},
                "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
                "supporting_check": None,
                "counts": {"active bars": int(n_active)},
                "decided_by": "Fewer than 90 % of the bars with a non-zero forecast are long bars with a positive lower shadow, as the plan's situation requires.",
                "reading": reading}

    # coin's mean 10-bar return over all its windows (non-overlapping grid)
    coin_rets = {}
    for (coin, w), p in prepared.items():
        g = p.iloc[::H]
        coin_rets.setdefault(coin, []).extend(g["fwd"].dropna().tolist())
    coin_mean = {k: (float(np.mean(v)) if len(v) else np.nan) for k, v in coin_rets.items()}

    xs, ys = [], []
    for (coin, w), p in prepared.items():
        g = p.iloc[::H]
        g = g[g["in_reg"] & g["fwd"].notna() & g["post"].notna()]
        if np.isnan(coin_mean.get(coin, np.nan)):
            continue
        xs.extend(g["post"].tolist())
        ys.extend((g["fwd"] - coin_mean[coin]).tolist())
    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n = int(len(x))

    slope = None
    t = None
    if n >= 3 and np.std(x) > 0:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        t = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    sup_val = None
    if n >= 3:
        k = n // 3
        order = np.argsort(-x, kind="mergesort")
        if k > 0:
            sup_val = float(np.mean(y[order[:k]]) - np.mean(y))
    sup_pass = (sup_val is not None) and (sup_val > 0)

    counts = {"in-regime grid cases": n}
    main = {"name": main_name,
            "value": t,
            "statistic": {"name": "OLS slope t", "value": t} if t is not None else None,
            "threshold": thr}
    sup = {"name": sup_name, "value": sup_val, "passed": bool(sup_pass) if sup_val is not None else None}

    if n < MIN_CASES:
        status = "not observable"
        decided = "Fewer than 100 in-regime grid cases (%d), the plan's minimum count." % n
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in lower_wick values), so neither confirm nor reject is met."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the supporting check is positive, with at least 100 cases."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less, with at least 100 cases."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check fails."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {"status": status,
            "situation_check": {"agreement": float(agreement), "passed": True},
            "main_measure": main,
            "supporting_check": sup,
            "counts": counts,
            "decided_by": decided,
            "reading": reading}
