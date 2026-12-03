import json
import numpy as np
import pandas as pd


def _component_raw(df, comp_id="ma_dist"):
    """Raw value (last_history_value) of a strategy component, NaN where not recorded."""
    flat = f"debug_info.components.{comp_id}.last_history_value"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
    out = np.full(len(df), np.nan)
    if "debug_info.components" not in df.columns:
        return out
    for i, v in enumerate(df["debug_info.components"].to_numpy()):
        d = v
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                d = None
        if isinstance(d, dict):
            c = d.get(comp_id)
            if isinstance(c, str):
                try:
                    c = json.loads(c)
                except Exception:
                    c = None
            if isinstance(c, dict):
                val = c.get("last_history_value")
                try:
                    out[i] = float(val)
                except (TypeError, ValueError):
                    pass
    return out


def measure(bars):
    H = 5
    MIN_CASES = 100
    MIN_DAYS = 30

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            close = pd.to_numeric(df["close"], errors="coerce").astype(float)
            raw = _component_raw(df, "ma_dist")
            # fallback from prices where the component is not recorded
            sma = close.rolling(20, min_periods=20).mean()
            fallback = (close / sma - 1.0).to_numpy(dtype=float) * 100.0
            dist = np.where(np.isfinite(raw), raw, fallback)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            agree = active & np.isfinite(dist) & (dist > 0) & (fc > 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "slope of the 5-bar excess forward return on the forecast (forecast > 0, non-overlapping grid)"
    threshold = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive; minimum 100 grid cases on at least 30 distinct days"
    reading = ("Situation = raw ma_dist (close above its 20-day SMA) > 0 with a positive forecast, recomputed from closes where the raw value is not recorded; "
               "the coin's mean 5-bar return is the mean of all its non-overlapping grid returns over all its windows; the slope's t uses a day-clustered "
               "standard error (cases summed per UTC day, G/(G-1) correction); the plan's minimum counts, when not reached, give 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are long bars with the close above its 20-day average "
                           "(the plan's situation and side)" if n_active > 0 else "The record has no bar with a non-zero forecast."),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    rows = []  # (coin, ret, forecast, day)
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for t in range(0, n, H):
                if t + H >= n:
                    break
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                rows.append((coin, c1 / c0 - 1.0, fc[t], ts.iloc[t].floor("D")))

    if rows:
        g = pd.DataFrame(rows, columns=["coin", "ret", "fc", "day"])
        coin_mean = g.groupby("coin")["ret"].mean()
        g["excess"] = g["ret"] - g["coin"].map(coin_mean)
        cases = g[np.isfinite(g["fc"]) & (g["fc"] > 0) & np.isfinite(g["excess"])].copy()
    else:
        cases = pd.DataFrame(columns=["coin", "ret", "fc", "day", "excess"])

    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"grid cases with forecast above 0": n_cases, "distinct days": n_days}

    slope = None
    tval = None
    if n_cases >= 3:
        x = cases["fc"].to_numpy(dtype=float)
        y = cases["excess"].to_numpy(dtype=float)
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        if sxx > 0:
            b = float(np.sum(xc * (y - y.mean())) / sxx)
            a = y.mean() - b * x.mean()
            u = y - a - b * x
            sc = pd.Series(xc * u).groupby(cases["day"].to_numpy()).sum().to_numpy()
            G = len(sc)
            if G > 1:
                var = float(np.sum(sc ** 2)) / sxx ** 2 * (G / (G - 1))
                if var > 0:
                    slope = b
                    tval = float(b / np.sqrt(var))
            if slope is None:
                slope = b

    stat = {"name": "slope t (day-clustered)", "value": tval} if tval is not None else None
    main = {"name": main_name, "value": None if slope is None else float(slope), "statistic": stat, "threshold": threshold}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"Minimum count not reached: {n_cases} grid cases with forecast above 0 (minimum 100) "
                   f"on {n_days} distinct days (minimum 30).")
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in the forecast or a single day), so neither rule is met."
    elif slope > 0 and tval >= 2:
        status = "confirmed"
        decided = "The slope is positive with t >= 2 (confirm rule)."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2 (reject rule)."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
