import ast
import json

import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    COMP = "straightness"

    def _parse_components(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str) and v.strip():
            try:
                return json.loads(v)
            except Exception:
                try:
                    return ast.literal_eval(v)
                except Exception:
                    return None
        return None

    def _raw_er(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" not in df.columns:
            return out
        for i, v in enumerate(df["debug_info.components"].to_numpy()):
            d = _parse_components(v)
            if not isinstance(d, dict):
                continue
            c = d.get(COMP)
            if isinstance(c, dict) and c.get("last_history_value") is not None:
                try:
                    out[i] = float(c["last_history_value"])
                except Exception:
                    pass
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            er = _raw_er(df)
            n = len(df)
            ret20 = np.full(n, np.nan)
            if n > 20:
                ret20[20:] = close[20:] / close[:-20] - 1.0
            for i in range(n):
                if not np.isfinite(fc[i]) or fc[i] == 0:
                    continue
                if not np.isfinite(ret20[i]):
                    # 20-day return not computable inside the window: left out
                    continue
                n_active += 1
                er_ok = (not np.isfinite(er[i])) or er[i] > 0
                if ret20[i] > 0 and er_ok and fc[i] > 0:
                    n_agree += 1

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    reading = ("The situation is a positive 20-day close-to-close return inside the window (with a positive raw "
               "efficiency ratio when recorded) on the long side, active bars whose 20-day return cannot be computed "
               "inside their window are left out of the agreement; the coin's mean 5-day return is taken over the "
               "non-overlapping 5-bar grid of all its windows, the slope is ordinary least squares of excess return on "
               "the forecast with its usual t, and the 100-case minimum is applied as a 'not observable' gate.")

    main_name = "pooled OLS slope of 5-day excess return on forecast (grid bars, forecast > 0)"
    threshold = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"independent grid cases with a forecast above 0": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars on a 20-day climb: "
                           "the config's forecast does not follow the plan's situation and side."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    xs, ys = [], []
    for coin, wins in bars.items():
        rets_all = []
        samples = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                r = close[i + H] / close[i] - 1.0
                if not np.isfinite(r):
                    continue
                rets_all.append(r)
                if np.isfinite(fc[i]) and fc[i] > 0:
                    samples.append((fc[i], r))
        if not rets_all:
            continue
        mu = float(np.mean(rets_all))
        for f, r in samples:
            xs.append(f)
            ys.append(r - mu)

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n_cases = int(len(x))
    counts = {"independent grid cases with a forecast above 0": n_cases}

    slope = None
    tval = None
    if n_cases >= 3 and np.var(x) > 0:
        res = stats.linregress(x, y)
        slope = float(res.slope)
        if res.stderr is not None and np.isfinite(res.stderr) and res.stderr > 0:
            tval = float(res.slope / res.stderr)

    main = {
        "name": main_name,
        "value": slope,
        "statistic": ({"name": "OLS slope t", "value": tval} if tval is not None else None),
        "threshold": threshold,
    }

    if n_cases < 100:
        status = "not observable"
        decided = "Fewer than 100 independent grid cases with a forecast above 0 (%d), the plan's minimum." % n_cases
    elif slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed (no spread in the forecast), so neither rule is met."
    elif slope > 0 and tval >= 2:
        status = "confirmed"
        decided = "The slope is positive with t >= 2: excess 5-day returns grow with the straightness of the climb."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2: straighter climbs are followed by weaker 5-day returns than drift."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which neither confirms nor rejects."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": main,
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
