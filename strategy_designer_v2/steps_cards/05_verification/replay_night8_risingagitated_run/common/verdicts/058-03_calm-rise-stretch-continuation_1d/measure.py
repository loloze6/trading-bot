import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    COMP = "ma_dist"

    def to_time(s):
        if pd.api.types.is_numeric_dtype(s):
            v = pd.to_numeric(s, errors="coerce")
            mx = np.nanmax(np.abs(v.values)) if len(v) else 0
            unit = "ms" if mx > 1e11 else "s"
            return pd.to_datetime(v, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True, errors="coerce")

    def parse_comp(cell):
        if cell is None:
            return np.nan
        if isinstance(cell, float) and np.isnan(cell):
            return np.nan
        d = cell
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                try:
                    import ast
                    d = ast.literal_eval(d)
                except Exception:
                    return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(COMP)
        if isinstance(c, dict):
            v = c.get("last_history_value")
            try:
                return float(v)
            except Exception:
                return np.nan
        return np.nan

    def raw_values(df):
        col = "debug_info.components.%s.last_history_value" % COMP
        if col in df.columns:
            raw = pd.to_numeric(df[col], errors="coerce")
        elif "debug_info.components" in df.columns:
            raw = df["debug_info.components"].apply(parse_comp).astype(float)
        else:
            raw = pd.Series(np.nan, index=df.index)
        # where not recorded, recompute the raw distance from prices (inside the window)
        close = pd.to_numeric(df["close"], errors="coerce")
        sma = close.rolling(20, min_periods=20).mean()
        recomputed = (close - sma) / sma * 100.0
        return raw.where(raw.notna(), recomputed)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce")
            raw = raw_values(df)
            active = f.notna() & (f != 0)
            situ = raw > 0  # close above its 20-day SMA
            n_active += int(active.sum())
            n_agree += int((active & situ & (f > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "t of the slope of the drift-adjusted 5-bar return on the forecast (grid bars, forecast > 0, same-day cases pooled)"
    threshold = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; otherwise inconclusive; minimum 100 grid cases and 60 distinct days"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"grid cases with forecast > 0": None, "distinct days": None},
            "decided_by": "Fewer than 90% of the active bars are long bars with the close above its 20-day SMA (ma_dist raw > 0), which the plan's situation requires.",
            "reading": "Situation taken as the ma_dist raw value > 0 with a positive forecast; the rising-calm profile is left to the regime columns and not checked here.",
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
            close = pd.to_numeric(df["close"], errors="coerce").values
            f = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = to_time(df["timestamp"])
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                if np.isfinite(f[i]) and f[i] > 0:
                    t = ts.iloc[i]
                    if pd.isna(t):
                        continue
                    coin_rows.append((t.floor("D"), float(f[i]), r))
        if len(coin_rets) == 0:
            continue
        drift = float(np.mean(coin_rets))
        for d, x, r in coin_rows:
            rows.append((d, x, r - drift))

    n_cases = len(rows)
    days = pd.Series([r[0] for r in rows]) if rows else pd.Series([], dtype=object)
    n_days = int(days.nunique()) if n_cases else 0
    counts = {"grid cases with forecast > 0": int(n_cases), "distinct days": int(n_days)}

    reading = ("Same-day cases are pooled by a day-clustered (cluster-robust) standard error of the OLS slope with the usual "
               "small-sample factor; the drift is the coin's mean 5-bar return on the non-overlapping grid of all its windows; "
               "the plan's minimum counts (100 cases, 60 days) are applied as 'not observable' when unmet.")

    slope = None
    tstat = None
    if n_cases >= 3:
        x = np.array([r[1] for r in rows], dtype=float)
        y = np.array([r[2] for r in rows], dtype=float)
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        if sxx > 0:
            b = float(np.sum(xc * (y - y.mean())) / sxx)
            a = y.mean() - b * x.mean()
            e = y - a - b * x
            score = pd.Series(xc * e).groupby(days.values).sum().values
            G = len(score)
            if G > 1:
                var = float(np.sum(score ** 2)) / sxx ** 2
                var *= (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - 2.0))
                se = np.sqrt(var)
                slope = b
                tstat = float(b / se) if se > 0 else None

    if n_cases < 100 or n_days < 60:
        status = "not observable"
        which = []
        if n_cases < 100:
            which.append("fewer than 100 grid cases with forecast > 0 (%d)" % n_cases)
        if n_days < 60:
            which.append("fewer than 60 distinct days (%d)" % n_days)
        decided = "The plan's minimum count is not reached: " + " and ".join(which) + "."
    elif tstat is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in the forecast or a single day cluster)."
    elif slope > 0 and tstat >= 2:
        status = "confirmed"
        decided = "Confirm rule met: the slope is positive with t >= 2."
    elif slope < 0 and tstat <= -2:
        status = "rejected"
        decided = "Reject rule met: the slope is negative with t <= -2."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule met: the slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": {
            "name": main_name,
            "value": None if tstat is None else float(tstat),
            "statistic": None if tstat is None else {"name": "slope t, day-clustered (slope = %s)" % (
                "nan" if slope is None else repr(float(slope))), "value": float(tstat)},
            "threshold": threshold,
        },
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
