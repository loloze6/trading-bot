import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    H = 2
    BAND = 2.0
    MIN_CASES = 30

    def _parse_cell(x):
        if isinstance(x, dict):
            return x
        if isinstance(x, str) and x.strip():
            try:
                return json.loads(x)
            except Exception:
                try:
                    v = ast.literal_eval(x)
                    return v if isinstance(v, dict) else None
                except Exception:
                    return None
        return None

    def _component_raw(df, cid):
        col = "debug_info.components.%s.last_history_value" % cid
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").astype(float)
        if "debug_info.components" in df.columns:
            vals = []
            for cell in df["debug_info.components"].values:
                d = _parse_cell(cell)
                v = np.nan
                if d is not None and isinstance(d.get(cid), dict):
                    try:
                        v = float(d[cid].get("last_history_value"))
                    except Exception:
                        v = np.nan
                vals.append(v)
            return pd.Series(vals, index=df.index, dtype=float)
        return pd.Series(np.nan, index=df.index, dtype=float)

    # ---------- situation check ----------
    n_active_checked = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        for w, df0 in wins.items():
            if df0 is None or len(df0) == 0:
                continue
            df = df0.reset_index(drop=True).copy()
            df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float)
            high = pd.to_numeric(df["high"], errors="coerce").astype(float)
            low = pd.to_numeric(df["low"], errors="coerce").astype(float)
            vol = pd.to_numeric(df["volume"], errors="coerce").astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float)
            prepared[(coin, w)] = (df, close, fc)

            light_raw = _component_raw(df, "lightness")      # vol ratio - 1
            near_raw = _component_raw(df, "near_high")        # close location in range
            # price fallbacks where components are not recorded
            prior_mean = vol.shift(1).rolling(20, min_periods=20).mean()
            ratio_px = vol / prior_mean.replace(0, np.nan)
            rng = (high - low).replace(0, np.nan)
            loc_px = (close - low) / rng

            light_val = light_raw.where(light_raw.notna(), ratio_px - 1.0)
            loc_val = near_raw.where(near_raw.notna(), loc_px)
            day_move = close / close.shift(1) - 1.0

            determinable = light_val.notna() & loc_val.notna() & day_move.notna()
            sit = (day_move > 0) & (light_val < 0) & (loc_val >= 0.75)
            active = fc.notna() & (fc != 0)
            chk = active & determinable
            n_active_checked += int(chk.sum())
            n_agree += int((chk & sit & (fc < 0)).sum())

    if n_active_checked > 0:
        agreement = n_agree / n_active_checked
        passed = agreement >= 0.90
    else:
        agreement = None
        passed = True

    reading = ("Situation bars use the recorded lightness/near_high raw values (price recomputation where missing) "
               "and the day move from closes, bars whose prior close is not in the window being left out of the check; "
               "a case is the first short bet (rise of the short forecast by >=2 from its lowest level since the last bet, "
               "reset at flat or side change) in each 2-bar grid cell, its return taken from that bet bar's close over 2 bars "
               "within the window; the drift is the coin's mean 2-bar return on the grid over all its windows; the t clusters "
               "cases by UTC day with a D/(D-1) correction; the gradient splits cases strictly above and strictly below the "
               "median absolute forecast.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"cases": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars of the plan's situation "
                           "(up day, volume below the prior 20-day mean, close in the top quarter of the range)."),
            "reading": reading,
        }

    # ---------- drift per coin ----------
    drift = {}
    for coin in bars.keys():
        rets = []
        for (c, w), (df, close, fc) in prepared.items():
            if c != coin:
                continue
            cv = close.values
            for i in range(0, len(cv) - H, H):
                a, b = cv[i], cv[i + H]
                if np.isfinite(a) and np.isfinite(b) and a != 0:
                    rets.append(b / a - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------- cases ----------
    cases = []  # (day, unusual, absfc)
    for (coin, w), (df, close, fc) in prepared.items():
        fv = fc.fillna(0.0).values
        cv = close.values
        n = len(fv)
        bet = np.zeros(n, dtype=bool)
        ref = 0.0
        prev_side = 0
        for i in range(n):
            f = fv[i]
            side = -1 if f < 0 else (1 if f > 0 else 0)
            if side != -1:
                ref = 0.0
                prev_side = side
                continue
            if prev_side != -1:
                ref = 0.0
            s = -f
            if s - ref >= BAND - 1e-12:
                bet[i] = True
                ref = s
            else:
                ref = min(ref, s)
            prev_side = -1
        d = drift.get(coin, np.nan)
        if not np.isfinite(d):
            continue
        for start in range(0, n, H):
            idx = [j for j in range(start, min(start + H, n)) if bet[j]]
            if not idx:
                continue
            t = idx[0]
            if t + H >= n:
                continue
            a, b = cv[t], cv[t + H]
            if not (np.isfinite(a) and np.isfinite(b)) or a == 0:
                continue
            r = b / a - 1.0
            unusual = -(r - d)
            day = df["timestamp"].iloc[t].floor("D")
            cases.append((day, unusual, abs(fv[t])))

    n_cases = len(cases)
    n_days = len(set(c[0] for c in cases))
    counts = {"cases": int(n_cases), "days": int(n_days)}
    threshold = "confirm: mean > 0 with t >= 2 over >= 30 cases and gradient passes; reject: mean < 0 with t <= -2 over >= 30 cases"
    mm_name = "mean unusual 2-bar move in the short direction against the coin's normal drift"

    if n_cases < MIN_CASES:
        mean_val = float(np.mean([c[1] for c in cases])) if cases else None
        return {
            "status": "not observable",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
            "main_measure": {"name": mm_name, "value": mean_val, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "The plan's minimum of 30 cases is not reached (%d cases)." % n_cases,
            "reading": reading,
        }

    vals = np.array([c[1] for c in cases], dtype=float)
    absf = np.array([c[2] for c in cases], dtype=float)
    days = [c[0] for c in cases]
    mean = float(vals.mean())
    dev = pd.Series(vals - mean).groupby(pd.Series(days)).sum().values
    D = len(dev)
    var_mean = float(np.sum(dev ** 2)) / (n_cases ** 2)
    if D > 1:
        var_mean *= D / (D - 1.0)
    se = np.sqrt(var_mean)
    tstat = float(mean / se) if se > 0 else (float("inf") if mean > 0 else (float("-inf") if mean < 0 else 0.0))

    med = float(np.median(absf))
    hi = vals[absf > med]
    lo = vals[absf < med]
    if len(hi) > 0 and len(lo) > 0:
        grad = float(hi.mean() - lo.mean())
        grad_pass = bool(grad >= 0)
    else:
        grad = None
        grad_pass = None

    if mean > 0 and tstat >= 2 and grad_pass is True:
        status = "confirmed"
        decided = "The mean unusual move is positive with t >= 2 over at least 30 cases, and the gradient check passes."
    elif mean < 0 and tstat <= -2:
        status = "rejected"
        decided = "The mean unusual move is negative with t <= -2 over at least 30 cases."
    elif tstat >= 2:
        status = "inconclusive"
        decided = "The t is 2 or more but the gradient check fails, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {
            "name": mm_name,
            "value": mean,
            "statistic": {"name": "t of the mean, cases clustered by day", "value": tstat},
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "gradient: mean unusual move above median |forecast| minus below median",
            "value": grad,
            "passed": grad_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
