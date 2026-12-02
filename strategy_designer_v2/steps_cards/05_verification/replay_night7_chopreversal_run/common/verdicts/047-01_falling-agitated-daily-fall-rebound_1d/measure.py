import json
import ast
import numpy as np
import pandas as pd


def _parse_components(val):
    if isinstance(val, dict):
        return val
    if isinstance(val, str):
        try:
            return json.loads(val)
        except Exception:
            try:
                return ast.literal_eval(val)
            except Exception:
                return None
    return None


def _raw_component(df, comp_id="day_fall"):
    """Raw value (last_history_value) of the component, NaN where not recorded."""
    flat = f"debug_info.components.{comp_id}.last_history_value"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").astype(float)
    out = pd.Series(np.nan, index=df.index, dtype=float)
    if "debug_info.components" in df.columns:
        vals = []
        for v in df["debug_info.components"].values:
            d = _parse_components(v)
            x = np.nan
            if isinstance(d, dict) and comp_id in d:
                c = d[comp_id]
                if isinstance(c, dict) and "last_history_value" in c:
                    try:
                        x = float(c["last_history_value"])
                    except Exception:
                        x = np.nan
            vals.append(x)
        out = pd.Series(vals, index=df.index, dtype=float)
    return out


def _clustered_slope_t(y, x, groups):
    n = len(y)
    X = np.column_stack([np.ones(n), x])
    k = X.shape[1]
    XtX = X.T @ X
    if np.linalg.matrix_rank(XtX) < k:
        return None, None, None
    XtX_inv = np.linalg.inv(XtX)
    beta = XtX_inv @ (X.T @ y)
    u = y - X @ beta
    scores = pd.DataFrame(X * u[:, None]).groupby(np.asarray(groups)).sum().values
    G = scores.shape[0]
    if G < 2 or n <= k:
        return float(beta[1]), None, None
    meat = scores.T @ scores
    c = (G / (G - 1.0)) * ((n - 1.0) / (n - k))
    V = c * XtX_inv @ meat @ XtX_inv
    se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else None
    t = float(beta[1] / se) if se else None
    return float(beta[1]), se, t


def measure(bars):
    # ---------- 1. situation check ----------
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float)
            raw = _raw_component(df, "day_fall")
            price_ret1 = close / close.shift(1) - 1.0
            raw = raw.where(raw.notna(), price_ret1)
            nxt = close.shift(-1) / close - 1.0
            day = pd.to_datetime(df["timestamp"], utc=True).dt.floor("D")
            rows.append(pd.DataFrame({
                "coin": coin, "window": w, "forecast": fc.values,
                "raw": raw.values, "ret1": price_ret1.values,
                "next_ret": nxt.values, "day": day.values,
            }))
    if not rows:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": True},
            "main_measure": {"name": "slope of next-day excess return on forecast (forecast > 0)",
                             "value": None, "statistic": None,
                             "threshold": "confirm if day-clustered slope t >= 2 (and weighted mean > 0); reject if t <= -2"},
            "supporting_check": None,
            "counts": {"down-day cases": 0, "distinct days": 0},
            "decided_by": "No bars in the record: fewer than 100 down-day cases on fewer than 50 distinct days.",
            "reading": "none",
        }
    allb = pd.concat(rows, ignore_index=True)

    active = allb[allb["forecast"].notna() & (allb["forecast"] != 0)]
    n_active = len(active)
    if n_active > 0:
        agree = ((active["raw"] < 0) & (active["forecast"] > 0)).sum() / n_active
        agreement = float(agree)
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    main_name = "slope of next-day excess return on forecast, bars with forecast > 0"
    thr = ("confirm: day-clustered slope t >= 2 and forecast-weighted mean excess return > 0; "
           "reject: t <= -2; otherwise inconclusive; at least 100 cases on at least 50 distinct days")
    reading = ("The situation is a bar whose raw one-day return (day_fall last_history_value, price return where not recorded) "
               "is below 0 with forecast > 0; cases are bars with forecast > 0 and a next close in the same window, pooled over all coins, "
               "the coin's mean daily return taken over all its in-window daily returns, and the slope's day-clustered SE uses the CR1 "
               "small-sample factor G/(G-1)*(N-1)/(N-K).")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": (f"Only {agreement:.1%} of the bars with a nonzero forecast are down days with a long (positive) forecast, "
                           "below the 90 % the plan's situation (long after a one-day fall) requires."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    coin_mean = allb.groupby("coin")["ret1"].mean()  # mean daily return over all windows, in-window only
    allb["excess"] = allb["next_ret"] - allb["coin"].map(coin_mean)
    cases = allb[(allb["forecast"] > 0) & allb["excess"].notna()].copy()
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique())
    counts = {"down-day cases": n_cases, "distinct days": n_days}

    slope, se, t = (None, None, None)
    wmean = None
    if n_cases >= 3:
        slope, se, t = _clustered_slope_t(cases["excess"].values.astype(float),
                                          cases["forecast"].values.astype(float),
                                          cases["day"].values)
    if n_cases > 0 and cases["forecast"].sum() > 0:
        wmean = float((cases["excess"] * cases["forecast"]).sum() / cases["forecast"].sum())
    check_pass = None if wmean is None else bool(wmean > 0)

    main = {"name": main_name, "value": slope,
            "statistic": None if t is None else {"name": "slope t, SE clustered by day", "value": t},
            "threshold": thr}
    supp = {"name": "forecast-weighted mean next-day excess return > 0", "value": wmean, "passed": check_pass}

    if n_cases < 100 or n_days < 50:
        status = "not observable"
        decided = (f"The plan's minimum is not reached: {n_cases} down-day cases (minimum 100) "
                   f"on {n_days} distinct days (minimum 50).")
    elif t is None:
        status = "inconclusive"
        decided = "The slope's clustered t could not be computed, so neither the confirm nor the reject rule is met."
    elif t >= 2 and check_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the forecast-weighted mean excess return is above 0 (confirm rule)."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the weighted mean excess return is not above 0: a confirming slope whose check fails."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less (reject rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
