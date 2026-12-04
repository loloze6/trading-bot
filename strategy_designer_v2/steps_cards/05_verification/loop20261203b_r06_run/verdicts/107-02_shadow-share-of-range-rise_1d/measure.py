import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    COMP = "lower_wick_share"
    H = 3
    MIN_CASES = 100

    def _to_dict(x):
        if isinstance(x, dict):
            return x
        if isinstance(x, str):
            try:
                d = json.loads(x)
                return d if isinstance(d, dict) else None
            except Exception:
                return None
        return None

    def _raw_component(df):
        # The recorded raw value of the component, where it is recorded
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, x in enumerate(df["debug_info.components"].to_numpy()):
                d = _to_dict(x)
                if d is None:
                    continue
                c = _to_dict(d.get(COMP)) if COMP in d else None
                if c is None:
                    continue
                v = c.get("last_history_value")
                try:
                    out[i] = float(v)
                except (TypeError, ValueError):
                    pass
        return out

    def _price_share(df):
        o = pd.to_numeric(df["open"], errors="coerce").to_numpy(dtype=float)
        c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
        h = pd.to_numeric(df["high"], errors="coerce").to_numpy(dtype=float)
        l = pd.to_numeric(df["low"], errors="coerce").to_numpy(dtype=float)
        rng = h - l
        with np.errstate(divide="ignore", invalid="ignore"):
            s = (np.minimum(o, c) - l) / rng
        s = np.where(rng > 0, s, 0.0)
        return s

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_component(df)
            share = np.where(np.isfinite(raw), raw, _price_share(df))
            active = np.isfinite(fc) & (fc != 0)
            situation = np.isfinite(share) & (share > 1e-12)
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "t of the slope of excess 3-bar return on forecast, regime grid cases"
    threshold = "confirm if slope t >= 2 (with top-minus-bottom third > 0); reject if slope t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None,
                             "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars on a day with "
                           "a lower shadow (share > 0), as the plan's situation and long side require."),
            "reading": "The situation is a day whose lower-shadow share of range is above 0, on the long side.",
        }

    # ---------- 2. Criterion ----------
    # Coin's mean 3-bar return over all windows (holding), on the non-overlapping grid
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for i in range(0, len(c) - H, H):
                r = c[i + H] / c[i] - 1.0
                if np.isfinite(r):
                    rets.append(r)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    xs, ys = [], []
    for coin, wins in bars.items():
        mu = coin_mean.get(coin, np.nan)
        if not np.isfinite(mu):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            tr = df["regime_trend"].astype(str).to_numpy()
            ag = df["regime_agitation"].astype(str).to_numpy()
            for i in range(0, len(df), H):
                if i + H >= len(df):
                    continue
                if not (tr[i] == "rising" and ag[i] == "agitated"):
                    continue
                if not np.isfinite(fc[i]):
                    continue
                r = c[i + H] / c[i] - 1.0
                if not np.isfinite(r):
                    continue
                xs.append(fc[i])
                ys.append(r - mu)

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n = int(len(x))
    counts = {"grid cases in the regime, across all coins": n}

    slope = None
    t_slope = None
    if n >= 3 and np.ptp(x) > 0:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        if lr.stderr is not None and np.isfinite(lr.stderr) and lr.stderr > 0:
            t_slope = float(lr.slope / lr.stderr)

    diff = None
    if n >= 3:
        order = np.argsort(x, kind="mergesort")
        parts = np.array_split(order, 3)
        if len(parts[0]) > 0 and len(parts[2]) > 0:
            diff = float(np.mean(y[parts[2]]) - np.mean(y[parts[0]]))
    sup_passed = None if diff is None else bool(diff > 0)

    reading = ("Cases are grid bars (positions 0, 3, 6, ... of each window) with rising trend and agitated "
               "agitation, a non-missing forecast (zero included) and a full 3-bar forward return in the window; "
               "thirds are cut by a stable sort on forecast into three near-equal groups by count; the situation "
               "is a lower-shadow share above 0 on the long side; the plan's minimum of 100 cases, when unmet, "
               "is reported as not observable.")

    main = {"name": main_name,
            "value": t_slope,
            "statistic": None if t_slope is None else {"name": "OLS slope t", "value": t_slope},
            "threshold": threshold}
    sup = {"name": "top-third minus bottom-third mean excess 3-bar return", "value": diff,
           "passed": sup_passed}
    sc = {"agreement": None if agreement is None else float(agreement), "passed": True}

    if n < MIN_CASES:
        return {"status": "not observable", "situation_check": sc, "main_measure": main,
                "supporting_check": sup, "counts": counts,
                "decided_by": "Fewer than the plan's required 100 grid cases in the regime across all coins.",
                "reading": reading}

    if t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in the forecast), so no rule is met."
    elif t_slope >= 2 and sup_passed:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the top-third minus bottom-third difference is above 0."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the top-minus-bottom difference is at or below 0."
    elif t_slope <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: a larger shadow share brings a smaller rise."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {"status": status, "situation_check": sc, "main_measure": main,
            "supporting_check": sup, "counts": counts, "decided_by": decided, "reading": reading}
