import json
import numpy as np
import pandas as pd
from scipy import stats


COMP_ID = "fall_low_close"
RAW_COL = f"debug_info.components.{COMP_ID}.last_history_value"


def _parse_cell(cell):
    """Return the raw last_history_value of the component from a debug_info.components cell, or NaN."""
    if cell is None:
        return np.nan
    if isinstance(cell, float) and np.isnan(cell):
        return np.nan
    obj = cell
    if isinstance(cell, str):
        try:
            obj = json.loads(cell)
        except Exception:
            try:
                obj = json.loads(cell.replace("'", '"'))
            except Exception:
                return np.nan
    if not isinstance(obj, dict):
        return np.nan
    comp = obj.get(COMP_ID)
    if isinstance(comp, dict):
        v = comp.get("last_history_value")
        try:
            return float(v) if v is not None else np.nan
        except Exception:
            return np.nan
    return np.nan


def _raw_values(df):
    if RAW_COL in df.columns:
        return pd.to_numeric(df[RAW_COL], errors="coerce").to_numpy(dtype=float)
    if "debug_info.components" in df.columns:
        return np.array([_parse_cell(c) for c in df["debug_info.components"]], dtype=float)
    return np.full(len(df), np.nan)


def _cluster_ols(y, x, groups):
    """OLS of y on [1, x]; slope t with standard errors clustered by group (CR1 correction)."""
    n = len(y)
    X = np.column_stack([np.ones(n), x])
    XtX_inv = np.linalg.pinv(X.T @ X)
    beta = XtX_inv @ X.T @ y
    u = y - X @ beta
    k = X.shape[1]
    meat = np.zeros((k, k))
    uniq = pd.unique(groups)
    gser = pd.Series(np.arange(n)).groupby(pd.Series(groups)).indices
    for g in uniq:
        idx = gser[g]
        s = X[idx].T @ u[idx]
        meat += np.outer(s, s)
    G = len(uniq)
    if G < 2 or n <= k:
        return float(beta[1]), np.nan
    corr = (G / (G - 1.0)) * ((n - 1.0) / (n - k))
    V = corr * XtX_inv @ meat @ XtX_inv
    se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
    t = float(beta[1] / se) if se and np.isfinite(se) and se > 0 else np.nan
    return float(beta[1]), t


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    frames = []
    for coin in sorted(bars.keys()):
        wins = bars[coin]
        coin_rets = []
        coin_frames = []
        for w in sorted(wins.keys(), key=lambda s: (len(str(s)), str(s))):
            df = wins[w]
            if df is None or len(df) == 0:
                continue
            df = df.copy()
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            df = df.assign(_ts=ts).sort_values("_ts").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            high = pd.to_numeric(df["high"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_values(df)

            prev = np.r_[np.nan, close[:-1]]
            price_sit = (close < prev) & (high > close)  # a down day not closing at its high
            sit = np.where(np.isfinite(raw), raw > 0, price_sit)

            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & sit & (fc > 0)).sum())

            nxt = np.r_[close[1:], np.nan]
            ret = nxt / close - 1.0  # within window only
            coin_rets.append(ret[np.isfinite(ret)])
            coin_frames.append(pd.DataFrame({
                "coin": coin,
                "day": df["_ts"].dt.floor("D").to_numpy(),
                "fc": fc,
                "ret": ret,
                "trend": df["regime_trend"].astype(str).to_numpy(),
                "agit": df["regime_agitation"].astype(str).to_numpy(),
            }))
        if not coin_frames:
            continue
        allr = np.concatenate(coin_rets) if coin_rets else np.array([])
        mu = float(np.mean(allr)) if len(allr) else np.nan
        for f in coin_frames:
            f["excess"] = f["ret"] - mu
            frames.append(f)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.9)

    reading = ("Situation bars are those with the recorded raw FallCloseLocation value > 0 (prices: close below the previous "
               "close and below the high, when the raw value is missing) and the side is forecast > 0; the slope's t uses "
               "OLS with standard errors clustered by UTC calendar day (CR1 correction); the coin's mean daily return is "
               "over every within-window next-day return of all its windows; the plan's 'fewer than 30 cases' rule is "
               "reported as 'not observable' as the workflow requires.")

    main_name = "OLS slope of next-day excess return on forecast (in-regime, forecast > 0, pooled)"
    threshold = "confirm: slope > 0 with t >= 2 and mean excess > 0; reject: slope < 0 with t <= -2; else inconclusive"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars on a down day closing "
                           "below its high, the plan's situation and side."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    if frames:
        d = pd.concat(frames, ignore_index=True)
    else:
        d = pd.DataFrame(columns=["coin", "day", "fc", "ret", "trend", "agit", "excess"])
    sel = d[(d["trend"] == "falling") & (d["agit"] == "agitated") & (d["fc"] > 0)]
    sel = sel[np.isfinite(sel["excess"].astype(float)) & np.isfinite(sel["fc"].astype(float))]
    n_cases = int(len(sel))
    n_days = int(sel["day"].nunique()) if n_cases else 0
    counts = {"in-regime bars with forecast > 0": n_cases, "distinct days": n_days}

    slope, t, mean_ex = None, None, None
    if n_cases >= 3:
        y = sel["excess"].to_numpy(dtype=float)
        x = sel["fc"].to_numpy(dtype=float)
        if np.nanstd(x) > 0:
            slope, t = _cluster_ols(y, x, sel["day"].to_numpy())
        mean_ex = float(np.mean(y))
    elif n_cases > 0:
        mean_ex = float(sel["excess"].astype(float).mean())

    sup_pass = (mean_ex > 0) if mean_ex is not None else None
    t_out = None if (t is None or not np.isfinite(t)) else float(t)

    main = {"name": main_name,
            "value": None if slope is None else float(slope),
            "statistic": None if t_out is None else {"name": "t of slope, clustered by day", "value": t_out},
            "threshold": threshold}
    sup = {"name": "mean excess next-day return (in-regime, forecast > 0) > 0",
           "value": mean_ex, "passed": sup_pass}

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided = (f"The plan needs at least 30 in-regime bars with forecast > 0 on at least 30 distinct days; "
                   f"the record has {n_cases} bars on {n_days} days.")
    elif slope is None or t_out is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed (no variation in the forecast), so neither rule is met."
    elif slope > 0 and t_out >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 and the mean excess next-day return is above 0 (confirm rule)."
    elif slope < 0 and t_out <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2 (reject rule)."
    elif slope > 0 and t_out >= 2:
        status = "inconclusive"
        decided = "The slope is positive with t >= 2 but the mean excess return is not above 0 (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
