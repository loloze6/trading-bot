import numpy as np
import pandas as pd
from scipy import stats  # noqa: F401  (kept for parity with the toolset)
import json
import ast

H = 40
COMP = "vol_growth"
MIN_CASES = 30
MIN_DAYS = 20


def _parse_components(v):
    if isinstance(v, dict):
        return v
    if isinstance(v, str):
        s = v.strip()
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


def _raw_component(df):
    """Raw value (last_history_value) of the vol_growth component, per bar; NaN where not recorded."""
    flat = "debug_info.components.%s.last_history_value" % COMP
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
    out = np.full(len(df), np.nan)
    if "debug_info.components" in df.columns:
        for i, v in enumerate(df["debug_info.components"].to_numpy()):
            d = _parse_components(v)
            if not isinstance(d, dict):
                continue
            c = d.get(COMP)
            val = None
            if isinstance(c, dict):
                val = c.get("last_history_value")
            elif (COMP + ".last_history_value") in d:
                val = d.get(COMP + ".last_history_value")
            try:
                out[i] = float(val) if val is not None else np.nan
            except Exception:
                out[i] = np.nan
    return out


def _recompute_raw(df):
    """log(mean volume t-29..t / mean volume t-59..t-30), inside the window only."""
    vol = pd.to_numeric(df["volume"], errors="coerce")
    recent = vol.rolling(30, min_periods=30).mean()
    prior = recent.shift(30)
    with np.errstate(divide="ignore", invalid="ignore"):
        r = np.log(recent.to_numpy(dtype=float) / prior.to_numpy(dtype=float))
    r[~np.isfinite(r)] = np.nan
    return r


def measure(bars):
    # ---------- 1. situation check: volume grew (raw log ratio > 0), side short ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_component(df)
            rec = _recompute_raw(df)
            raw = np.where(np.isfinite(raw), raw, rec)
            active = np.isfinite(f) & (f != 0)
            n_active += int(active.sum())
            agree = active & (f < 0) & np.isfinite(raw) & (raw > 0)
            n_agree += int(agree.sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "|forecast|-weighted mean short-direction excess 40-bar return"
    threshold = "confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2"
    sup_name = "OLS slope of short-direction excess 40-bar return on |forecast|"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("No active (non-zero forecast) bars in the record." if agreement is None else
                           "Fewer than 90% of the bars with a non-zero forecast are short bars where the 30-day "
                           "volume log ratio is above 0 (volume grew), as the Fidelity's situation and side require."),
            "reading": "Situation = raw vol_growth log ratio > 0 (recomputed from volume when not recorded), expected side short.",
        }

    # ---------- 2. criterion ----------
    # drift: each coin's mean 40-bar return over the non-overlapping grids of all its windows
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    rets.append(c[p + H] / c[p] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    xs, ws, days = [], [], []
    for coin, wins in bars.items():
        if not np.isfinite(drift.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for p in range(0, len(df), H):
                if p + H >= len(df):
                    break
                if not (np.isfinite(f[p]) and f[p] < 0):
                    continue
                if not (np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0):
                    continue
                r = c[p + H] / c[p] - 1.0
                xs.append(-(r - drift[coin]))
                ws.append(abs(f[p]))
                days.append(ts.iloc[p].normalize())

    xs = np.asarray(xs, dtype=float)
    ws = np.asarray(ws, dtype=float)
    n_cases = int(len(xs))
    n_days = int(len(set(days)))
    counts = {"cases": n_cases, "distinct days": n_days}

    mean = None
    tval = None
    slope = None
    if n_cases > 0 and ws.sum() > 0:
        W = ws.sum()
        mean = float((ws * xs).sum() / W)
        dev = pd.Series(ws * (xs - mean)).groupby(pd.Index(days)).sum().to_numpy()
        nd = len(dev)
        if nd > 1:
            var = (dev ** 2).sum() * nd / (nd - 1)
            se = np.sqrt(var) / W
            tval = float(mean / se) if se > 0 else None
        if n_cases > 1 and np.var(ws) > 0:
            slope = float(np.polyfit(ws, xs, 1)[0])

    reading = ("Cases are grid bars 0,40,80,... of each window with forecast < 0 and a close 40 bars later in the same "
               "window; drift is the coin's mean 40-bar return on those grids over all its windows; the weighted mean's "
               "t uses the weighted deviations w*(x-mean) summed per UTC day (clustered SE with nd/(nd-1)); the "
               "plan's 'fewer than 30 cases or 20 days' rule is reported as not observable.")

    slope_pass = None if slope is None else bool(slope > 0)
    result = {
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {"name": main_name, "value": mean,
                         "statistic": None if tval is None else {"name": "t of weighted mean, day-clustered", "value": tval},
                         "threshold": threshold},
        "supporting_check": {"name": sup_name, "value": slope, "passed": slope_pass},
        "counts": counts,
        "reading": reading,
    }

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        result["status"] = "not observable"
        result["decided_by"] = ("Minimum count not reached: %d cases (minimum 30) on %d distinct days (minimum 20)."
                                % (n_cases, n_days))
        return result

    if mean is None or tval is None:
        result["status"] = "inconclusive"
        result["decided_by"] = "The t of the weighted mean could not be computed, so neither the confirm nor the reject rule is met."
        return result

    if mean > 0 and tval >= 2 and slope_pass:
        result["status"] = "confirmed"
        result["decided_by"] = "Confirm rule: weighted mean short-direction excess return above 0 with t >= 2, and the slope above 0."
    elif mean < 0 and tval <= -2:
        result["status"] = "rejected"
        result["decided_by"] = "Reject rule: weighted mean short-direction excess return below 0 with t <= -2."
    elif tval >= 2:
        result["status"] = "inconclusive"
        result["decided_by"] = "Inconclusive rule: t >= 2 but the slope on |forecast| is at or below 0 (or undefined)."
    else:
        result["status"] = "inconclusive"
        result["decided_by"] = "Inconclusive rule: t between -2 and 2."
    return result
