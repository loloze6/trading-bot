import json
import ast
import numpy as np
import pandas as pd
from scipy import stats


def _parse_cell(x):
    if isinstance(x, dict):
        return x
    if isinstance(x, str):
        s = x.strip()
        if not s:
            return None
        try:
            return json.loads(s)
        except Exception:
            try:
                return ast.literal_eval(s)
            except Exception:
                return None
    return None


def _raw_from_cell(d, cid="day_fall"):
    if not isinstance(d, dict):
        return np.nan
    v = None
    if cid in d and isinstance(d[cid], dict):
        v = d[cid].get("last_history_value")
    elif f"{cid}.last_history_value" in d:
        v = d[f"{cid}.last_history_value"]
    try:
        return float(v) if v is not None else np.nan
    except Exception:
        return np.nan


def _raw_values(df, cid="day_fall"):
    flat = [c for c in df.columns if cid in c and c.endswith("last_history_value")]
    if flat:
        raw = pd.to_numeric(df[flat[0]], errors="coerce")
    elif "debug_info.components" in df.columns:
        raw = df["debug_info.components"].apply(lambda x: _raw_from_cell(_parse_cell(x), cid))
        raw = pd.to_numeric(raw, errors="coerce")
    else:
        raw = pd.Series(np.nan, index=df.index)
    # Where the component is not recorded, recompute it from prices (inside the window only).
    close = pd.to_numeric(df["close"], errors="coerce")
    recomputed = (close / close.shift(1) - 1.0) * 100.0
    return raw.where(raw.notna(), recomputed)


def measure(bars):
    H = 7

    # ---------- 1. Situation check: active bars must be one-day falls, held short ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _raw_values(df)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & (raw < 0) & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    main_name = "OLS slope of 7-bar excess return (%) on forecast, rising calm grid bars, pooled"
    threshold = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars on a one-day fall held short": n_agree},
            "decided_by": (f"Only {agreement:.1%} of the bars with a non-zero forecast are one-day falls "
                           "with a short forecast, below the 90 % the plan's situation (a graded short on down days) requires."),
            "reading": "The situation is a negative raw one-day return (day_fall last_history_value, recomputed from closes where not recorded) and the expected side is short.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_all = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            trend = df["regime_trend"].astype(str).values
            agit = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0):
                    continue
                r = close[i + H] / close[i] - 1.0
                coin_all.append(r)
                if trend[i] == "rising" and agit[i] == "calm" and np.isfinite(fc[i]):
                    coin_rows.append((r, float(fc[i])))
        if not coin_all:
            continue
        mu = float(np.mean(coin_all))
        for r, f in coin_rows:
            rows.append(((r - mu) * 100.0, f))

    n_total = len(rows)
    n_neg = int(sum(1 for _, f in rows if f < 0))
    counts = {"grid cases in the regime": n_total,
              "grid cases with a forecast below 0": n_neg}

    reading = ("Grid at positions 0, 7, 14, ... of each window's rows with a full 7-bar forward return, then kept where "
               "regime_trend is rising and regime_agitation is calm; the coin's mean 7-bar return is taken over the same grid "
               "on all its windows (all regimes); the slope is ordinary least squares pooled over coins, its t = slope / standard error; "
               "the plan's minimum counts are applied as 'not observable'.")

    slope = None
    tval = None
    if n_total >= 3:
        y = np.array([a for a, _ in rows])
        x = np.array([b for _, b in rows])
        if np.var(x) > 0:
            lr = stats.linregress(x, y)
            slope = float(lr.slope)
            if lr.stderr is not None and lr.stderr > 0:
                tval = float(lr.slope / lr.stderr)

    main = {"name": main_name,
            "value": slope,
            "statistic": {"name": "OLS t of the slope", "value": tval} if tval is not None else None,
            "threshold": threshold}

    if n_neg < 30 or n_total < 60:
        status = "not observable"
        miss = []
        if n_neg < 30:
            miss.append(f"{n_neg} grid cases with a forecast below 0 (minimum 30)")
        if n_total < 60:
            miss.append(f"{n_total} grid cases in the regime (minimum 60)")
        decided = "Minimum count not reached: " + "; ".join(miss) + "."
    elif slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tval >= 2:
        status = "confirmed"
        decided = f"The slope is positive with t = {tval:.2f} >= 2 (confirm rule)."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = f"The slope is negative with t = {tval:.2f} <= -2 (reject rule)."
    else:
        status = "inconclusive"
        decided = f"The slope's t = {tval:.2f} lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
