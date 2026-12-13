import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    COMP = "drop20"
    MIN_CASES = 30
    MIN_DAYS = 20

    def _parse(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            try:
                d = json.loads(v)
                return d if isinstance(d, dict) else None
            except Exception:
                return None
        return None

    def _raw_component(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].to_numpy()):
                d = _parse(v)
                if not d:
                    continue
                c = d.get(COMP)
                if isinstance(c, dict) and c.get("last_history_value") is not None:
                    try:
                        out[i] = float(c["last_history_value"])
                    except Exception:
                        pass
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_component(df)
            # where the component is not recorded, recompute the 20-bar return from prices (inside the window)
            rec = np.full(len(df), np.nan)
            if len(df) > 20:
                rec[20:] = close[20:] / close[:-20] - 1.0
            raw = np.where(np.isnan(raw), rec, raw)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            situ = np.isfinite(raw) & (raw < 0)
            n_agree += int((active & situ & (fc < 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "slope of the 10-bar short-side excess return on |forecast|"
    main_thr = "confirm: slope > 0 with day-clustered t >= 2 and weighted mean > 0; reject: slope < 0 with t <= -2"
    sup_name = "|forecast|-weighted mean short-side excess return > 0"
    reading = ("Situation = a recorded (or price-recomputed) 20-day return below 0 with a negative forecast; "
               "the coin's mean 10-bar return is taken on the non-overlapping grid (positions 0,10,20,...) of all its "
               "windows pooled; the slope is OLS with intercept and its t uses a day-clustered standard error "
               "(per-day sums of x-deviation times residual, G/(G-1) correction); a day is the UTC date of the case bar; "
               "below the plan's minimum counts the status is 'not observable' as the workflow prescribes.")

    if n_active > 0 and not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of the active bars are bars where the coin is below its close of 20 days "
                           "ago with a short forecast: the config's forecast does not short the plan's 20-day drop."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for p in range(0, n, H):
                if p + H >= n:
                    break
                c0, c1 = close[p], close[p + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_grid_rets.append(r)
                if np.isfinite(fc[p]) and fc[p] < 0:
                    coin_cases.append((r, abs(fc[p]), ts.iloc[p].strftime("%Y-%m-%d")))
        if not coin_grid_rets:
            continue
        mu = float(np.mean(coin_grid_rets))
        for r, af, day in coin_cases:
            rows.append((-(r - mu), af, day))

    n_cases = len(rows)
    days = sorted(set(r[2] for r in rows))
    n_days = len(days)
    counts = {"cases": int(n_cases), "distinct days": int(n_days)}
    sit = {"agreement": (float(agreement) if agreement is not None else None), "passed": passed}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        return {
            "status": "not observable",
            "situation_check": sit,
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": {"name": sup_name, "value": None, "passed": None},
            "counts": counts,
            "decided_by": ("The plan's minimum of 30 cases on at least 20 distinct days is not reached "
                           "(%d cases on %d days)." % (n_cases, n_days)),
            "reading": reading,
        }

    y = np.array([r[0] for r in rows], dtype=float)
    x = np.array([r[1] for r in rows], dtype=float)
    d = np.array([r[2] for r in rows])

    wmean = float(np.sum(y * x) / np.sum(x)) if np.sum(x) > 0 else None
    sup_pass = bool(wmean is not None and wmean > 0)

    xd = x - x.mean()
    sxx = float(np.sum(xd ** 2))
    slope = None
    tstat = None
    if sxx > 0:
        slope = float(np.sum(xd * (y - y.mean())) / sxx)
        intercept = y.mean() - slope * x.mean()
        e = y - intercept - slope * x
        s = pd.Series(xd * e).groupby(d).sum().to_numpy()
        G = len(s)
        var = float(np.sum(s ** 2)) / sxx ** 2
        if G > 1:
            var *= G / (G - 1.0)
        se = np.sqrt(var)
        tstat = float(slope / se) if se > 0 else None

    if slope is None or tstat is None:
        status = "inconclusive"
        decided = "The slope or its t cannot be computed (no spread in |forecast| or zero standard error): inconclusive."
    elif slope > 0 and tstat >= 2 and sup_pass:
        status = "confirmed"
        decided = "Confirm: the slope is positive with t >= 2 and the |forecast|-weighted mean excess return is above 0."
    elif slope < 0 and tstat <= -2:
        status = "rejected"
        decided = "Reject: the slope is negative with t <= -2."
    elif slope > 0 and tstat >= 2:
        status = "inconclusive"
        decided = "Inconclusive: a confirming slope (t >= 2) with a weighted mean at or below 0."
    else:
        status = "inconclusive"
        decided = "Inconclusive: the slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "day-clustered t of the OLS slope", "value": tstat} if tstat is not None else None),
            "threshold": main_thr,
        },
        "supporting_check": {"name": sup_name, "value": wmean, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
