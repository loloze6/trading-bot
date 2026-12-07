import json
import ast
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    COMP = "stretch_age"
    H = 5

    def _parse(v):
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

    def _raw_series(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce")
        if "debug_info.components" in df.columns:
            out = []
            for v in df["debug_info.components"].values:
                d = _parse(v)
                val = np.nan
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, str):
                        c = _parse(c)
                    if isinstance(c, dict):
                        x = c.get("last_history_value")
                        try:
                            val = float(x) if x is not None else np.nan
                        except Exception:
                            val = np.nan
                    else:
                        x = d.get(COMP + ".last_history_value")
                        try:
                            val = float(x) if x is not None else np.nan
                        except Exception:
                            val = np.nan
                out.append(val)
            return pd.Series(out, index=df.index, dtype=float)
        return pd.Series(np.nan, index=df.index, dtype=float)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _raw_series(df)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            situation = raw.notna() & (raw > 0)  # age of the joint stretch minus 19 >= 1
            n_agree += int((active & situation & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    main_name = "OLS slope of excess 5-day return (vs coin's mean 5-day return) on forecast, in-regime non-overlapping grid bars"
    threshold = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive; at least 50 independent in-regime grid cases"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are long bars of a falling agitated stretch "
                          "(stretch_age raw value >= 1), so the config does not trade the plan's situation on its long side.",
            "reading": "The situation is read as the component's raw value being positive (joint stretch age above the offset of 19), with the long side expected.",
        }

    # ---------- 2. criterion ----------
    xs, ys = [], []
    for coin, wins in bars.items():
        # coin's mean 5-day return over all windows (non-overlapping grid)
        all_rets = []
        cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            tr = df["regime_trend"].astype(str).values
            ag = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n - H, H):
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                all_rets.append(r)
                if tr[i] == "falling" and ag[i] == "agitated" and np.isfinite(fc[i]):
                    cases.append((fc[i], r))
        if not all_rets:
            continue
        mu = float(np.mean(all_rets))
        for f, r in cases:
            xs.append(float(f))
            ys.append(r - mu)

    n_cases = len(xs)
    counts = {"independent in-regime grid cases": int(n_cases)}
    reading = ("In-regime means regime_trend == 'falling' and regime_agitation == 'agitated' at the grid bar; the grid is positions 0,5,10,... "
               "of each window with the full 5-bar return inside the window; the coin's mean 5-day return uses the same grid over all its windows; "
               "the regression is OLS with an intercept and its slope t uses n-2 degrees of freedom; the plan's fewer-than-50-cases rule is applied as the minimum count (not observable).")
    sc = {"agreement": (float(agreement) if agreement is not None else None), "passed": True}

    if n_cases < 50:
        return {
            "status": "not observable",
            "situation_check": sc,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "Fewer than 50 independent in-regime grid cases across coins and windows (%d)." % n_cases,
            "reading": reading,
        }

    x = np.asarray(xs)
    y = np.asarray(ys)
    if np.std(x) == 0:
        return {
            "status": "inconclusive",
            "situation_check": sc,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "The forecast does not vary across the in-regime grid cases, so no slope can be estimated; neither the confirm nor the reject rule is met.",
            "reading": reading,
        }

    res = stats.linregress(x, y)
    slope = float(res.slope)
    t = float(res.slope / res.stderr) if res.stderr and res.stderr > 0 else (np.inf if slope > 0 else -np.inf if slope < 0 else 0.0)

    if slope > 0 and t >= 2:
        status = "confirmed"
        decided = "The slope of the excess 5-day return on the forecast is positive with t >= 2 (t = %.2f, n = %d)." % (t, n_cases)
    elif slope < 0 and t <= -2:
        status = "rejected"
        decided = "The slope of the excess 5-day return on the forecast is negative with t <= -2 (t = %.2f, n = %d)." % (t, n_cases)
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2 (t = %.2f, n = %d)." % (t, n_cases)

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": {"name": "OLS slope t", "value": float(t)},
                         "threshold": threshold},
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
