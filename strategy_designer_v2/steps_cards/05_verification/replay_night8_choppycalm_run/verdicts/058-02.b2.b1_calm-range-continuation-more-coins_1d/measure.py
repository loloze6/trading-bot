import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    PERIOD = 20
    COMP = "range_pos"

    def _parse_components(v):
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

    def _raw_from_record(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].to_numpy()):
                d = _parse_components(v)
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, dict):
                        x = c.get("last_history_value")
                        try:
                            out[i] = float(x)
                        except Exception:
                            pass
        return out

    def _raw_from_prices(df):
        hi = df["high"].astype(float).rolling(PERIOD, min_periods=PERIOD).max()
        lo = df["low"].astype(float).rolling(PERIOD, min_periods=PERIOD).min()
        c = df["close"].astype(float)
        rng = hi - lo
        val = (2.0 * (c - lo) / rng - 1.0) * 20.0
        val[rng <= 0] = 0.0
        return val.to_numpy(dtype=float)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_from_record(df)
            rp = _raw_from_prices(df)
            raw = np.where(np.isfinite(raw), raw, rp)
            active = np.isfinite(f) & (f != 0)
            n_active += int(active.sum())
            ok = active & np.isfinite(raw) & (np.sign(raw) == np.sign(f)) & (raw != 0)
            n_agree += int(ok.sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of the excess 5-bar forward return on the forecast (non-overlapping grid, nonzero forecast)"
    thr = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive; at least 100 grid cases over at least 50 distinct days"
    reading = ("The situation holds on every bar and the expected side is the sign of the raw range position "
               "(last_history_value, recomputed from 20-bar highs/lows within the window where missing; a raw value of 0 counts as no side); "
               "the coin's mean 5-bar return is taken on the same non-overlapping grid over all its windows and bars; "
               "the slope is a one-variable OLS slope with intercept and its t uses day-clustered errors "
               "(score deviations summed per UTC day, G/(G-1) correction); the plan's minimum counts give 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a nonzero forecast have the forecast's sign equal to the sign "
                           "of the close's position in its 20-day range (long above the middle, short below), as the Fidelity requires."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                r = c[i + H] / c[i] - 1.0
                coin_rets.append(r)
                if np.isfinite(f[i]) and f[i] != 0:
                    coin_rows.append((ts.iloc[i].strftime("%Y-%m-%d"), float(f[i]), r))
        if len(coin_rets) == 0:
            continue
        mu = float(np.mean(coin_rets))
        for d, x, r in coin_rows:
            rows.append((d, x, r - mu))

    n_cases = len(rows)
    days = sorted(set(r[0] for r in rows))
    n_days = len(days)
    counts = {"grid cases with a nonzero forecast": int(n_cases), "distinct days": int(n_days)}

    slope = None
    tval = None
    if n_cases >= 3:
        d = np.array([r[0] for r in rows])
        x = np.array([r[1] for r in rows], dtype=float)
        y = np.array([r[2] for r in rows], dtype=float)
        xm = x - x.mean()
        sxx = float(np.sum(xm * xm))
        if sxx > 0:
            b = float(np.sum(xm * (y - y.mean())) / sxx)
            a = float(y.mean() - b * x.mean())
            e = y - a - b * x
            sc = pd.Series(xm * e).groupby(d).sum().to_numpy(dtype=float)
            G = len(sc)
            var = float(np.sum(sc ** 2)) / (sxx ** 2)
            if G > 1:
                var *= G / (G - 1.0)
            slope = b
            if var > 0:
                tval = float(b / np.sqrt(var))

    stat = {"name": "slope t, day-clustered", "value": tval} if tval is not None else None
    mm = {"name": main_name, "value": slope, "statistic": stat, "threshold": thr}

    if n_cases < 100 or n_days < 50:
        status = "not observable"
        decided = ("The plan's minimum of 100 grid cases with a nonzero forecast over at least 50 distinct days "
                   "is not reached (%d cases, %d days)." % (n_cases, n_days))
    elif slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope or its t could not be computed (no spread in the forecast or zero error), so neither rule is met."
    elif slope > 0 and tval >= 2:
        status = "confirmed"
        decided = "Confirm rule: the slope is positive with t >= 2."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "Reject rule: the slope is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: the slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": mm,
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
