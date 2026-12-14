import json
import numpy as np
import pandas as pd
from scipy import stats

COMP_ID = "regime_age"
H = 5


def _parse_obj(v):
    if isinstance(v, dict):
        return v
    if isinstance(v, str):
        try:
            o = json.loads(v)
            return o if isinstance(o, dict) else None
        except Exception:
            return None
    return None


def _raw_values(df):
    """Raw value (last_history_value) of the strategy component, NaN where not recorded."""
    flat = "debug_info.components.%s.last_history_value" % COMP_ID
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").astype(float).values
    out = np.full(len(df), np.nan)
    if "debug_info.components" in df.columns:
        col = df["debug_info.components"].values
        for i, v in enumerate(col):
            d = _parse_obj(v)
            if not d:
                continue
            c = d.get(COMP_ID)
            if isinstance(c, str):
                c = _parse_obj(c)
            if isinstance(c, dict) and "last_history_value" in c:
                try:
                    x = c["last_history_value"]
                    out[i] = float(x) if x is not None else np.nan
                except Exception:
                    pass
    return out


def measure(bars):
    reading = ("Situation bars are those where the component's raw value (days in the falling agitated stretch minus 19) is "
               "recorded and >= 1, on the long side; cases are grid bars (positions 0,5,10,... per window) with "
               "regime_trend 'falling', regime_agitation 'agitated', forecast > 0, a 5-bar return inside the window and a "
               "recorded raw value; the coin's mean 5-day return uses the same grid over all its bars and windows; the slope's t "
               "is the OLS t of excess return on raw value; the upper half is cases with raw value strictly above the pooled median; "
               "fewer than 100 cases gives 'not observable'.")

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).astype(float).values
            close = pd.to_numeric(df["close"], errors="coerce").astype(float).values
            raw = _raw_values(df)
            rt = df["regime_trend"].astype(str).values if "regime_trend" in df.columns else np.array([""] * len(df))
            ra = df["regime_agitation"].astype(str).values if "regime_agitation" in df.columns else np.array([""] * len(df))
            prepared[(coin, w)] = (fc, close, raw, rt, ra)
            active = fc != 0
            situation = np.isfinite(raw) & (raw >= 1)
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "t of the slope of 5-day excess return on days in the regime (pooled OLS)"
    thr = "confirm t >= 2 with >= 100 cases and supporting check passed; reject t <= -2 with >= 100 cases"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars inside the falling agitated "
                           "stretch (component raw value >= 1)" if n_active > 0 else
                           "The forecast is never non-zero, so no bar shows the plan's situation on its long side."),
            "reading": reading,
        }

    # ---------- coin mean 5-day return over all windows (non-overlapping grid) ----------
    coin_rets = {}
    for (coin, w), (fc, close, raw, rt, ra) in prepared.items():
        n = len(close)
        idx = np.arange(0, n - H, H)
        r = close[idx + H] / close[idx] - 1.0 if len(idx) else np.array([])
        r = r[np.isfinite(r)]
        coin_rets.setdefault(coin, []).append(r)
    coin_mean = {c: (float(np.mean(np.concatenate(v))) if sum(len(x) for x in v) > 0 else np.nan)
                 for c, v in coin_rets.items()}

    # ---------- cases ----------
    xs, ys = [], []
    for (coin, w), (fc, close, raw, rt, ra) in prepared.items():
        n = len(close)
        for t in range(0, n - H, H):
            if not (rt[t] == "falling" and ra[t] == "agitated" and fc[t] > 0):
                continue
            if not np.isfinite(raw[t]):
                continue
            r = close[t + H] / close[t] - 1.0
            if not np.isfinite(r) or not np.isfinite(coin_mean.get(coin, np.nan)):
                continue
            xs.append(float(raw[t]))
            ys.append(float(r - coin_mean[coin]))
    x = np.array(xs)
    y = np.array(ys)
    n_cases = int(len(x))

    t_stat = None
    slope = None
    if n_cases >= 3 and np.nanstd(x) > 0:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        if lr.stderr and lr.stderr > 0:
            t_stat = float(lr.slope / lr.stderr)

    sup_val = None
    sup_pass = None
    n_upper = 0
    if n_cases > 0:
        med = float(np.median(x))
        up = x > med
        n_upper = int(up.sum())
        if n_upper > 0:
            sup_val = float(np.mean(y[up]))
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    counts = {"cases on the grid in the regime": n_cases, "upper-half cases": n_upper}

    if n_cases < 100:
        status = "not observable"
        decided = "Fewer than 100 cases on the grid in the regime (%d), the plan's minimum count." % n_cases
    elif t_stat is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in days-in-regime), so neither confirm nor reject is met."
    elif t_stat >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope's t is >= 2 with at least 100 cases and the upper-half mean excess return is above 0."
        else:
            status = "inconclusive"
            decided = "A confirming t (>= 2) with a failed supporting check (upper-half mean excess return not above 0)."
    elif t_stat <= -2:
        status = "rejected"
        decided = "The slope's t is <= -2 with at least 100 cases."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2 with at least 100 cases."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": t_stat,
            "statistic": ({"name": "OLS slope t (slope %.6g per day, %d cases)" % (slope, n_cases), "value": t_stat}
                          if t_stat is not None else None),
            "threshold": thr,
        },
        "supporting_check": {"name": "mean 5-day excess return of upper half of days-in-regime above 0",
                             "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
