import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 24
    COMP = "night_move"
    MIN_CASES = 200
    MIN_DAYS = 100

    def to_ts(s):
        if np.issubdtype(s.dtype, np.number):
            unit = "ms" if s.dropna().abs().max() > 1e11 else "s"
            return pd.to_datetime(s, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    def get_raw(df):
        col = "debug_info.components.%s.last_history_value" % COMP
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce")
        if "debug_info.components" in df.columns:
            out = []
            for v in df["debug_info.components"].values:
                val = np.nan
                try:
                    d = v
                    if isinstance(d, str):
                        d = json.loads(d)
                    if isinstance(d, dict) and COMP in d:
                        c = d[COMP]
                        if isinstance(c, str):
                            c = json.loads(c)
                        if isinstance(c, dict) and c.get("last_history_value") is not None:
                            val = float(c["last_history_value"])
                except Exception:
                    val = np.nan
                out.append(val)
            return pd.Series(out, index=df.index, dtype=float)
        return pd.Series(np.nan, index=df.index, dtype=float)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        prepared[coin] = {}
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            ts = to_ts(df["timestamp"])
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0)
            close_hour = ((ts + pd.Timedelta(hours=1)).dt.hour).values  # bar closes 1h after its start
            raw = get_raw(df)
            # fallback for the sign of the scaled move: sign of the 4-bar return (the scale is positive)
            r4 = close / close.shift(4) - 1.0
            raw_sign = np.sign(raw.values)
            miss = np.isnan(raw.values)
            raw_sign = np.where(miss, np.sign(r4.values), raw_sign)
            in_hours = np.isin(close_hour, [1, 2, 3])
            active = fc.values != 0
            expected_side = -raw_sign
            agree = active & in_hours & (np.sign(fc.values) == expected_side) & (expected_side != 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())
            prepared[coin][w] = (ts, close, fc, close_hour,
                                 df["regime_trend"].astype(str).values if "regime_trend" in df.columns else None)

    if n_active == 0:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": None, "supporting_check": None, "counts": {},
            "decided_by": "The forecast is never non-zero, so the test does not take the plan's night-hour reversal positions.",
            "reading": "none",
        }
    agreement = n_agree / n_active
    if agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None, "supporting_check": None, "counts": {"active bars": n_active},
            "decided_by": "Fewer than 90% of the non-zero forecasts sit on bars closing at 01:00-03:00 UTC with the sign opposite to the 4-bar scaled move.",
            "reading": "none",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in prepared.items():
        # normal 24-bar drift over all windows (non-overlapping grid from each window's first row)
        grid_rets = []
        for w, (ts, close, fc, ch, rt) in wins.items():
            c = close.values
            idx = np.arange(0, len(c) - H, H)
            if len(idx):
                r = c[idx + H] / c[idx] - 1.0
                grid_rets.extend(r[np.isfinite(r)].tolist())
        if not grid_rets:
            continue
        drift = float(np.mean(grid_rets))
        for w, (ts, close, fc, ch, rt) in wins.items():
            if rt is None:
                continue
            c = close.values
            day = ts.dt.floor("D").values
            n = len(c)
            for i in np.where(ch == 3)[0]:
                if rt[i] != "choppy" or i + H >= n:
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                d = day[i]
                j0 = max(0, i - 5)
                sel = [k for k in range(j0, i + 1) if day[k] == d and ch[k] in (1, 2, 3)]
                f = float(np.mean(fc.values[sel])) if sel else np.nan
                if not np.isfinite(f):
                    continue
                ret = c[i + H] / c[i] - 1.0
                rows.append((coin, pd.Timestamp(d), f, ret - drift))

    cases = pd.DataFrame(rows, columns=["coin", "day", "f", "ex"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"coin-day cases": n_cases, "distinct days": n_days}
    reading = ("A case is a coin-day whose 03:00 UTC close bar has regime_trend 'choppy' and a full 24-bar return inside its "
               "window, its forecast the mean of that day's recorded 01:00-03:00 close forecasts (zeros included), the slope is "
               "OLS with a day-clustered (CR0 x G/(G-1)) t, and thirds are the bottom and top floor(n/3) cases by |forecast|.")
    mm_name = "slope of 24-bar excess return on the case forecast"
    thr = "confirm: slope > 0 with t >= 2 (and supporting check); reject: slope < 0 with t <= -2"

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        return {
            "status": "not observable",
            "situation_check": {"agreement": float(agreement), "passed": True},
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None, "counts": counts,
            "decided_by": "The plan's minimum of 200 coin-day cases over at least 100 distinct days is not reached.",
            "reading": reading,
        }

    x = cases["f"].values
    y = cases["ex"].values
    xm, ym = x.mean(), y.mean()
    sxx = float(np.sum((x - xm) ** 2))
    slope, t = None, None
    if sxx > 0:
        slope = float(np.sum((x - xm) * (y - ym)) / sxx)
        a = ym - slope * xm
        e = y - a - slope * x
        sc = pd.Series((x - xm) * e).groupby(cases["day"].values).sum().values
        G = len(sc)
        var = float(np.sum(sc ** 2)) / sxx ** 2 * (G / (G - 1) if G > 1 else 1.0)
        t = float(slope / np.sqrt(var)) if var > 0 else None

    order = np.argsort(np.abs(x), kind="mergesort")
    k = n_cases // 3
    signed = np.sign(x) * y
    diff = None
    if k > 0:
        diff = float(signed[order[-k:]].mean() - signed[order[:k]].mean())
    check_pass = bool(diff is not None and diff > 0)

    if slope is not None and t is not None and slope > 0 and t >= 2 and check_pass:
        status, dec = "confirmed", "The slope is positive with t >= 2 and the top third by |forecast| beats the bottom third."
    elif slope is not None and t is not None and slope > 0 and t >= 2:
        status, dec = "inconclusive", "The slope is positive with t >= 2 but the supporting check fails, which the plan calls inconclusive."
    elif slope is not None and t is not None and slope < 0 and t <= -2:
        status, dec = "rejected", "The slope is negative with t <= -2: night moves continue rather than reverse."
    else:
        status, dec = "inconclusive", "The slope's t lies between -2 and 2 (or cannot be computed), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {"name": mm_name, "value": slope,
                         "statistic": {"name": "day-clustered OLS slope t", "value": t} if t is not None else None,
                         "threshold": thr},
        "supporting_check": {"name": "top-third minus bottom-third forecast-signed excess return (|forecast|)",
                             "value": diff, "passed": check_pass if diff is not None else None},
        "counts": counts,
        "decided_by": dec,
        "reading": reading,
    }
