import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    COMP = "down_vol_share"

    def _parse(cell):
        if isinstance(cell, dict):
            return cell
        if isinstance(cell, str) and cell.strip():
            try:
                v = json.loads(cell)
                return v if isinstance(v, dict) else None
            except Exception:
                return None
        return None

    def _raw_component(df):
        col = "debug_info.components.%s.last_history_value" % COMP
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, cell in enumerate(df["debug_info.components"].tolist()):
                d = _parse(cell)
                if d is None:
                    continue
                c = d.get(COMP)
                if isinstance(c, dict):
                    v = c.get("last_history_value")
                    try:
                        out[i] = float(v)
                    except (TypeError, ValueError):
                        pass
        return out

    def _down_share_centred(close, vol, period=10):
        n = len(close)
        out = np.full(n, np.nan)
        down = np.zeros(n, dtype=bool)
        down[1:] = close[1:] < close[:-1]
        for t in range(period, n):
            sl = slice(t - period + 1, t + 1)
            tot = np.nansum(vol[sl])
            if tot > 0:
                out[t] = np.nansum(vol[sl][down[sl]]) / tot - 0.5
        return out

    # ---------- 1. situation check ----------
    active_total = 0
    active_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            vol = pd.to_numeric(df["volume"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            n = len(df)
            # 10-day return from prices, inside the window
            ret10 = np.full(n, np.nan)
            if n > 10:
                ret10[10:] = close[10:] / close[:-10] - 1.0
            reg = df["regime"].astype(str).to_numpy() if "regime" in df.columns else np.array([""] * n)
            ret_up = np.where(np.isnan(ret10), reg == "trending", ret10 > 0)
            raw = _raw_component(df)
            rec = _down_share_centred(close, vol, 10)
            share = np.where(np.isnan(raw), rec, raw)
            for t in range(n):
                if fc[t] == 0:
                    continue
                active_total += 1
                s = share[t]
                in_sit = bool(ret_up[t]) and (not np.isnan(s)) and s > 0
                if in_sit and fc[t] < 0:
                    active_agree += 1

    agreement = (active_agree / active_total) if active_total > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "|forecast|-weighted mean excess 5-bar fall (negated return minus coin mean), non-overlapping grid"
    threshold = "> 0 with t >= 2 over at least 30 cases on at least 20 days (confirm); < 0 with t <= -2 (reject)"
    reading = ("10-day return taken as close[t]/close[t-10]-1 inside the window (the detector's 'trending' slot on a window's first 10 bars), "
               "the share from the recorded raw value (recomputed from prices where missing); the t is the weighted mean over its standard error "
               "with weighted deviations summed per UTC day; the supporting check compares unweighted mean excess falls of cases with "
               "|forecast| strictly above vs strictly below the median, failing if either group is empty.")

    if active_total == 0 or not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"cases": 0, "distinct days": 0},
            "decided_by": ("no active bars in the record" if active_total == 0 else
                           "fewer than 90% of the bars with a forecast are short bars with a 10-day return up and down-day volume share above half"),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    xs, ws, days, absf = [], [], [], []
    for coin, wins in bars.items():
        grid_rets = []
        cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for t in range(0, n, H):
                if t + H >= n:
                    break
                if not (np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] > 0):
                    continue
                r = close[t + H] / close[t] - 1.0
                grid_rets.append(r)
                if np.isfinite(fc[t]) and fc[t] < 0:
                    cases.append((r, abs(fc[t]), ts.iloc[t].strftime("%Y-%m-%d")))
        if not grid_rets:
            continue
        mu = float(np.mean(grid_rets))
        for r, a, d in cases:
            xs.append(-(r - mu))
            ws.append(a)
            days.append(d)
            absf.append(a)

    xs = np.array(xs, dtype=float)
    ws = np.array(ws, dtype=float)
    n_cases = int(len(xs))
    n_days = int(len(set(days)))

    value = None
    tstat = None
    if n_cases > 0 and ws.sum() > 0:
        value = float(np.sum(ws * xs) / np.sum(ws))
        contrib = ws * (xs - value) / np.sum(ws)
        per_day = pd.Series(contrib).groupby(pd.Series(days)).sum().to_numpy()
        D = len(per_day)
        if D > 1:
            var = float(np.sum(per_day ** 2)) * D / (D - 1)
            if var > 0:
                tstat = float(value / np.sqrt(var))

    sup_val, sup_pass = None, None
    if n_cases > 0:
        med = float(np.median(absf))
        a = np.array(absf)
        hi = xs[a > med]
        lo = xs[a < med]
        if len(hi) > 0 and len(lo) > 0:
            sup_val = float(np.mean(hi) - np.mean(lo))
            sup_pass = bool(sup_val > 0)
        else:
            sup_pass = False

    counts = {"cases": n_cases, "distinct days": n_days}

    if n_cases < 30 or n_days < 20:
        status = "not observable"
        decided = "Fewer than the minimum 30 grid cases with a short position on at least 20 distinct days (%d cases, %d days)." % (n_cases, n_days)
    elif value is not None and tstat is not None and value > 0 and tstat >= 2 and sup_pass:
        status = "confirmed"
        decided = "The weighted mean excess fall is > 0 with t >= 2 over at least 30 cases, and the supporting check passes."
    elif value is not None and tstat is not None and value < 0 and tstat <= -2:
        status = "rejected"
        decided = "The weighted mean excess fall is < 0 with t <= -2 over at least 30 cases."
    elif value is not None and tstat is not None and value > 0 and tstat >= 2:
        status = "inconclusive"
        decided = "A confirming t where the supporting check fails is inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, so the result is inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": {
            "name": main_name,
            "value": value,
            "statistic": ({"name": "t of the weighted mean, deviations summed per day", "value": tstat}
                          if tstat is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean excess fall, |forecast| above median minus below median",
            "value": sup_val,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
