import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    COMP_ID = "scaled_fall"
    H = 3
    MIN_CASES = 30

    def _parse(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            try:
                return json.loads(v)
            except Exception:
                try:
                    return ast.literal_eval(v)
                except Exception:
                    return None
        return None

    def _raw_component(df):
        flat = "debug_info.components.%s.last_history_value" % COMP_ID
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" not in df.columns:
            return out
        for i, v in enumerate(df["debug_info.components"].to_numpy()):
            d = _parse(v)
            if not isinstance(d, dict):
                continue
            c = d.get(COMP_ID)
            if isinstance(c, str):
                c = _parse(c)
            if isinstance(c, dict):
                x = c.get("last_history_value")
                try:
                    out[i] = float(x)
                except Exception:
                    pass
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    # ---------- 2. data for the criterion ----------
    case_rows = []  # (coin, day, forecast, fwd_ret)
    coin_drift = {}

    for coin, wins in bars.items():
        all_grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_component(df)
            prev = np.concatenate([[np.nan], close[:-1]])
            ret1 = close / prev - 1.0
            # situation: a one-day fall (raw scaled fall > 0); recompute from prices where raw not recorded
            fall = np.where(np.isfinite(raw), raw > 0,
                            np.where(np.isfinite(ret1), ret1 < 0, False))
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & fall & (fc > 0)).sum())

            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for p in range(0, n, H):
                if p + H >= n:
                    continue
                r = close[p + H] / close[p] - 1.0
                if not np.isfinite(r):
                    continue
                all_grid_rets.append(r)
                if np.isfinite(fc[p]) and fc[p] > 0:
                    coin_cases.append((ts.iloc[p].normalize(), float(fc[p]), float(r)))
        if all_grid_rets:
            coin_drift[coin] = float(np.mean(all_grid_rets))
            for day, f, r in coin_cases:
                case_rows.append((coin, day, f, r - coin_drift[coin]))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = (agreement is not None and agreement >= 0.9)

    main_name = "slope t of 3-bar excess forward return on forecast (grid cases, forecast > 0, day-clustered)"
    threshold = "confirm if slope t >= 2 and mean excess > 0; reject if slope t <= -2; else inconclusive"
    reading = ("Cases are grid bars (positions 0,3,6,... per window) with forecast > 0 and a 3-bar forward return inside "
               "the window, excess over the coin's mean 3-bar grid return over all its windows; 'cases of the same day "
               "summed together' is read as an OLS slope with day-clustered standard errors (residual scores summed per "
               "day, small-sample factor G/(G-1)*(n-1)/(n-2)); the plan's 'fewer than 30 cases' is applied as the "
               "minimum count (not observable); the situation is a raw scaled fall > 0 (a down day), long side.")

    if n_active > 0 and not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"grid cases with a positive forecast": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are down days with a positive (long) "
                           "forecast, as the plan's situation (a scaled one-day fall, long) requires."),
            "reading": reading,
        }

    n_cases = len(case_rows)
    days = sorted(set(r[1] for r in case_rows))
    G = len(days)
    counts = {"grid cases with a positive forecast": int(n_cases), "days with cases": int(G)}

    slope = None
    t = None
    mean_ex = None
    if n_cases > 0:
        x = np.array([r[2] for r in case_rows], dtype=float)
        y = np.array([r[3] for r in case_rows], dtype=float)
        mean_ex = float(np.mean(y))
        if n_cases >= 3 and G >= 2 and np.var(x) > 0:
            X = np.column_stack([np.ones(n_cases), x])
            XtX_inv = np.linalg.inv(X.T @ X)
            beta = XtX_inv @ X.T @ y
            e = y - X @ beta
            day_idx = {d: i for i, d in enumerate(days)}
            g = np.array([day_idx[r[1]] for r in case_rows])
            S = np.zeros((G, 2))
            sc = X * e[:, None]
            for k in range(2):
                S[:, k] = np.bincount(g, weights=sc[:, k], minlength=G)
            meat = S.T @ S
            c = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - 2.0))
            V = c * XtX_inv @ meat @ XtX_inv
            slope = float(beta[1])
            if V[1, 1] > 0:
                t = float(beta[1] / np.sqrt(V[1, 1]))

    support_pass = (mean_ex > 0) if mean_ex is not None else None

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = "Fewer than 30 grid cases with a positive forecast (%d): the minimum count is not reached." % n_cases
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (degenerate sample), so neither confirm nor reject is met."
    elif t >= 2 and support_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the mean excess return is above 0."
    elif t >= 2:
        status = "inconclusive"
        decided = "A confirming slope t (2 or more) whose mean excess return is not above 0 is inconclusive."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None),
                            "passed": bool(passed) if agreement is not None else True},
        "main_measure": {"name": main_name,
                         "value": slope,
                         "statistic": ({"name": "slope t (day-clustered)", "value": t} if t is not None else None),
                         "threshold": threshold},
        "supporting_check": {"name": "mean 3-bar forward return in excess of coin drift > 0",
                             "value": mean_ex,
                             "passed": (bool(support_pass) if support_pass is not None else None)},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
