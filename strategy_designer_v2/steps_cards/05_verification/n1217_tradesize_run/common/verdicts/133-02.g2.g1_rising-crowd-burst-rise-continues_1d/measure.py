import json
import ast
import numpy as np
import pandas as pd

H = 10
BAND = 2.0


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


def _component(df, cid, key="last_history_value"):
    flat = f"debug_info.components.{cid}.{key}"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
    out = np.full(len(df), np.nan)
    if "debug_info.components" in df.columns:
        for i, v in enumerate(df["debug_info.components"].to_numpy()):
            d = _parse(v)
            if isinstance(d, dict) and isinstance(d.get(cid), dict):
                try:
                    x = d[cid].get(key)
                    out[i] = float(x) if x is not None else np.nan
                except Exception:
                    pass
    return out


def _situation_values(df):
    close = pd.to_numeric(df["close"], errors="coerce").astype(float)
    rise = (close / close.shift(3) - 1.0).to_numpy()
    cnt_rec = _component(df, "count_excess")
    size_rec = _component(df, "size_shortfall")
    # fallback recomputation from the record's own columns, within the window
    if "trade_count" in df.columns:
        tc = pd.to_numeric(df["trade_count"], errors="coerce").astype(float)
        vol = pd.to_numeric(df["volume"], errors="coerce").astype(float)
        prior = tc.shift(1).rolling(30, min_periods=30).mean()
        cnt_fb = (tc / prior - 1.0).to_numpy()
        s3 = vol.rolling(3, min_periods=3).sum() / tc.rolling(3, min_periods=3).sum()
        s30 = vol.rolling(30, min_periods=30).sum() / tc.rolling(30, min_periods=30).sum()
        size_fb = (s3 / s30 - 1.0).replace([np.inf, -np.inf], np.nan).to_numpy()
    else:
        cnt_fb = np.full(len(df), np.nan)
        size_fb = np.full(len(df), np.nan)
    cnt = np.where(np.isfinite(cnt_rec), cnt_rec, cnt_fb)
    size = np.where(np.isfinite(size_rec), size_rec, size_fb)
    return rise, cnt, size


def _bets(f):
    bets = np.zeros(len(f), dtype=bool)
    prev_side = 0
    low = 0.0
    for i, x in enumerate(f):
        if not np.isfinite(x) or x == 0:
            prev_side = 0
            low = 0.0
            continue
        side = 1 if x > 0 else -1
        if side != prev_side:
            low = 0.0
            prev_side = side
        mag = abs(x)
        if mag - low >= BAND:
            bets[i] = True
            low = mag
        else:
            low = min(low, mag)
    return bets


def measure(bars):
    # ---------- situation check ----------
    n_active = 0
    n_eval = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            active = np.isfinite(f) & (f != 0)
            if not active.any():
                continue
            rise, cnt, size = _situation_values(df)
            ok = np.isfinite(rise) & np.isfinite(cnt) & np.isfinite(size)
            sit = ok & (rise > 0) & (cnt > 0) & (size < 0)
            n_active += int(active.sum())
            ev = active & ok
            n_eval += int(ev.sum())
            n_agree += int((ev & sit & (f > 0)).sum())
    agreement = (n_agree / n_eval) if n_eval > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    reading = ("Situation checked on active bars where the 3-day return (from closes in the window) and the recorded "
               "count/size raw values (recomputed from trade_count and volume when missing) are all computable, expected side long; "
               "cases are all bets (forecast rises of >= 2 on its side) taken at the first bet of each 10-bar grid cell of each window, "
               "not filtered on regime_trend since the criterion does not ask it; the coin's mean 10-bar return is taken on the same "
               "non-overlapping grid over all its windows; the t uses per-day summed deviations (clustered standard error); "
               "the supporting check compares cases strictly above vs strictly below the median forecast.")

    threshold = "confirm: mean > 0 with t >= 2 and check passes; reject: mean < 0 with t <= -2; at least 30 cases on 30 distinct days"
    mm_name = "mean excess 10-bar return of cases over the coin's mean 10-bar return"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars checked": int(n_eval)},
            "decided_by": (f"Only {agreement:.1%} of active bars are long bars of the plan's situation (3-day rise > 0, trade count "
                           "above its prior 30-day mean, 3-day trade size below its 30-day norm); 90% is needed."),
            "reading": reading,
        }

    # ---------- coin drift ----------
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    rets.append(c[p + H] / c[p] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------- cases ----------
    xs, fs, days = [], [], []
    for coin, wins in bars.items():
        if not np.isfinite(drift.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            b = _bets(f)
            n = len(df)
            for start in range(0, n, H):
                idx = np.where(b[start:min(start + H, n)])[0]
                if len(idx) == 0:
                    continue
                t = start + int(idx[0])
                if t + H >= n or not (np.isfinite(c[t]) and np.isfinite(c[t + H]) and c[t] > 0):
                    continue
                side = 1.0 if f[t] > 0 else -1.0
                r = c[t + H] / c[t] - 1.0
                xs.append(side * (r - drift[coin]))
                fs.append(float(f[t]))
                days.append(ts.iloc[t].normalize())
    xs = np.array(xs, dtype=float)
    fs = np.array(fs, dtype=float)
    n_cases = int(len(xs))
    n_days = int(len(set(days)))
    counts = {"cases": n_cases, "distinct days": n_days}

    mean = float(np.mean(xs)) if n_cases > 0 else None
    tval = None
    if n_cases > 1 and n_days > 1:
        dev = pd.Series(xs - mean).groupby(pd.Index(days)).sum().to_numpy()
        g = len(dev)
        se = np.sqrt(g / (g - 1.0) * np.sum(dev ** 2)) / n_cases
        tval = float(mean / se) if se > 0 else None

    sup = None
    sup_pass = None
    if n_cases > 0:
        med = np.median(fs)
        above = xs[fs > med]
        below = xs[fs < med]
        if len(above) > 0 and len(below) > 0:
            diff = float(np.mean(above) - np.mean(below))
            sup_pass = bool(diff >= 0)
            sup = diff
    supporting = {"name": "mean excess return above-median forecast minus below-median", "value": sup, "passed": sup_pass}

    main = {"name": mm_name, "value": mean,
            "statistic": ({"name": "t of the mean, cases summed per day", "value": tval} if tval is not None else None),
            "threshold": threshold}
    sc = {"agreement": (float(agreement) if agreement is not None else None), "passed": True}

    if n_cases < 30 or n_days < 30:
        status = "not observable"
        decided = f"The plan's minimum of 30 cases on 30 distinct days is not reached ({n_cases} cases on {n_days} days)."
    elif tval is None:
        status = "inconclusive"
        decided = "The t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean > 0 and tval >= 2 and sup_pass is True:
        status = "confirmed"
        decided = "The mean excess 10-bar return is above 0 with t >= 2 and the supporting check passes."
    elif mean < 0 and tval <= -2:
        status = "rejected"
        decided = "The mean excess 10-bar return is below 0 with t <= -2."
    elif mean > 0 and tval >= 2:
        status = "inconclusive"
        decided = "A confirming t with a failed supporting check is inconclusive."
    else:
        status = "inconclusive"
        decided = "The t is between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": sc,
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
