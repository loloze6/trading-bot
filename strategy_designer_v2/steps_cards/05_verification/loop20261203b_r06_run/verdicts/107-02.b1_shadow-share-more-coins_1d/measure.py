import json
import numpy as np
import pandas as pd
from scipy import stats


COMP_ID = "lower_wick_share"
HORIZON = 3
MIN_DAYS = 100
T_CONFIRM = 2.0
T_REJECT = -2.0


def _to_dict(v):
    if isinstance(v, dict):
        return v
    if isinstance(v, str) and v.strip():
        try:
            d = json.loads(v)
            return d if isinstance(d, dict) else None
        except Exception:
            return None
    return None


def _component_field(df, comp_id, field):
    """Return a float Series of debug_info.components.<comp_id>.<field> (NaN where not recorded)."""
    flat = f"debug_info.components.{comp_id}.{field}"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").astype(float)
    if "debug_info.components" in df.columns:
        out = []
        for v in df["debug_info.components"].values:
            d = _to_dict(v)
            val = np.nan
            if d is not None:
                c = d.get(comp_id)
                c = _to_dict(c) if not isinstance(c, dict) else c
                if isinstance(c, dict) and field in c:
                    try:
                        val = float(c[field]) if c[field] is not None else np.nan
                    except Exception:
                        val = np.nan
            out.append(val)
        return pd.Series(out, index=df.index, dtype=float)
    return pd.Series(np.nan, index=df.index, dtype=float)


def _to_day(ts):
    s = ts
    if pd.api.types.is_numeric_dtype(s):
        mx = pd.to_numeric(s, errors="coerce").abs().max()
        unit = "ms" if mx is not None and mx > 1e11 else "s"
        dt = pd.to_datetime(s, unit=unit, utc=True, errors="coerce")
    else:
        dt = pd.to_datetime(s, utc=True, errors="coerce")
    return dt.dt.floor("D")


def measure(bars):
    # ---------------- 1. Situation check ----------------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            o = pd.to_numeric(df["open"], errors="coerce").astype(float)
            h = pd.to_numeric(df["high"], errors="coerce").astype(float)
            l = pd.to_numeric(df["low"], errors="coerce").astype(float)
            c = pd.to_numeric(df["close"], errors="coerce").astype(float)
            rng = h - l
            share_px = (np.minimum(o, c) - l) / rng.where(rng > 0)
            raw = _component_field(df, COMP_ID, "last_history_value")
            share = raw.where(raw.notna(), share_px)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).astype(float)
            active = fc != 0
            situation = share > 0  # the day has a lower shadow filling part of its range
            agree = active & situation & (fc > 0)  # expected side: long
            n_active += int(active.sum())
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "clustered-by-day OLS slope of 3-bar excess return on lower_wick_share post_pipeline_value"
    threshold_txt = "confirm: slope t >= 2 with top-third mean excess > 0; reject: slope t <= -2"
    reading = ("Situation = bars whose raw lower-shadow share (last_history_value, else from prices) is > 0, side long; "
               "slope t uses day-clustered (cases of a day summed) standard errors with G/(G-1) correction; "
               "the coin's mean 3-bar return is over all its grid cases in all windows; the top third is the "
               "round(n/3) cases with the largest forecast; the plan's 'fewer than 100 independent days' is "
               "treated as a minimum count giving 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are long bars with a positive "
                           "lower-shadow share, so the config does not do what the Fidelity's situation and side say."
                           if n_active > 0 else "No bar has a non-zero forecast, so the plan's situation is never traded."),
            "reading": reading,
        }

    # ---------------- 2. Criterion ----------------
    rows = []
    for coin, wins in bars.items():
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").astype(float).values
            n = len(df)
            grid = np.arange(0, n, HORIZON)
            grid = grid[grid + HORIZON < n]
            if len(grid) == 0:
                continue
            fwd = c[grid + HORIZON] / c[grid] - 1.0
            post = _component_field(df, COMP_ID, "post_pipeline_value").values[grid]
            trend = df["regime_trend"].astype(str).values[grid]
            agit = df["regime_agitation"].astype(str).values[grid]
            day = _to_day(df["timestamp"]).values[grid]
            coin_cases.append(pd.DataFrame({
                "coin": coin, "window": w, "fwd": fwd, "x": post,
                "in_regime": (trend == "rising") & (agit == "agitated"), "day": day,
            }))
        if not coin_cases:
            continue
        cc = pd.concat(coin_cases, ignore_index=True)
        cc = cc[np.isfinite(cc["fwd"])]
        if len(cc) == 0:
            continue
        mean_fwd = cc["fwd"].mean()
        cc["y"] = cc["fwd"] - mean_fwd
        rows.append(cc)

    if rows:
        allc = pd.concat(rows, ignore_index=True)
        cases = allc[allc["in_regime"] & np.isfinite(allc["x"]) & np.isfinite(allc["y"]) & allc["day"].notna()].copy()
    else:
        cases = pd.DataFrame(columns=["x", "y", "day"])

    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    slope = None
    t_val = None
    top_mean = None
    if n_cases >= 3:
        x = cases["x"].values.astype(float)
        y = cases["y"].values.astype(float)
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        if sxx > 0:
            b = float(np.sum(xc * (y - y.mean())) / sxx)
            a = y.mean() - b * x.mean()
            e = y - a - b * x
            sc = pd.Series(xc * e).groupby(cases["day"].values).sum().values
            G = len(sc)
            if G > 1:
                var = (G / (G - 1)) * float(np.sum(sc ** 2)) / sxx ** 2
                if var > 0:
                    t_val = b / np.sqrt(var)
            slope = b
        k = int(round(n_cases / 3.0))
        if k > 0:
            order = np.argsort(-x, kind="mergesort")
            top_mean = float(np.mean(y[order[:k]]))

    sup_pass = None if top_mean is None else bool(top_mean > 0)
    counts = {"independent days of cases in the regime": n_days, "cases": n_cases}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} independent days of cases in the regime, fewer than the plan's 100."
    elif t_val is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in the forecast or residuals)."
    elif t_val >= T_CONFIRM and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the top-third mean excess return is above 0."
    elif t_val <= T_REJECT:
        status = "rejected"
        decided = "The slope's t is -2 or less: larger shadows are followed by smaller rises, or by falls."
    elif t_val >= T_CONFIRM:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the top-third mean excess return is at or below 0."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": None if slope is None else float(slope),
            "statistic": None if t_val is None else {"name": "slope t, day-clustered", "value": float(t_val)},
            "threshold": threshold_txt,
        },
        "supporting_check": {
            "name": "top-third forecast mean 3-bar excess return > 0",
            "value": top_mean,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
