import json
import numpy as np
import pandas as pd

COMP_ID = "slide_after_sharp_fall"
H = 20
BAND = 2.0
MIN_CASES = 30


def _raw_component(df):
    col = f"debug_info.components.{COMP_ID}.last_history_value"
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
                try:
                    import ast
                    d = ast.literal_eval(d)
                except Exception:
                    d = None
        if isinstance(d, dict):
            c = d.get(COMP_ID)
            if isinstance(c, dict):
                x = c.get("last_history_value")
                try:
                    out[i] = float(x) if x is not None else np.nan
                except Exception:
                    pass
    return out


def _short_bets(f):
    """Bars where the short forecast deepens by >= BAND from its shallowest level since the last bet."""
    bets = np.zeros(len(f), dtype=bool)
    ref = 0.0
    for i, x in enumerate(f):
        if not np.isfinite(x) or x >= 0:
            ref = 0.0
            continue
        m = -x
        if m - ref >= BAND:
            bets[i] = True
            ref = m
        else:
            ref = min(ref, m)
    return bets


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_component(df)
            close_lag2 = np.full(len(close), np.nan)
            if len(close) > 2:
                close_lag2[2:] = close[:-2]
            # situation: component's raw value nonzero (it is 0 unless the bar two back fell >= 2 usual moves
            # and the close is below that day's close), a positive slide, and, where the price two bars back is
            # inside the window, the close below that close
            price_ok = np.where(np.isfinite(close_lag2), close < close_lag2, True)
            situation = np.isfinite(raw) & (raw > 0) & price_ok
            active = np.isfinite(f) & (f != 0)
            n_active += int(active.sum())
            n_agree += int((active & situation & (f < 0)).sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean short-direction 20-bar return of short bets minus coin's mean 20-bar return"
    thr = "confirm: mean > 0 with t >= 2 and supporting difference > 0; reject: mean < 0 with t <= -2; fewer than 30 cases: not observable"
    reading = ("A case is the first short bet (forecast deepening by >= 2 points from its shallowest short level since the "
               "last bet, reset at flat) in each 20-bar grid cell counted from each window's first row, its return taken "
               "from the bet bar's close to 20 bars later inside the window; the coin's mean 20-bar return uses the "
               "non-overlapping grid of all its windows; t uses a day-clustered standard error (deviations summed per "
               "timestamp, with D/(D-1) correction); the larger half is |forecast| above the median, the smaller half "
               "at or below it; the situation check treats a nonzero positive raw component value with the close below "
               "the close two bars back as the situation.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"cases": None},
            "decided_by": ("Fewer than 90% of the bars with a nonzero forecast are short bars where the component "
                           "reports a slide below the sharp-fall day's close (agreement "
                           f"{agreement if agreement is None else round(agreement, 4)})."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            f = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for p in range(0, n, H):
                if p + H < n and np.isfinite(close[p]) and np.isfinite(close[p + H]) and close[p] > 0:
                    grid_rets.append(close[p + H] / close[p] - 1.0)
            bets = _short_bets(f)
            for start in range(0, n, H):
                idx = np.where(bets[start:min(start + H, n)])[0]
                if len(idx) == 0:
                    continue
                t = start + int(idx[0])
                if t + H >= n:
                    continue
                if not (np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] > 0):
                    continue
                coin_cases.append((ts.iloc[t], close[t + H] / close[t] - 1.0, abs(f[t])))
        if not coin_cases or not grid_rets:
            continue
        mu = float(np.mean(grid_rets))
        for d, r, af in coin_cases:
            rows.append({"day": d, "x": -(r - mu), "absf": af})

    n_cases = len(rows)
    if n_cases == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": {"name": "larger-|forecast| half minus smaller half", "value": None, "passed": None},
            "counts": {"cases": 0, "days": 0},
            "decided_by": "The plan's minimum of 30 cases is not reached (0 cases).",
            "reading": reading,
        }

    cd = pd.DataFrame(rows)
    x = cd["x"].to_numpy(dtype=float)
    mean = float(np.mean(x))
    dev = cd.assign(dev=x - mean).groupby("day")["dev"].sum().to_numpy(dtype=float)
    D = len(dev)
    t_stat = None
    if D > 1:
        var = (D / (D - 1)) * np.sum(dev ** 2) / (n_cases ** 2)
        se = float(np.sqrt(var))
        if se > 0:
            t_stat = mean / se

    med = float(np.median(cd["absf"]))
    big = cd.loc[cd["absf"] > med, "x"]
    small = cd.loc[cd["absf"] <= med, "x"]
    if len(big) > 0 and len(small) > 0:
        diff = float(big.mean() - small.mean())
        sup_pass = bool(diff > 0)
    else:
        diff = None
        sup_pass = False

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"The plan's minimum of 30 cases is not reached ({n_cases} cases)."
    elif t_stat is not None and mean > 0 and t_stat >= 2 and sup_pass:
        status = "confirmed"
        decided = "The main-measure mean is positive with t >= 2 and the supporting difference is above 0."
    elif t_stat is not None and mean < 0 and t_stat <= -2:
        status = "rejected"
        decided = "The main-measure mean is negative with t <= -2."
    elif t_stat is not None and t_stat >= 2 and not sup_pass:
        status = "inconclusive"
        decided = "The t is 2 or more but the supporting difference is not above 0, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (or could not be computed), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean,
            "statistic": ({"name": "t of the mean, cases of one day summed", "value": float(t_stat)}
                          if t_stat is not None else None),
            "threshold": thr,
        },
        "supporting_check": {"name": "mean excess of larger-|forecast| half minus smaller half",
                             "value": diff, "passed": sup_pass},
        "counts": {"cases": int(n_cases), "days": int(D)},
        "decided_by": decided,
        "reading": reading,
    }
