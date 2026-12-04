import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "climax_fade"
    H = 5
    BAND = 2.0
    WINDOW_K = 4
    BASE = 20
    MULT = 2.0
    MIN_DAYS = 30

    def _get_raw(df):
        col = f"debug_info.components.{COMP}.last_history_value"
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").to_numpy(dtype=float)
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
                c = d.get(COMP)
                if isinstance(c, str):
                    try:
                        c = json.loads(c)
                    except Exception:
                        c = None
                if isinstance(c, dict):
                    x = c.get("last_history_value")
                    try:
                        out[i] = float(x) if x is not None else np.nan
                    except Exception:
                        out[i] = np.nan
        return out

    def _situation_from_prices(df):
        # climax 1..4 bars back, volume >= 2x its prior 20-bar mean, every close since >= its low
        vol = df["volume"].to_numpy(dtype=float)
        low = df["low"].to_numpy(dtype=float)
        close = df["close"].to_numpy(dtype=float)
        n = len(df)
        sit = np.zeros(n, dtype=bool)
        for t in range(n):
            for k in range(1, WINDOW_K + 1):
                c = t - k
                if c - BASE < 0:
                    continue
                base = np.nanmean(vol[c - BASE:c])
                if not np.isfinite(base) or base <= 0 or not (vol[c] >= MULT * base):
                    continue
                if np.all(close[c + 1:t + 1] >= low[c]):
                    sit[t] = True
                    break
        return sit

    n_active = 0
    n_agree = 0
    cases = []  # (coin, day, unusual, forecast)

    for coin, wins in bars.items():
        # normal drift: mean of non-overlapping 5-bar returns over all windows of the coin
        grid_rets = []
        prepared = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            for p in range(0, len(df) - H, H):
                if np.isfinite(close[p]) and np.isfinite(close[p + H]) and close[p] != 0:
                    grid_rets.append(close[p + H] / close[p] - 1.0)
            prepared.append((w, df, close))
        drift = float(np.mean(grid_rets)) if grid_rets else np.nan

        for w, df, close in prepared:
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            raw = _get_raw(df)
            sit_px = _situation_from_prices(df)
            sit = np.where(np.isfinite(raw), raw > 0, sit_px)

            active = f != 0
            n_active += int(active.sum())
            n_agree += int((active & sit & (f > 0)).sum())

            # bets: a rise of the long forecast of at least the band from its lowest level since the last bet
            n = len(df)
            bet = np.zeros(n, dtype=bool)
            ref = 0.0
            for t in range(n):
                if f[t] <= 0:
                    ref = 0.0
                    continue
                if f[t] - ref >= BAND:
                    bet[t] = True
                    ref = f[t]
                else:
                    ref = min(ref, f[t])

            ts = pd.to_datetime(df["timestamp"], utc=True)
            for start in range(0, n, H):
                idx = np.where(bet[start:start + H])[0]
                if len(idx) == 0:
                    continue
                t = start + int(idx[0])
                if t + H >= n or not np.isfinite(drift):
                    continue
                if not (np.isfinite(close[t]) and np.isfinite(close[t + H])) or close[t] == 0:
                    continue
                r = close[t + H] / close[t] - 1.0
                cases.append((coin, ts.iloc[t].floor("D"), r - drift, f[t]))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "mean unusual 5-bar move per case (return minus coin's normal 5-bar drift)"
    thr = "confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"independent case-days": None, "cases": None, "active bars": int(n_active)},
            "decided_by": (f"Only {agreement:.1%} of the bars with a non-zero forecast are long bars of the plan's "
                           "situation (a climax day 1-4 bars back at >= 2x its prior 20-bar mean volume with lows held "
                           "on closes), below the 90 % required."),
            "reading": "Situation taken as the component's raw value > 0 where recorded, else recomputed from prices.",
        }

    n_cases = len(cases)
    u = np.array([c[2] for c in cases], dtype=float)
    fc = np.array([c[3] for c in cases], dtype=float)
    days = [c[1] for c in cases]
    n_days = len(set(days))

    mean_u = float(np.mean(u)) if n_cases else None
    t_stat = None
    if n_cases >= 2 and n_days >= 2:
        dev = pd.Series(u - mean_u).groupby(pd.Series(days)).sum().to_numpy()
        G = len(dev)
        var = (G / (G - 1)) * np.sum(dev ** 2) / (n_cases ** 2)
        if var > 0:
            t_stat = float(mean_u / np.sqrt(var))

    slope = None
    if n_cases >= 2 and np.var(fc) > 0:
        slope = float(np.polyfit(fc, u, 1)[0])
    slope_pass = None if slope is None else bool(slope > 0)

    counts = {"independent case-days": int(n_days), "cases": int(n_cases), "active bars": int(n_active)}

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} independent case-days, under the plan's minimum of 30."
    elif t_stat is None:
        status = "inconclusive"
        decided = "The t of the mean unusual move could not be computed (zero spread), so neither rule is met."
    elif mean_u > 0 and t_stat >= 2:
        if slope_pass:
            status = "confirmed"
            decided = "The mean unusual move is above 0 with t >= 2 and the slope on the forecast is above 0."
        else:
            status = "inconclusive"
            decided = "The mean unusual move is above 0 with t >= 2 but the slope on the forecast is not above 0."
    elif mean_u < 0 and t_stat <= -2:
        status = "rejected"
        decided = "The mean unusual move is below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t of the mean unusual move lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": passed},
        "main_measure": {
            "name": main_name,
            "value": mean_u,
            "statistic": None if t_stat is None else {"name": "t of the mean, cases of a day taken together", "value": t_stat},
            "threshold": thr,
        },
        "supporting_check": {"name": "OLS slope of unusual move on forecast at signal bar", "value": slope, "passed": slope_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": ("A case is the first bet bar (long forecast rise >= 2 points from its lowest level since the last bet) "
                    "in each 5-bar grid cell counted from each window's first row, drift is the coin's mean non-overlapping "
                    "5-bar return over all its windows, the day-clustered t uses a G/(G-1) correction, and the plan's "
                    "'fewer than 30 independent case-days' minimum is applied as 'not observable'."),
    }
