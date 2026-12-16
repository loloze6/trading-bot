import json
import numpy as np
import pandas as pd


COMP_ID = "scaled_fall"
HORIZON = 5
BAND = 2.0
MIN_CASE_DAYS = 30


def _component_raw(df):
    """Raw value of the component (last_history_value), NaN where not recorded."""
    flat = f"debug_info.components.{COMP_ID}.last_history_value"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
    out = np.full(len(df), np.nan)
    if "debug_info.components" in df.columns:
        for i, v in enumerate(df["debug_info.components"].to_numpy()):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(COMP_ID)
                if isinstance(c, dict):
                    val = c.get("last_history_value")
                    try:
                        out[i] = float(val)
                    except (TypeError, ValueError):
                        pass
    return out


def _recomputed_raw(close):
    """Day's return over the std of the last 30 daily returns, inside the window."""
    r = pd.Series(close).pct_change()
    sd = r.rolling(30, min_periods=30).std()
    return (r / sd.replace(0, np.nan)).to_numpy(dtype=float)


def _short_bets(fc):
    """Bars where the short forecast rises in size by >= BAND from its lowest size since the last bet."""
    bets = np.zeros(len(fc), dtype=bool)
    ref = 0.0
    prev_short = False
    for i, f in enumerate(fc):
        if not np.isfinite(f) or f >= 0:
            ref = 0.0
            prev_short = False
            continue
        mag = -f
        if not prev_short:
            ref = 0.0
        if mag - ref >= BAND - 1e-12:
            bets[i] = True
            ref = mag
        else:
            ref = min(ref, mag)
        prev_short = True
    return bets


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            raw = _component_raw(df)
            rec = _recomputed_raw(close)
            raw = np.where(np.isfinite(raw), raw, rec)
            active = np.isfinite(fc) & (fc != 0)
            situ = np.isfinite(raw) & (raw < 0)
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc < 0)).sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "t of the slope of short-side excess 5-bar return on |forecast| (cases per day summed)"
    thr = "confirm: t >= 2 with mean excess > 0; reject: t <= -2"
    reading = ("A case is the first short bet (forecast falling >= 2 points below its least-short level since the "
               "last bet) in each 5-bar grid cell from each window's first row, with a full 5-bar return inside the "
               "window; the drift is the coin's mean 5-bar return on that grid over all its windows; 'cases on the "
               "same day summed into one' is read as an OLS slope with its standard error clustered by calendar day "
               "(score contributions summed per day, CR1), and the 30 case-days minimum, when unmet, gives "
               "'not observable' as the workflow requires.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars on a day whose "
                           "volatility-scaled 1-day return is negative (the plan's situation and side)."
                           if n_active > 0 else "The record has no active bars to compare with the plan's situation."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    xs, ys, days = [], [], []
    for coin, wins in bars.items():
        # drift: coin's mean 5-bar return on the non-overlapping grid over all its windows
        grid_rets = []
        prepared = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for p in range(0, len(close) - HORIZON, HORIZON):
                a, b = close[p], close[p + HORIZON]
                if np.isfinite(a) and np.isfinite(b) and a > 0:
                    grid_rets.append(b / a - 1.0)
            prepared.append((df, close))
        if not grid_rets:
            continue
        drift = float(np.mean(grid_rets))
        for df, close in prepared:
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            bets = _short_bets(fc)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            for start in range(0, n, HORIZON):
                idx = np.where(bets[start:min(start + HORIZON, n)])[0]
                if len(idx) == 0:
                    continue
                t = start + int(idx[0])
                if t + HORIZON >= n:
                    continue
                a, b = close[t], close[t + HORIZON]
                if not (np.isfinite(a) and np.isfinite(b) and a > 0) or pd.isna(ts.iloc[t]):
                    continue
                ret = b / a - 1.0
                ys.append(-(ret - drift))
                xs.append(abs(fc[t]))
                days.append(ts.iloc[t].normalize().value)

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    d = np.asarray(days)
    n_cases = int(len(x))
    n_days = int(len(np.unique(d))) if n_cases else 0
    counts = {"independent case-days": n_days, "cases": n_cases}

    mean_exc = float(np.mean(y)) if n_cases else None

    slope, tstat = None, None
    if n_cases >= 3 and np.var(x) > 0 and n_days >= 2:
        X = np.column_stack([np.ones(n_cases), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        e = y - X @ beta
        k = 2
        meat = np.zeros((k, k))
        for g in np.unique(d):
            m = d == g
            s = X[m].T @ e[m]
            meat += np.outer(s, s)
        G = n_days
        corr = (G / (G - 1.0)) * ((n_cases - 1.0) / max(n_cases - k, 1))
        V = corr * XtX_inv @ meat @ XtX_inv
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        tstat = float(slope / se) if np.isfinite(se) and se > 0 else None

    sup_pass = None if mean_exc is None else bool(mean_exc > 0)
    supporting = {"name": "mean short-side excess 5-bar return over all cases", "value": mean_exc,
                  "passed": sup_pass}

    if n_days < MIN_CASE_DAYS:
        status = "not observable"
        decided = f"Only {n_days} independent case-days, below the plan's minimum of 30."
    elif tstat is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in the absolute forecast), so neither rule is met."
    elif tstat >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the mean short-side excess return is above 0."
    elif tstat <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: larger falls are followed by smaller declines, or rises, beyond the drift."
    elif tstat >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the mean excess return is 0 or less, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": ({"name": "slope t (SE clustered by day)", "value": tstat}
                                       if tstat is not None else None),
                         "threshold": thr},
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
