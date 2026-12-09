import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    COMP = "fall_age"
    MIN_CASES = 100
    MIN_DAYS = 50

    def _raw_component(df):
        """Raw value (last_history_value) of the strategy component, NaN where not recorded."""
        flat = f"debug_info.components.{COMP}.last_history_value"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" not in df.columns:
            return out
        for i, cell in enumerate(df["debug_info.components"].to_numpy()):
            d = cell
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    try:
                        import ast
                        d = ast.literal_eval(d)
                    except Exception:
                        d = None
            if isinstance(d, dict) and COMP in d and isinstance(d[COMP], dict):
                v = d[COMP].get("last_history_value")
                try:
                    out[i] = float(v)
                except (TypeError, ValueError):
                    pass
        return out

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin in sorted(bars):
        for w in sorted(bars[coin]):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_component(df)
            active = np.isfinite(fc) & (fc != 0)
            # situation: close has stayed below its 200-day mean (component reads -n < 0); side: short
            situ = np.isfinite(raw) & (raw < 0)
            n_active += int(active.sum())
            n_agree += int((active & situ & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of 10-bar excess return on forecast"
    threshold = "confirm: slope > 0 with day-clustered t >= 2 (and oldest-minus-youngest third < 0); reject: slope < 0 with t <= -2"
    sup_name = "mean excess 10-bar return, largest-|forecast| third minus smallest third"

    if not passed:
        return {
            "status": "mismatch" if n_active > 0 else "not observable",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": 0, "distinct days": 0, "active bars": n_active},
            "decided_by": ("fewer than 90% of the active bars are short bars with the close below its 200-day mean "
                           "(component fall_age negative)") if n_active > 0 else
                          "no bar has a non-zero forecast, so no case exists",
            "reading": "Situation = recorded fall_age raw value < 0 on the bar, expected side short; a bar with the raw value not recorded counts as not in the situation.",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin in sorted(bars):
        coin_rets = []
        coin_cases = []
        for w in sorted(bars[coin]):
            df = bars[coin][w]
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            days = ts.dt.floor("D").astype("int64").to_numpy()
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] != 0:
                    coin_cases.append((r, fc[i], days[i]))
        if not coin_rets:
            continue
        drift = float(np.mean(coin_rets))
        for r, f, d in coin_cases:
            rows.append((r - drift, f, d))

    n_cases = len(rows)
    y = np.array([r[0] for r in rows], dtype=float)
    x = np.array([r[1] for r in rows], dtype=float)
    d = np.array([r[2] for r in rows])
    n_days = int(len(np.unique(d))) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}

    slope = None
    tval = None
    if n_cases >= 3 and np.var(x) > 0:
        X = np.column_stack([np.ones(n_cases), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        resid = y - X @ beta
        meat = np.zeros((2, 2))
        uniq = np.unique(d)
        for g in uniq:
            m = d == g
            s = X[m].T @ resid[m]
            meat += np.outer(s, s)
        G = len(uniq)
        K = 2
        corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - K)) if G > 1 else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        slope = float(beta[1])
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        tval = float(slope / se) if np.isfinite(se) and se > 0 else None

    sup_val = None
    sup_pass = None
    if n_cases >= 3:
        order = np.argsort(np.abs(x), kind="mergesort")
        parts = np.array_split(order, 3)
        low, high = parts[0], parts[-1]
        if len(low) and len(high):
            sup_val = float(np.mean(y[high]) - np.mean(y[low]))
            sup_pass = bool(sup_val < 0)

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = f"The plan's minimum of {MIN_CASES} cases on {MIN_DAYS} distinct days is not reached ({n_cases} cases, {n_days} days)."
    elif slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope or its clustered t cannot be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tval >= 2:
        if sup_pass:
            status = "confirmed"
            decided = "Confirm: the slope is positive with t >= 2 and the oldest-minus-youngest third difference is below 0."
        else:
            status = "inconclusive"
            decided = "Inconclusive: a confirming slope (positive, t >= 2) whose supporting check (oldest minus youngest below 0) fails."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "Reject: the slope is negative with t <= -2 (older falling states fall less than younger ones)."
    else:
        status = "inconclusive"
        decided = "Inconclusive: the slope's day-clustered t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "t with errors clustered by day", "value": tval} if tval is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {"name": sup_name, "value": sup_val, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": ("Cases are bars at positions 0,10,20,... of each window with a non-zero forecast and a full 10-bar forward "
                    "return inside the window, the coin's mean 10-bar return is taken on that same grid over all its windows, "
                    "the slope is OLS with an intercept and a CR1 day-clustered t, the thirds split the cases sorted by |forecast| "
                    "into three near-equal groups, and a shortfall of the minimum counts is reported as not observable."),
    }
