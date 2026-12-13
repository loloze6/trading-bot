import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "burst_share"
    H = 5
    PERIOD = 10
    MIN_CASES = 100

    def _components_value(row_val):
        # debug_info.components may be a dict, a JSON string, or missing
        if row_val is None:
            return np.nan
        if isinstance(row_val, float) and np.isnan(row_val):
            return np.nan
        d = row_val
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(COMP)
        if not isinstance(c, dict):
            return np.nan
        v = c.get("last_history_value")
        try:
            return float(v)
        except Exception:
            return np.nan

    def _raw_series(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        if "debug_info.components" in df.columns:
            return np.array([_components_value(v) for v in df["debug_info.components"]], dtype=float)
        return np.full(len(df), np.nan)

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
            raw = _raw_series(df)
            n = len(df)
            for i in range(n):
                f = fc[i]
                if not np.isfinite(f) or f == 0:
                    continue
                n_active += 1
                r = raw[i]
                if np.isfinite(r):
                    situ = r > 0
                elif i >= PERIOD and np.isfinite(close[i]) and np.isfinite(close[i - PERIOD]):
                    situ = close[i] < close[i - PERIOD]
                else:
                    situ = False
                if situ and f > 0:
                    n_agree += 1

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading = ("Situation bars are those where the raw burst_share value is above 0 (10-day close fell), "
               "falling back to close[t] < close[t-10] inside the window when the raw value is not recorded, "
               "expected side long; the criterion pools all coins and windows, uses grid positions 0,5,10,... "
               "from each window's first row with the 5-bar return inside the window, holding as each coin's "
               "mean 5-bar return on that grid over all its windows, and counts each kept grid bar as one "
               "independent case.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are bars where the 10-day close "
                           "fell (burst_share raw value above 0) with a long forecast, as the Fidelity's situation "
                           "and side require." if n_active > 0 else
                           "The record has no bar with a non-zero forecast, so the forecast cannot be matched to "
                           "the plan's situation."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_all = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            tr = df["regime_trend"].astype(str).to_numpy() if "regime_trend" in df.columns else np.array(["unknown"] * len(df))
            ag = df["regime_agitation"].astype(str).to_numpy() if "regime_agitation" in df.columns else np.array(["unknown"] * len(df))
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                ret = c1 / c0 - 1.0
                coin_all.append(ret)
                if tr[i] == "falling" and ag[i] == "agitated" and np.isfinite(fc[i]) and fc[i] > 0:
                    coin_rows.append((ret, float(fc[i])))
        if len(coin_all) == 0:
            continue
        hold = float(np.mean(coin_all))
        for ret, f in coin_rows:
            rows.append((ret - hold, f))

    n_cases = len(rows)
    slope = None
    t_slope = None
    wmean = None
    if n_cases > 0:
        ex = np.array([r[0] for r in rows], dtype=float)
        f = np.array([r[1] for r in rows], dtype=float)
        sf = f.sum()
        wmean = float(np.sum(ex * f) / sf) if sf > 0 else None
        if n_cases >= 3:
            fm = f.mean()
            sxx = np.sum((f - fm) ** 2)
            if sxx > 0:
                b = np.sum((f - fm) * (ex - ex.mean())) / sxx
                a = ex.mean() - b * fm
                resid = ex - (a + b * f)
                s2 = np.sum(resid ** 2) / (n_cases - 2)
                se = np.sqrt(s2 / sxx)
                slope = float(b)
                if se > 0:
                    t_slope = float(b / se)

    supp_passed = None if wmean is None else bool(wmean > 0)

    if n_cases < MIN_CASES:
        status = "not observable"
        decided_by = ("Fewer than 100 independent cases (%d grid bars in the falling, agitated regime with a "
                      "forecast above 0), the plan's minimum." % n_cases)
    elif t_slope is None:
        status = "inconclusive"
        decided_by = "The slope's t could not be computed (no spread in the forecast), so neither the confirm nor the reject rule is met."
    elif t_slope >= 2 and supp_passed:
        status = "confirmed"
        decided_by = "The slope's t is 2 or more and the forecast-weighted mean excess return is above 0, on at least 100 independent cases."
    elif t_slope >= 2:
        status = "inconclusive"
        decided_by = "A confirming slope (t of 2 or more) with a forecast-weighted excess return at or below 0."
    elif t_slope <= -2:
        status = "rejected"
        decided_by = "The slope's t is -2 or less, on at least 100 independent cases."
    else:
        status = "inconclusive"
        decided_by = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": {
            "name": "OLS slope of 5-bar excess return over holding on the forecast",
            "value": slope,
            "statistic": None if t_slope is None else {"name": "OLS slope t", "value": t_slope},
            "threshold": "slope t of 2 or more confirms (with weighted excess above 0), -2 or less rejects, on at least 100 independent cases",
        },
        "supporting_check": {
            "name": "forecast-weighted mean 5-bar excess return above 0",
            "value": wmean,
            "passed": supp_passed,
        },
        "counts": {"independent cases": int(n_cases)},
        "decided_by": decided_by,
        "reading": reading,
    }
