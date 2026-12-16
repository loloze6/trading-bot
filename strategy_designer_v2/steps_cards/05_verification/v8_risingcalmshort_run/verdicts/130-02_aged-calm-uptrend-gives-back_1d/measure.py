import json
import math

import numpy as np
import pandas as pd


COMP_ID = "calm_uptrend_age"
HORIZON = 20
MIN_CASES = 30
MIN_DAYS = 30


def _component_series(df, comp_id, field="last_history_value"):
    """Read debug_info.components.<id>.<field>, as a flat column or a nested dict/JSON column."""
    flat = f"debug_info.components.{comp_id}.{field}"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").reset_index(drop=True)
    if "debug_info.components" not in df.columns:
        return pd.Series([np.nan] * len(df))
    out = []
    for v in df["debug_info.components"].tolist():
        val = np.nan
        try:
            d = v
            if isinstance(d, str):
                d = json.loads(d)
            if isinstance(d, dict):
                c = d.get(comp_id)
                if isinstance(c, str):
                    c = json.loads(c)
                if isinstance(c, dict) and c.get(field) is not None:
                    val = float(c.get(field))
        except Exception:
            val = np.nan
        out.append(val)
    return pd.Series(out, dtype=float)


def _cluster_slope_t(x, y, groups):
    """OLS of y on [1, x]; slope t with standard errors clustered by group (day)."""
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    n = len(x)
    if n < 3 or np.nanstd(x) == 0:
        return None, None
    X = np.column_stack([np.ones(n), x])
    XtX_inv = np.linalg.pinv(X.T @ X)
    beta = XtX_inv @ (X.T @ y)
    u = y - X @ beta
    groups = np.asarray(groups)
    uniq = pd.unique(groups)
    G = len(uniq)
    if G < 2:
        return float(beta[1]), None
    k = X.shape[1]
    meat = np.zeros((k, k))
    for g in uniq:
        m = groups == g
        s = X[m].T @ u[m]
        meat += np.outer(s, s)
    corr = (G / (G - 1.0)) * ((n - 1.0) / (n - k))
    V = corr * XtX_inv @ meat @ XtX_inv
    var_slope = V[1, 1]
    if not np.isfinite(var_slope) or var_slope <= 0:
        return float(beta[1]), None
    return float(beta[1]), float(beta[1] / math.sqrt(var_slope))


def measure(bars):
    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, windows in bars.items():
        for w, df in windows.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            age = _component_series(df, COMP_ID).values
            active = fc != 0
            n_active += int(active.sum())
            # the situation: the coin is in a calm uptrend (age of the state > 0), on the short side
            in_state = np.where(np.isnan(age), False, age > 0)
            n_agree += int((active & in_state & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "slope of 20-bar excess return on calm-uptrend age (day-clustered t)"
    threshold = "confirm: slope t <= -2 with oldest third's mean excess < 0; reject: slope t >= +2"
    supp_name = "mean excess 20-bar return of the oldest third of cases (by age) below 0"
    reading = ("The situation is a bar whose calm_uptrend_age raw value is above 0 with a negative forecast; "
               "the coin's mean 20-bar return is the mean over the non-overlapping 20-bar grid (positions 0, 20, 40, ... "
               "of each window, all bars) of all its windows; the slope's t clusters residuals by UTC calendar day "
               "with the usual small-sample correction; the oldest third is the ceil(n/3) cases with the largest age "
               "(ties broken by time); the minimum of 30 cases and 30 days is applied as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars inside a calm uptrend "
                           "(calm_uptrend_age > 0), so the forecast does not follow the plan's situation and side."
                           if n_active > 0 else
                           "The forecast is never non-zero, so no bar shows the plan's short position in the calm uptrend."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, windows in bars.items():
        coin_grid_rets = []
        coin_cases = []
        for w, df in windows.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            age = _component_series(df, COMP_ID).values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            n = len(df)
            for p in range(0, n, HORIZON):
                if p + HORIZON >= n:
                    break
                c0, c1 = close[p], close[p + HORIZON]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_grid_rets.append(r)
                if fc[p] != 0 and rt[p] == "rising" and ra[p] == "calm" and np.isfinite(age[p]):
                    day = ts.iloc[p]
                    day = day.strftime("%Y-%m-%d") if pd.notna(day) else f"{coin}-{w}-{p}"
                    tsv = ts.iloc[p].value if pd.notna(ts.iloc[p]) else 0
                    coin_cases.append((coin, day, tsv, float(age[p]), r))
        if coin_cases and coin_grid_rets:
            mu = float(np.mean(coin_grid_rets))
            for (c, day, tsv, a, r) in coin_cases:
                rows.append({"coin": c, "day": day, "ts": tsv, "age": a, "excess": r - mu})

    cases = pd.DataFrame(rows, columns=["coin", "day", "ts", "age", "excess"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"independent cases": n_cases, "distinct days": n_days}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        which = []
        if n_cases < MIN_CASES:
            which.append(f"{n_cases} independent cases (fewer than 30)")
        if n_days < MIN_DAYS:
            which.append(f"cases on {n_days} distinct days (fewer than 30)")
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": supp_name, "value": None, "passed": None},
            "counts": counts,
            "decided_by": "The plan's minimum is not reached: " + " and ".join(which) + ".",
            "reading": reading,
        }

    slope, t = _cluster_slope_t(cases["age"].values, cases["excess"].values, cases["day"].values)

    srt = cases.sort_values(["age", "ts", "coin"], kind="mergesort")
    k = int(math.ceil(n_cases / 3.0))
    oldest_mean = float(srt.tail(k)["excess"].mean())
    supp_pass = bool(oldest_mean < 0)

    if t is None:
        status = "inconclusive"
        decided = "The slope's t cannot be computed (no spread in age or one day only), so neither confirm nor reject is met."
    elif t <= -2 and supp_pass:
        status = "confirmed"
        decided = "Confirm: the slope's t is -2 or lower and the oldest third's mean excess return is below 0."
    elif t >= 2:
        status = "rejected"
        decided = "Reject: the slope's t is +2 or higher (excess return rises as the state ages)."
    elif t <= -2:
        status = "inconclusive"
        decided = "Inconclusive: the slope's t is -2 or lower but the oldest third's mean excess return is 0 or above."
    else:
        status = "inconclusive"
        decided = "Inconclusive: the slope's t lies between -2 and +2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name,
                         "value": slope,
                         "statistic": ({"name": "OLS slope t, clustered by day", "value": t} if t is not None else None),
                         "threshold": threshold},
        "supporting_check": {"name": supp_name, "value": oldest_mean, "passed": supp_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
