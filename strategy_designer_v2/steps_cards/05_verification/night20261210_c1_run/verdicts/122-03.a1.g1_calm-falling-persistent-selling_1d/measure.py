import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    COMP = "down_share"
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

    def _raw_values(df):
        n = len(df)
        out = np.full(n, np.nan)
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            out = pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        elif "debug_info.components" in df.columns:
            vals = df["debug_info.components"].tolist()
            for i, v in enumerate(vals):
                d = _parse(v)
                if not isinstance(d, dict):
                    continue
                c = d.get(COMP)
                if isinstance(c, dict) and "last_history_value" in c:
                    try:
                        x = c["last_history_value"]
                        out[i] = float(x) if x is not None else np.nan
                    except Exception:
                        pass
                elif ("%s.last_history_value" % COMP) in d:
                    try:
                        out[i] = float(d["%s.last_history_value" % COMP])
                    except Exception:
                        pass
        # where not recorded, recompute from prices inside the window
        close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
        up = np.full(n, np.nan)
        up[1:] = (close[1:] > close[:-1]).astype(float)
        up[1:][np.isnan(close[1:]) | np.isnan(close[:-1])] = np.nan
        rec = pd.Series(up).rolling(20, min_periods=20).mean().to_numpy() - 0.5
        miss = np.isnan(out)
        out[miss] = rec[miss]
        return out

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_values(df)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            agree = active & np.isfinite(raw) & (raw < 0) & (fc < 0)
            n_agree += int(agree.sum())

    if n_active > 0:
        agreement = float(n_agree) / float(n_active)
    else:
        agreement = 1.0
    passed = bool(agreement >= 0.9)
    situation_check = {"agreement": float(agreement), "passed": passed}

    main_name = "OLS slope of 10-bar excess return on abs(forecast), falling calm short cases"
    threshold = "confirm: slope < 0 with t <= -2 and mean excess < 0, >= 30 cases; reject: slope > 0 with t >= +2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": situation_check,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on short side": int(n_agree)},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast have a majority of down closes over the "
                          "last 20 days (raw up-share minus 0.5 below 0) with a short forecast, as the Fidelity's situation requires.",
            "reading": "Situation taken as raw down_share value below 0 (down closes the majority of the last 20) with forecast below 0; regime left to the record's columns.",
        }

    # ---------- criterion ----------
    coin_rets = {}
    case_rows = []
    for coin, wins in bars.items():
        allr = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            trend = df["regime_trend"].astype(str).str.lower().to_numpy()
            agit = df["regime_agitation"].astype(str).str.lower().to_numpy()
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                allr.append(r)
                if trend[i] == "falling" and agit[i] == "calm" and np.isfinite(fc[i]) and fc[i] < 0:
                    day = ts.iloc[i]
                    dkey = str(day.date()) if pd.notna(day) else "%s_%s_%d" % (coin, w, i)
                    case_rows.append((coin, r, abs(float(fc[i])), dkey))
        if allr:
            coin_rets[coin] = float(np.mean(allr))

    xs, ys, days = [], [], []
    for coin, r, size, dkey in case_rows:
        if coin not in coin_rets:
            continue
        xs.append(size)
        ys.append(r - coin_rets[coin])
        days.append(dkey)
    x = np.array(xs, dtype=float)
    y = np.array(ys, dtype=float)
    n_cases = int(len(y))
    n_days = int(len(set(days)))

    slope = None
    tval = None
    mean_ex = float(np.mean(y)) if n_cases > 0 else None
    if n_cases >= 3 and np.var(x) > 0:
        X = np.column_stack([np.ones(n_cases), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ (X.T @ y)
        e = y - X @ beta
        meat = np.zeros((2, 2))
        groups = {}
        for i, d in enumerate(days):
            groups.setdefault(d, []).append(i)
        for d, idx in groups.items():
            s = X[idx].T @ e[idx]
            meat += np.outer(s, s)
        G = len(groups)
        k = 2
        if G > 1 and n_cases > k:
            corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - k))
        else:
            corr = 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        slope = float(beta[1])
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else 0.0
        if se > 0 and np.isfinite(se):
            tval = float(slope / se)

    sup_passed = None if mean_ex is None else bool(mean_ex < 0)
    supporting = {"name": "mean excess 10-bar return over cases below 0", "value": mean_ex, "passed": sup_passed}
    stat = {"name": "slope t, clustered by day", "value": tval} if tval is not None else None

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = "Fewer than 30 cases (%d) on the 10-bar grid in falling calm with a short forecast." % n_cases
    elif slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed (no spread in the short's size), so no confirm or reject rule is met."
    elif slope < 0 and tval <= -2:
        if mean_ex is not None and mean_ex < 0:
            status = "confirmed"
            decided = "Slope negative with t <= -2, mean excess return below 0, at least 30 cases."
        else:
            status = "inconclusive"
            decided = "A confirming slope (t <= -2) whose mean excess return is not below 0 is inconclusive."
    elif slope > 0 and tval >= 2:
        status = "rejected"
        decided = "Slope positive with t >= +2: larger down shares followed by relatively higher returns."
    else:
        status = "inconclusive"
        decided = "Slope with |t| < 2 is inconclusive."

    return {
        "status": status,
        "situation_check": situation_check,
        "main_measure": {"name": main_name, "value": slope, "statistic": stat, "threshold": threshold},
        "supporting_check": supporting,
        "counts": {"cases": n_cases, "days": n_days},
        "decided_by": decided,
        "reading": "Cases are grid bars (positions 0,10,20,... per window) with a full 10-bar forward return inside the window, the coin's mean 10-bar return is taken on the same grid over all its windows, and 'one day at a time' is read as a day-clustered standard error of the slope.",
    }
