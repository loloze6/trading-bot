import json
import ast
import numpy as np
import pandas as pd
from scipy import stats


COMP = "slip"
H = 20
START = 5
SPAN = H - START  # 15
MIN_CASES = 40


def _parse_components(val):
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


def _component_series(df, field):
    flat = f"debug_info.components.{COMP}.{field}"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").reset_index(drop=True)
    out = np.full(len(df), np.nan)
    if "debug_info.components" in df.columns:
        vals = df["debug_info.components"].tolist()
        for i, v in enumerate(vals):
            d = _parse_components(v)
            if not isinstance(d, dict):
                continue
            c = d.get(COMP)
            if isinstance(c, str):
                c = _parse_components(c)
            if isinstance(c, dict) and field in c:
                try:
                    x = c[field]
                    out[i] = float(x) if x is not None else np.nan
                except Exception:
                    pass
    return pd.Series(out)


def _raw_from_prices(close):
    # distance of the close below its 20-day highest close (bar t included),
    # as a fraction of the high, divided by the std of the last 30 daily returns
    high = close.rolling(20, min_periods=20).max()
    ret = close.pct_change()
    sd = ret.rolling(30, min_periods=30).std()
    dist = close / high - 1.0
    raw = dist / sd
    raw[(sd == 0)] = np.nan
    return raw


def _post_from_raw(raw):
    # standardise(window 60, min_periods 20): value*10 / mean|last 60 raw values, t left out|, cap +-20; then clip max 0
    vals = raw.to_numpy(dtype=float)
    out = np.full(len(vals), np.nan)
    for t in range(len(vals)):
        if np.isnan(vals[t]):
            continue
        past = vals[max(0, t - 60):t]
        past = past[~np.isnan(past)]
        if len(past) < 20:
            out[t] = 0.0
            continue
        m = np.mean(np.abs(past))
        if m == 0:
            out[t] = 0.0
            continue
        v = np.clip(vals[t] * 10.0 / m, -20.0, 20.0)
        out[t] = min(v, 0.0)
    return pd.Series(out)


def measure(bars):
    reading = ("Situation for the check = raw slip (last_history_value, or its sign recomputed from in-window closes "
               "where missing) strictly below 0 with a negative forecast, regime left to the record's columns; "
               "the coin's mean 15-day return is taken on a non-overlapping 15-bar grid over all its windows; "
               "cases are rising+calm bars at positions 0,20,40,... of each window with close[t+20] inside the window; "
               "a missing post_pipeline_value is rebuilt from in-window prices; thirds are the n//3 lowest and n//3 "
               "highest forecasts by stable sort; the plan's 'fewer than 40 grid cases' is applied as a minimum count "
               "(not observable).")

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).reset_index(drop=True)
            raw = _component_series(d, "last_history_value")
            post = _component_series(d, "post_pipeline_value")
            raw_px = _raw_from_prices(close)
            prepared[(coin, w)] = (d, close, fc, raw, post, raw_px)

            raw_use = raw.copy()
            miss = raw_use.isna()
            raw_use[miss] = raw_px[miss]
            active = fc != 0
            n_active += int(active.sum())
            agree = active & (raw_use < 0) & (fc < 0)
            n_agree += int(agree.sum())

    if n_active == 0:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": 0},
            "decided_by": "The forecast is never active, so the config never takes the short the plan's situation calls for.",
            "reading": reading,
        }
    agreement = n_agree / n_active
    if agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": (f"Only {agreement:.1%} of active bars are bars where the close is below its 20-day high "
                           "with a short forecast, under the 90% the plan's situation requires."),
            "reading": reading,
        }

    # ---------- coin mean 15-day return over all windows ----------
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w in wins:
            if (coin, w) not in prepared:
                continue
            close = prepared[(coin, w)][1].to_numpy(dtype=float)
            for t in range(0, len(close) - SPAN, SPAN):
                a, b = close[t], close[t + SPAN]
                if np.isfinite(a) and np.isfinite(b) and a > 0:
                    rets.append(b / a - 1.0)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------- cases ----------
    xs, ys = [], []
    for (coin, w), (d, close, fc, raw, post, raw_px) in prepared.items():
        cm = coin_mean.get(coin, np.nan)
        if not np.isfinite(cm):
            continue
        trend = d["regime_trend"].astype(str).reset_index(drop=True)
        agit = d["regime_agitation"].astype(str).reset_index(drop=True)
        post_px = None
        c = close.to_numpy(dtype=float)
        for t in range(0, len(d), H):
            if t + H >= len(d):
                break
            if trend.iloc[t] != "rising" or agit.iloc[t] != "calm":
                continue
            f = post.iloc[t]
            if not np.isfinite(f):
                if post_px is None:
                    post_px = _post_from_raw(raw_px)
                f = post_px.iloc[t]
            if not np.isfinite(f):
                continue
            a, b = c[t + START], c[t + H]
            if not (np.isfinite(a) and np.isfinite(b) and a > 0):
                continue
            xs.append(float(f))
            ys.append(float(b / a - 1.0 - cm))

    n = len(xs)
    counts = {"grid cases": int(n)}
    main_name = "OLS slope of excess day-5-to-day-20 return on the slip forecast"
    threshold = "slope > 0 with t >= 2 confirms (with check); slope < 0 with t <= -2 rejects; |t| < 2 inconclusive"
    sup_name = "mean excess return, deepest third minus shallowest third of slips"

    if n < MIN_CASES:
        return {
            "status": "not observable",
            "situation_check": {"agreement": float(agreement), "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": sup_name, "value": None, "passed": None},
            "counts": counts,
            "decided_by": f"Only {n} grid cases, fewer than the plan's minimum of 40.",
            "reading": reading,
        }

    x = np.array(xs)
    y = np.array(ys)
    if np.all(x == x[0]):
        slope, tval = None, None
    else:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        tval = float(lr.slope / lr.stderr) if lr.stderr > 0 else (np.inf if lr.slope > 0 else -np.inf)

    order = np.argsort(x, kind="mergesort")
    k = n // 3
    deep = y[order[:k]]
    shallow = y[order[n - k:]]
    diff = float(np.mean(deep) - np.mean(shallow)) if k > 0 else None
    sup_pass = (diff is not None) and (diff < 0)

    if slope is None:
        status = "inconclusive"
        decided = "The forecast does not vary across cases, so no slope can be estimated; inconclusive."
    elif slope > 0 and tval >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "Slope positive with t >= 2 and deepest-minus-shallowest difference below 0: confirm rule met."
        else:
            status = "inconclusive"
            decided = "Slope positive with t >= 2 but the deepest-minus-shallowest difference is not below 0: inconclusive."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "Slope negative with t <= -2: deeper slips followed by better weeks, reject rule met."
    else:
        status = "inconclusive"
        decided = "Slope with |t| < 2: inconclusive rule met."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": {"name": "OLS slope t", "value": float(tval)} if tval is not None else None,
            "threshold": threshold,
        },
        "supporting_check": {"name": sup_name, "value": diff, "passed": bool(sup_pass)},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
