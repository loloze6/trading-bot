import json
import math

import numpy as np
import pandas as pd


COMP_ID = "depth_below_high"
HORIZON = 10
LOOKBACK = 30


def _component_raw(df):
    """Raw value (last_history_value) of the depth component per row, NaN where not recorded."""
    flat = f"debug_info.components.{COMP_ID}.last_history_value"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").reset_index(drop=True)
    out = np.full(len(df), np.nan)
    if "debug_info.components" in df.columns:
        col = df["debug_info.components"].reset_index(drop=True)
        for i, v in enumerate(col):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(COMP_ID)
                if isinstance(c, dict):
                    x = c.get("last_history_value")
                    try:
                        out[i] = float(x) if x is not None else np.nan
                    except Exception:
                        out[i] = np.nan
    return pd.Series(out)


def _day_clustered_t(values, days):
    values = np.asarray(values, dtype=float)
    n = len(values)
    if n == 0:
        return None, None, 0
    m = float(values.mean())
    dev = pd.Series(values - m).groupby(pd.Series(days).values).sum().values
    k = len(dev)
    if k < 2:
        return m, None, k
    var_sum = float(np.sum(dev ** 2)) * k / (k - 1)
    se = math.sqrt(var_sum) / n
    if se <= 0:
        return m, None, k
    return m, m / se, k


def measure(bars):
    reading = ("Situation = raw 30-day closing-high distance below 0 (close under its 30-day high) with a short "
               "forecast, the recorded raw value used and recomputed from the window's closes where missing; "
               "cases are pooled over all coins and windows, the deepest fifth is the ceil(n/5) most negative "
               "forecasts and the shallower half the floor(n/2) forecasts nearest zero (stable sort), the coin's "
               "drift is the mean 10-bar return over all its windows' grid bars, the t sums deviations per UTC day, "
               "and the plan's minimum of 30 independent days is applied as 'not observable'.")

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df0 in wins.items():
            df = df0.reset_index(drop=True)
            if len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            raw = _component_raw(df)
            depth_px = (close / close.rolling(LOOKBACK, min_periods=1).max() - 1.0) * 100.0
            raw = raw.where(raw.notna(), depth_px)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw < -1e-12) & (fc < 0)
            n_agree += int(agree.sum())

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": "mean short-direction 10-bar excess return, deepest fifth",
                             "value": None, "statistic": None,
                             "threshold": "mean > 0 with t >= 2 to confirm; mean < 0 with t <= -2 to reject"},
            "supporting_check": None,
            "counts": {"independent days among deepest-fifth cases": 0},
            "decided_by": "The strategy never took a position, so the situation and the criterion cannot be observed.",
            "reading": reading,
        }

    agreement = n_agree / n_active
    passed = agreement >= 0.90
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {},
            "decided_by": (f"Only {agreement:.1%} of the active bars are short bars with the close below its "
                           "30-day closing high, under the 90 % the plan's situation and side require."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df0 in wins.items():
            df = df0.reset_index(drop=True)
            n = len(df)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            trend = df["regime_trend"].astype(str).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for p in range(0, n, HORIZON):
                if p + HORIZON >= n:
                    continue
                c0, c1 = close[p], close[p + HORIZON]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                if trend[p] == "choppy" and np.isfinite(fc[p]) and fc[p] < 0:
                    coin_cases.append((fc[p], r, ts.iloc[p].normalize()))
        if not grid_rets:
            continue
        mu = float(np.mean(grid_rets))
        for f, r, d in coin_cases:
            rows.append({"forecast": f, "x": -(r - mu), "day": d})

    cases = pd.DataFrame(rows, columns=["forecast", "x", "day"])
    n_cases = len(cases)
    if n_cases > 0:
        cases = cases.sort_values("forecast", kind="mergesort").reset_index(drop=True)
    n_top = int(math.ceil(n_cases / 5.0)) if n_cases else 0
    n_half = n_cases // 2
    top = cases.iloc[:n_top]
    shallow = cases.iloc[n_cases - n_half:] if n_half > 0 else cases.iloc[0:0]

    mean_top, t_top, n_days = _day_clustered_t(top["x"].values, top["day"].values)
    diff = None
    if len(top) > 0 and len(shallow) > 0:
        diff = float(top["x"].mean() - shallow["x"].mean())
    check_pass = (diff is not None) and (diff > 0)

    counts = {
        "independent days among deepest-fifth cases": int(n_days),
        "deepest-fifth cases": int(len(top)),
        "all cases": int(n_cases),
        "shallower-half cases": int(len(shallow)),
    }

    threshold = "mean > 0 with t >= 2 (and check passes) to confirm; mean < 0 with t <= -2 to reject"
    main = {
        "name": "mean short-direction 10-bar excess return over coin drift, deepest fifth (choppy, forecast < 0)",
        "value": None if mean_top is None else float(mean_top),
        "statistic": None if t_top is None else {"name": "t of the mean, same-day cases summed", "value": float(t_top)},
        "threshold": threshold,
    }
    support = {"name": "excess return deepest fifth minus shallower half",
               "value": diff, "passed": bool(check_pass) if diff is not None else None}

    if n_days < 30 or t_top is None:
        status = "not observable"
        decided = (f"The deepest-fifth cases fall on {n_days} independent days, under the plan's minimum of 30.")
    elif mean_top > 0 and t_top >= 2:
        if check_pass:
            status = "confirmed"
            decided = "The main mean is positive with t >= 2 and the deepest fifth beats the shallower half."
        else:
            status = "inconclusive"
            decided = "The main mean reaches a confirm-level t, but the supporting check (deepest minus shallow > 0) fails."
    elif mean_top < 0 and t_top <= -2:
        status = "rejected"
        decided = "The main mean is negative with t <= -2: deep closes in choppy markets rise more than the coin's drift."
    else:
        status = "inconclusive"
        decided = "The main measure's t lies between -2 and 2 (or its sign disagrees with it), meeting neither rule."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
