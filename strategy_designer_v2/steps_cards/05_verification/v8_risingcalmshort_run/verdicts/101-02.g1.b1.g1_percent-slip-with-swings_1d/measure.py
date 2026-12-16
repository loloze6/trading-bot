import json
import ast
import math

import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    COMP = "slip_swing"
    MIN_CASES = 100
    MIN_DAYS = 40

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

    def _raw_series(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").reset_index(drop=True)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            vals = df["debug_info.components"].tolist()
            for i, v in enumerate(vals):
                d = _parse_components(v)
                if not isinstance(d, dict):
                    continue
                c = d.get(COMP)
                if isinstance(c, dict):
                    x = c.get("last_history_value")
                    try:
                        x = float(x)
                        if np.isfinite(x):
                            out[i] = x
                    except Exception:
                        pass
        return pd.Series(out)

    # ---------------- 1. situation check ----------------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            close = pd.to_numeric(df["close"], errors="coerce")
            raw = _raw_series(df)
            # price fallback: close below its 20-bar closing high (inside the window only)
            roll_high = close.rolling(20, min_periods=20).max()
            price_sit = close < roll_high - 1e-12
            price_known = roll_high.notna() & close.notna()
            active = fc.notna() & (fc != 0)
            for i in np.where(active.values)[0]:
                n_active += 1
                r = raw.iloc[i]
                if pd.notna(r):
                    sit = abs(r) > 1e-12  # depth (x vol) is 0 exactly at a new 20-day closing high
                elif bool(price_known.iloc[i]):
                    sit = bool(price_sit.iloc[i])
                else:
                    sit = False
                if sit and fc.iloc[i] < 0:
                    n_agree += 1

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = None

    main_name = "day-clustered t of the slope of excess 10-bar forward return on |forecast|"
    threshold = "confirm if t <= -2 and top-third mean excess < 0; reject if t >= +2; else inconclusive"
    reading = ("Situation checked as close below its 20-bar closing high (raw component value non-zero, prices as fallback) "
               "on the short side; the coin's mean 10-bar return is taken over the non-overlapping grid of all its windows; "
               "'same day pooled' is read as standard errors clustered by UTC day (CR1 factor G/(G-1)); "
               "the top third is the ceil(n/3) cases with the largest |forecast|; fewer than the plan's minimum counts "
               "gives 'not observable'.")

    if passed is False:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"grid cases": 0, "distinct days": 0},
            "decided_by": ("Only %.1f%% of the bars with a non-zero forecast are bars where the close is below its "
                           "20-day closing high with a short forecast, under the 90%% required." % (100 * agreement)),
            "reading": reading,
        }

    # ---------------- 2. criterion ----------------
    cases = []  # (day, absfc, excess)
    for coin, wins in bars.items():
        grid_rets = []
        coin_cands = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            trend = df["regime_trend"].astype(str).values if "regime_trend" in df.columns else None
            agit = df["regime_agitation"].astype(str).values if "regime_agitation" in df.columns else None
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                if trend is None or agit is None:
                    continue
                if trend[i] == "rising" and agit[i] == "calm" and np.isfinite(fc[i]) and fc[i] < 0:
                    t0 = ts.iloc[i]
                    if pd.isna(t0):
                        continue
                    coin_cands.append((t0.strftime("%Y-%m-%d"), abs(float(fc[i])), r))
        if len(grid_rets) == 0:
            continue
        mu = float(np.mean(grid_rets))
        for d, a, r in coin_cands:
            cases.append((d, a, r - mu))

    n_cases = len(cases)
    days = sorted(set(c[0] for c in cases))
    n_days = len(days)
    counts = {"grid cases": int(n_cases), "distinct days": int(n_days)}

    sc = {"agreement": (float(agreement) if agreement is not None else None),
          "passed": passed}

    slope = None
    t_val = None
    top_mean = None
    if n_cases >= 3:
        x = np.array([c[1] for c in cases], dtype=float)
        y = np.array([c[2] for c in cases], dtype=float)
        X = np.column_stack([np.ones_like(x), x])
        XtX = X.T @ X
        if abs(np.linalg.det(XtX)) > 1e-12:
            XtX_inv = np.linalg.inv(XtX)
            beta = XtX_inv @ X.T @ y
            e = y - X @ beta
            day_arr = np.array([c[0] for c in cases])
            meat = np.zeros((2, 2))
            G = 0
            for d in days:
                m = day_arr == d
                s = X[m].T @ e[m]
                meat += np.outer(s, s)
                G += 1
            if G > 1:
                V = XtX_inv @ meat @ XtX_inv * (G / (G - 1.0))
                se = math.sqrt(V[1, 1]) if V[1, 1] > 0 else float("nan")
                slope = float(beta[1])
                t_val = float(slope / se) if np.isfinite(se) and se > 0 else None
        order = sorted(range(n_cases), key=lambda k: -cases[k][1])
        k_top = int(math.ceil(n_cases / 3.0))
        if k_top > 0:
            top_mean = float(np.mean([cases[k][2] for k in order[:k_top]]))

    sup_passed = (top_mean < 0) if top_mean is not None else None
    supporting = {"name": "mean excess 10-bar return of the top third by |forecast|",
                  "value": top_mean, "passed": sup_passed}
    main = {"name": main_name,
            "value": t_val,
            "statistic": ({"name": "OLS slope t, day-clustered", "value": t_val} if t_val is not None else None),
            "threshold": threshold}
    if slope is not None:
        main["slope"] = slope

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = ("The plan's minimum of %d grid cases on %d distinct days is not reached (%d cases on %d days)."
                   % (MIN_CASES, MIN_DAYS, n_cases, n_days))
    elif t_val is None or not np.isfinite(t_val):
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_val <= -2:
        if sup_passed:
            status = "confirmed"
            decided = "The slope's t is -2 or lower and the top-third mean excess return is below 0 (confirm rule)."
        else:
            status = "inconclusive"
            decided = "The slope's t is -2 or lower but the top-third mean excess return is not below 0 (inconclusive rule)."
    elif t_val >= 2:
        status = "rejected"
        decided = "The slope's t is +2 or higher (reject rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and +2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
