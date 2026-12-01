import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "day_fall"

    def _raw_component(df):
        """Raw value of the component (last_history_value), NaN where not recorded."""
        flat = f"debug_info.components.{COMP}.last_history_value"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce")
        out = pd.Series(np.nan, index=df.index, dtype=float)
        if "debug_info.components" not in df.columns:
            return out
        for idx, v in df["debug_info.components"].items():
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(COMP)
                if isinstance(c, str):
                    try:
                        c = json.loads(c)
                    except Exception:
                        c = None
                if isinstance(c, dict):
                    val = c.get("last_history_value")
                    try:
                        out.at[idx] = float(val)
                    except (TypeError, ValueError):
                        pass
        return out

    # ---------- collect per-coin data ----------
    frames = []
    for coin, wins in bars.items():
        coin_parts = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _raw_component(df)
            # where the component is not recorded, recompute it from prices (percent, 1 bar, inside window)
            raw_px = (close / close.shift(1) - 1.0) * 100.0
            raw = raw.where(raw.notna(), raw_px)
            nxt = close.shift(-1) / close - 1.0  # next-day return, same window only
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            coin_parts.append(pd.DataFrame({
                "coin": coin, "window": w, "forecast": fc.values,
                "raw": raw.values, "ret1": nxt.values,
                "day": ts.dt.floor("D").values,
            }))
        if coin_parts:
            cdf = pd.concat(coin_parts, ignore_index=True)
            # coin's mean daily return over all its windows together
            cdf["coin_mean"] = cdf["ret1"].dropna().mean() if cdf["ret1"].notna().any() else np.nan
            frames.append(cdf)

    threshold_txt = "confirm: slope > 0 with t >= 2 (and weighted mean excess > 0); reject: slope < 0 with t <= -2"
    main_name = "slope of next-day excess return on forecast (day-clustered t)"

    if not frames:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": {"name": "forecast-weighted mean next-day excess return", "value": None, "passed": None},
            "counts": {"cases": 0, "distinct days": 0},
            "decided_by": "No bars in the record, so the minimum of 100 cases on 60 distinct days is not reached.",
            "reading": "none",
        }

    data = pd.concat(frames, ignore_index=True)

    # ---------- situation check ----------
    active = data[data["forecast"].notna() & (data["forecast"] != 0)]
    n_active = len(active)
    if n_active > 0:
        ok = (active["raw"] < 0) & (active["forecast"] > 0)
        agreement = float(ok.sum()) / n_active
    else:
        agreement = None
    passed = agreement is not None and agreement >= 0.90

    reading = ("Situation = a down day (raw one-day percent return < 0, recomputed from closes where the component is "
               "not recorded) with a long forecast; cases are all bars with forecast > 0 as the plan states, without a "
               "further regime filter; the slope is OLS with intercept of the next-day excess return (fraction) on the "
               "forecast, with CR1 day-clustered standard errors (G/(G-1)*(N-1)/(N-K)); the coin's mean daily return is "
               "the mean of all its in-window one-day returns.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90 % of the active bars are down days with a long forecast"
                           if agreement is not None else "No active bars: the config never takes the plan's position on its down days")
                          + ", so the config does not do what the Fidelity's situation and side say.",
            "reading": reading,
        }

    # ---------- main measure ----------
    cases = data[(data["forecast"] > 0) & data["ret1"].notna() & data["coin_mean"].notna()].copy()
    cases["excess"] = cases["ret1"] - cases["coin_mean"]
    n = int(len(cases))
    n_days = int(cases["day"].nunique()) if n else 0
    counts = {"cases": n, "distinct days": n_days}

    if n < 100 or n_days < 60:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": {"name": "forecast-weighted mean next-day excess return", "value": None, "passed": None},
            "counts": counts,
            "decided_by": f"The plan's minimum of 100 cases on at least 60 distinct days is not reached ({n} cases on {n_days} days).",
            "reading": reading,
        }

    x = cases["forecast"].to_numpy(float)
    y = cases["excess"].to_numpy(float)
    X = np.column_stack([np.ones(n), x])
    XtX_inv = np.linalg.pinv(X.T @ X)
    beta = XtX_inv @ X.T @ y
    u = y - X @ beta
    groups = cases["day"].to_numpy()
    meat = np.zeros((2, 2))
    G = 0
    for g in pd.unique(groups):
        m = groups == g
        s = X[m].T @ u[m]
        meat += np.outer(s, s)
        G += 1
    K = 2
    corr = (G / (G - 1)) * ((n - 1) / (n - K)) if G > 1 and n > K else np.nan
    V = corr * XtX_inv @ meat @ XtX_inv
    se = float(np.sqrt(V[1, 1])) if np.isfinite(V[1, 1]) and V[1, 1] > 0 else np.nan
    slope = float(beta[1])
    t = slope / se if np.isfinite(se) and se > 0 else None

    wmean = float(np.sum(y * x) / np.sum(x)) if np.sum(x) > 0 else None
    sup_pass = wmean is not None and wmean > 0

    if t is not None and slope > 0 and t >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope is positive with t >= 2 and the forecast-weighted mean excess return is above 0 (confirm rule)."
        else:
            status = "inconclusive"
            decided = "The slope is positive with t >= 2 but the forecast-weighted mean excess return is not above 0 (inconclusive rule)."
    elif t is not None and slope < 0 and t <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2 (reject rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": {"name": "day-clustered t of the slope", "value": float(t) if t is not None else None},
            "threshold": threshold_txt,
        },
        "supporting_check": {"name": "forecast-weighted mean next-day excess return", "value": wmean, "passed": bool(sup_pass)},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
