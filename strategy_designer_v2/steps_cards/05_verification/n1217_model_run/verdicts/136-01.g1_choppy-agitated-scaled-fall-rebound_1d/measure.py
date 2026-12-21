import json
import numpy as np
import pandas as pd
from scipy import stats

COMP_ID = "scaled_fall"
H = 2
MIN_DAYS = 30
MIN_SUPPORT_CASES = 20


def _raw_from_components(cell):
    """Read the component's last_history_value from a debug_info.components cell (dict or JSON)."""
    if cell is None:
        return np.nan
    if isinstance(cell, float) and np.isnan(cell):
        return np.nan
    d = cell
    if isinstance(cell, str):
        try:
            d = json.loads(cell)
        except Exception:
            return np.nan
    if not isinstance(d, dict):
        return np.nan
    c = d.get(COMP_ID)
    if isinstance(c, str):
        try:
            c = json.loads(c)
        except Exception:
            return np.nan
    if not isinstance(c, dict):
        return np.nan
    v = c.get("last_history_value")
    try:
        return float(v)
    except Exception:
        return np.nan


def _raw_values(df):
    """Raw scaled return: recorded where present, else recomputed from the window's closes."""
    flat = f"debug_info.components.{COMP_ID}.last_history_value"
    if flat in df.columns:
        raw = pd.to_numeric(df[flat], errors="coerce")
    elif "debug_info.components" in df.columns:
        raw = df["debug_info.components"].apply(_raw_from_components).astype(float)
    else:
        raw = pd.Series(np.nan, index=df.index)
    close = df["close"].astype(float)
    r1 = close.pct_change()
    sd = r1.rolling(20, min_periods=20).std()
    recomputed = r1 / sd.replace(0, np.nan)
    return raw.where(raw.notna(), recomputed)


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            raw = _raw_values(df)
            active = fc != 0
            n_active += int(active.sum())
            agree = active & (raw < 0) & (fc > 0)
            n_agree += int(agree.sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.9

    main_name = "OLS slope of 2-bar excess forward return on forecast (forecast>0, non-overlapping 2-bar grid)"
    threshold = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; at least 30 independent days with cases"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars on a down day "
                           "(raw scaled 1-day return < 0), as the plan's situation requires"
                           if n_active > 0 else "The record has no bar with a non-zero forecast to check against the plan's situation."),
            "reading": "none",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            high = pd.to_numeric(df["high"], errors="coerce").values
            low = pd.to_numeric(df["low"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                coin_rows.append({
                    "coin": coin,
                    "fwd": c1 / c0 - 1.0,
                    "fc": fc[i],
                    "day": ts.iloc[i].floor("D"),
                    "upper": (close[i] >= (high[i] + low[i]) / 2.0)
                    if np.isfinite(high[i]) and np.isfinite(low[i]) and np.isfinite(close[i]) else np.nan,
                })
        if not coin_rows:
            continue
        cdf = pd.DataFrame(coin_rows)
        drift = cdf["fwd"].mean()
        cdf["excess"] = cdf["fwd"] - drift
        rows.append(cdf)

    if rows:
        allg = pd.concat(rows, ignore_index=True)
        cases = allg[(allg["fc"] > 0) & allg["fc"].notna() & allg["excess"].notna()].copy()
    else:
        cases = pd.DataFrame(columns=["coin", "fwd", "fc", "day", "upper", "excess"])

    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    slope = None
    t_val = None
    if n_cases >= 3 and n_days >= 2:
        x = cases["fc"].astype(float).values
        y = cases["excess"].astype(float).values
        xm = x.mean()
        dx = x - xm
        sxx = float((dx ** 2).sum())
        if sxx > 0:
            b = float((dx * y).sum() / sxx)
            a = y.mean() - b * xm
            e = y - a - b * x
            score = pd.Series(dx * e).groupby(cases["day"].values).sum().values
            G = len(score)
            var_b = (G / (G - 1)) * float((score ** 2).sum()) / sxx ** 2
            slope = b
            if var_b > 0:
                t_val = float(b / np.sqrt(var_b))

    sup = cases[cases["upper"] == True] if n_cases else cases
    n_sup = int(len(sup))
    sup_mean = float(sup["excess"].mean()) if n_sup > 0 else None
    sup_passed = None
    if n_sup >= MIN_SUPPORT_CASES:
        sup_passed = bool(sup_mean > 0)
    elif n_sup > 0:
        sup_passed = False

    counts = {
        "independent days with cases": n_days,
        "cases (forecast > 0, on the 2-bar grid)": n_cases,
        "supporting check cases (close >= mid-range)": n_sup,
    }

    reading = ("Cases are grid bars (positions 0,2,4,... of each window) with forecast > 0 and a 2-bar return inside the window, "
               "the drift is each coin's mean 2-bar grid return over all its windows, the slope's t is a day-clustered "
               "(scores summed per UTC day, G/(G-1) corrected) OLS t, and both the 30 days and the 20 supporting cases are "
               "treated as the plan's minimum counts.")

    def out(status, decided):
        return {
            "status": status,
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {
                "name": main_name,
                "value": slope,
                "statistic": {"name": "day-clustered OLS t of slope", "value": t_val} if t_val is not None else None,
                "threshold": threshold,
            },
            "supporting_check": {
                "name": "mean excess 2-bar return on cases closing at or above mid-range",
                "value": sup_mean,
                "passed": sup_passed,
            },
            "counts": counts,
            "decided_by": decided,
            "reading": reading,
        }

    if n_days < MIN_DAYS:
        return out("not observable", f"Only {n_days} independent days with forecast > 0, below the plan's minimum of 30.")
    if n_sup < MIN_SUPPORT_CASES:
        return out("not observable", f"Only {n_sup} supporting-check cases, below the plan's minimum of 20.")
    if slope is None or t_val is None:
        return out("inconclusive", "The slope or its t could not be computed, so neither the confirm nor the reject rule is met.")

    if slope > 0 and t_val >= 2:
        if sup_passed:
            return out("confirmed", "The slope is positive with t >= 2 on at least 30 independent days, and the supporting check passes.")
        return out("inconclusive", "The slope is positive with t >= 2, but the supporting check fails, which the plan calls inconclusive.")
    if slope < 0 and t_val <= -2:
        return out("rejected", "The slope is negative with t <= -2 on at least 30 independent days with cases.")
    return out("inconclusive", "The slope's t lies between -2 and 2 (or its sign disagrees with the t's side), meeting neither confirm nor reject.")
