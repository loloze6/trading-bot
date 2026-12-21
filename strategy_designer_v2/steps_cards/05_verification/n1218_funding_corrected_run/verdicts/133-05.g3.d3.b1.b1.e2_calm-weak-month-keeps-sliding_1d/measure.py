import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    COMP = "scaled_ret"

    def _raw_from_components(cell):
        if cell is None:
            return np.nan
        if isinstance(cell, float) and np.isnan(cell):
            return np.nan
        d = cell
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(COMP)
        if not isinstance(c, dict):
            return np.nan
        v = c.get("last_history_value")
        try:
            return float(v)
        except Exception:
            return np.nan

    def _raw_series(df):
        col = "debug_info.components.%s.last_history_value" % COMP
        if col in df.columns:
            raw = pd.to_numeric(df[col], errors="coerce").astype(float)
        elif "debug_info.components" in df.columns:
            raw = df["debug_info.components"].apply(_raw_from_components).astype(float)
        else:
            raw = pd.Series(np.nan, index=df.index)
        close = df["close"].astype(float)
        r1 = close.pct_change()
        ret20 = close / close.shift(20) - 1.0
        vol = r1.rolling(20).std() * np.sqrt(20)
        recomputed = ret20 / vol
        return raw.where(raw.notna(), recomputed)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _raw_series(df)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw < 0) & (fc < 0)
            n_agree += int(agree.sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    reading = ("The situation check uses the scaled 20-day return below zero with a short forecast (the calm regime "
               "is left to the regime columns); a coin's mean 10-bar return is the mean of its 10-bar returns on the "
               "non-overlapping grid of all its windows; all calm grid cases (zero forecasts included) enter the "
               "regression and the thirds, which are taken by sorting the cases' forecasts with n//3 cases at each end; "
               "the slope t uses standard errors clustered by day (CR1); windows are counted by their names across coins.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the bars with a nonzero forecast are bars where the scaled 20-day return "
                           "is below zero with a short forecast, as the plan's Fidelity requires."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ag = df["regime_agitation"].astype(str).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0):
                    continue
                r = close[i + H] / close[i] - 1.0
                grid_rets.append(r)
                if ag[i] == "calm" and np.isfinite(fc[i]):
                    coin_cases.append((coin, w, ts.iloc[i].floor("D"), float(fc[i]), r))
        if len(grid_rets) == 0:
            continue
        mu = float(np.mean(grid_rets))
        for (c, w, d, f, r) in coin_cases:
            rows.append({"coin": c, "window": w, "day": d, "forecast": f, "excess": r - mu})

    cases = pd.DataFrame(rows, columns=["coin", "window", "day", "forecast", "excess"])
    nz = cases[cases["forecast"] != 0]
    n_nz = int(len(nz))
    n_win = int(nz["window"].nunique()) if n_nz else 0
    counts = {"grid cases with a nonzero forecast": n_nz,
              "windows with such cases": n_win,
              "calm grid cases": int(len(cases))}

    threshold = "slope t >= 2 with the check passing confirms; slope t <= -2 rejects"
    mm_name = "slope of excess 10-bar return on forecast, calm grid cases"

    if n_nz < 100 or n_win < 8:
        which = []
        if n_nz < 100:
            which.append("fewer than 100 grid cases with a nonzero forecast (%d)" % n_nz)
        if n_win < 8:
            which.append("fewer than 8 windows (%d)" % n_win)
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": counts,
            "decided_by": "The plan's minimum count is not reached: " + " and ".join(which) + ".",
            "reading": reading,
        }

    x = cases["forecast"].values.astype(float)
    y = cases["excess"].values.astype(float)
    N = len(x)
    xc = x - x.mean()
    sxx = float(np.sum(xc ** 2))
    slope = None
    t = None
    if sxx > 0 and N > 2:
        slope = float(np.sum(xc * (y - y.mean())) / sxx)
        a = y.mean() - slope * x.mean()
        e = y - a - slope * x
        sc = pd.Series(xc * e).groupby(cases["day"].values).sum().values
        G = len(sc)
        if G > 1:
            corr = (G / (G - 1.0)) * ((N - 1.0) / (N - 2.0))
            var = corr * float(np.sum(sc ** 2)) / sxx ** 2
            if var > 0:
                t = float(slope / np.sqrt(var))
        counts["days with cases"] = int(G)

    # supporting check
    order = np.lexsort((np.arange(N), x))
    k = N // 3
    check_val = None
    check_pass = None
    if k > 0:
        low = y[order[:k]].mean()
        high = y[order[N - k:]].mean()
        check_val = float(low - high)
        check_pass = bool(low < high)

    if t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t >= 2 and check_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the most negative third's mean excess return is below the nearest-zero third's."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: deeper weakness is followed by a better excess return."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check fails."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": mm_name,
                         "value": slope,
                         "statistic": ({"name": "slope t, clustered by day", "value": t} if t is not None else None),
                         "threshold": threshold},
        "supporting_check": {"name": "mean excess return, most negative third minus nearest-zero third",
                             "value": check_val, "passed": check_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
