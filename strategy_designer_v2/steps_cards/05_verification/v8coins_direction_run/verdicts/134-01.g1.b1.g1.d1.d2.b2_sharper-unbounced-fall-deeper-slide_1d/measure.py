import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    H = 20
    BAND = 2.0
    COMP = "sharp_fall"
    EPS = 1e-9

    def _parse(x):
        if isinstance(x, dict):
            return x
        if isinstance(x, str):
            try:
                return json.loads(x)
            except Exception:
                try:
                    return ast.literal_eval(x)
                except Exception:
                    return None
        return None

    def comp_value(df, cid, field):
        col = "debug_info.components.%s.%s" % (cid, field)
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, raw in enumerate(df["debug_info.components"].tolist()):
                d = _parse(raw)
                if not isinstance(d, dict):
                    continue
                c = d.get(cid)
                if isinstance(c, str):
                    c = _parse(c)
                if isinstance(c, dict) and field in c:
                    try:
                        out[i] = float(c[field])
                    except Exception:
                        pass
        return out

    def recompute_fall(close):
        s = pd.Series(close)
        r = s.pct_change()
        vol = r.rolling(20, min_periods=20).std()
        v = r / vol
        return v.shift(2).to_numpy(dtype=float)

    def fall_values(df, close):
        rec = comp_value(df, COMP, "last_history_value")
        rc = recompute_fall(close)
        return np.where(np.isfinite(rec), rec, rc)

    # ---------------- situation check ----------------
    n_active = 0
    n_agree = 0
    n_unverifiable = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            fall = fall_values(df, close)
            slide = np.full(len(df), np.nan)
            if len(df) > 2:
                slide[2:] = close[2:] / close[:-2] - 1.0
            for i in range(len(df)):
                if fc[i] == 0:
                    continue
                if not (np.isfinite(fall[i]) and np.isfinite(slide[i])):
                    n_unverifiable += 1
                    continue
                n_active += 1
                sit = (fall[i] <= -2.0 + EPS) and (slide[i] < 0.0)
                if sit and fc[i] < 0:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    main_name = "slope of short-signed drift-adjusted 20-bar return on fall size in usual moves"
    threshold = "confirm: slope > 0 with day-clustered t >= 2 and mean unusual move > 0; reject: slope < 0 with t <= -2"
    reading_base = ("Situation bars recomputed as fall (recorded sharp_fall raw value, else recomputed from closes with "
                    "ddof-1 std) <= -2 and close below the close two bars earlier, bars whose situation cannot be "
                    "evaluated inside the window are left out of the agreement; cases are the first short bet "
                    "(forecast deepening by >= 2 points from its lowest level since the last bet) per coin per 20-bar "
                    "grid cell counted from each window's first row, the coin's drift is the mean of its non-overlapping "
                    "20-bar returns on that same grid over all its windows, the slope is OLS with CR1 standard errors "
                    "clustered by calendar day, and the plan's 'fewer than 30 cases on distinct days' is applied as "
                    "the minimum count giving 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars of the situation on the short side": int(n_agree)},
            "decided_by": ("Only %.1f%% of the bars with a non-zero forecast are bars two days after a fall of 2 or "
                           "more usual moves with the close below the fall day's close and a short forecast, "
                           "under the 90%% required." % (100.0 * agreement)),
            "reading": reading_base,
        }

    # ---------------- cases ----------------
    xs, ys, days = [], [], []
    for coin, wins in bars.items():
        # coin drift over all windows, non-overlapping grid
        grid_rets = []
        prepared = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for p in range(0, len(df), H):
                if p + H < len(df) and np.isfinite(close[p]) and np.isfinite(close[p + H]) and close[p] > 0:
                    grid_rets.append(close[p + H] / close[p] - 1.0)
            prepared.append((df, close))
        if len(grid_rets) == 0:
            continue
        drift = float(np.mean(grid_rets))
        for df, close in prepared:
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            fall = fall_values(df, close)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce").dt.floor("D")
            ref = 0.0
            used_cells = set()
            for i in range(len(df)):
                f = fc[i]
                if f >= 0:
                    ref = 0.0
                    continue
                m = -f
                is_bet = (m - ref) >= BAND - EPS
                if is_bet:
                    ref = m
                else:
                    ref = min(ref, m)
                    continue
                cell = i // H
                if cell in used_cells:
                    continue
                used_cells.add(cell)
                if i + H >= len(df):
                    continue
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0):
                    continue
                if not np.isfinite(fall[i]):
                    continue
                ret = close[i + H] / close[i] - 1.0
                y = -(ret - drift)
                xs.append(-float(fall[i]))
                ys.append(float(y))
                days.append(ts.iloc[i])

    n_cases = len(xs)
    n_days = len(set([d for d in days if pd.notna(d)]))
    counts = {"cases": int(n_cases), "cases on distinct days": int(n_days)}
    sit_out = {"agreement": (None if agreement is None else float(agreement)), "passed": True}

    if n_days < 30:
        return {
            "status": "not observable",
            "situation_check": sit_out,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "mean short-signed unusual move > 0",
                                 "value": (float(np.mean(ys)) if n_cases else None), "passed": None},
            "counts": counts,
            "decided_by": "Fewer than 30 cases on distinct days (%d), the plan's minimum." % n_days,
            "reading": reading_base,
        }

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    X = np.column_stack([np.ones_like(x), x])
    XtX_inv = np.linalg.pinv(X.T @ X)
    beta = XtX_inv @ X.T @ y
    resid = y - X @ beta
    day_keys = pd.Series(days).astype(str).to_numpy()
    meat = np.zeros((2, 2))
    groups = pd.unique(day_keys)
    for g in groups:
        idx = day_keys == g
        s = X[idx].T @ resid[idx]
        meat += np.outer(s, s)
    G = len(groups)
    N, K = X.shape
    corr = (G / (G - 1.0)) * ((N - 1.0) / (N - K)) if (G > 1 and N > K) else np.nan
    V = corr * XtX_inv @ meat @ XtX_inv
    slope = float(beta[1])
    se = float(np.sqrt(V[1, 1])) if np.isfinite(V[1, 1]) and V[1, 1] > 0 else np.nan
    t = float(slope / se) if np.isfinite(se) and se > 0 else float("nan")
    mean_unusual = float(np.mean(y))
    support_pass = bool(mean_unusual > 0)

    if np.isfinite(t) and slope > 0 and t >= 2:
        if support_pass:
            status = "confirmed"
            decided = "Confirm: the slope is positive with t >= 2 and the mean short-signed unusual move is above 0."
        else:
            status = "inconclusive"
            decided = "Inconclusive: the slope has t >= 2 but the mean short-signed unusual move is at or below 0."
    elif np.isfinite(t) and slope < 0 and t <= -2:
        status = "rejected"
        decided = "Reject: the slope is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "Inconclusive: the slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": sit_out,
        "main_measure": {"name": main_name,
                         "value": slope,
                         "statistic": {"name": "OLS slope t, clustered by day",
                                       "value": (t if np.isfinite(t) else None)},
                         "threshold": threshold},
        "supporting_check": {"name": "mean short-signed unusual move > 0",
                             "value": mean_unusual, "passed": support_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading_base,
    }
