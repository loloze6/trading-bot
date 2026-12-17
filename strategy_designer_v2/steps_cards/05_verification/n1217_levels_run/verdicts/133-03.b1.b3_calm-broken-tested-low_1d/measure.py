import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    PERIOD = 90
    SIDE = 2
    BAND = 0.02
    MIN_TOUCHES = 3
    MIN_DAYS = 30

    def touch_count(low, close, t):
        # Swing lows (pivot: lowest of SIDE bars each side), confirmed before bar t (bar t excluded),
        # inside the PERIOD bars before t; count those within BAND of the nearest swing low at or above close[t].
        start = t - PERIOD
        if start < 0:
            return None
        piv = []
        for i in range(max(start, SIDE), t - SIDE):
            if i + SIDE > t - 1:
                break
            seg = low[i - SIDE:i + SIDE + 1]
            if np.isnan(low[i]) or np.any(np.isnan(seg)):
                continue
            if low[i] <= np.min(seg):
                piv.append(low[i])
        if not piv:
            return 0
        piv = np.array(piv)
        above = piv[piv >= close[t]]
        if above.size == 0:
            return 0
        L = above.min()
        if L <= 0:
            return 0
        return int(np.sum(np.abs(piv - L) / L <= BAND))

    # ---------- 1. situation check ----------
    n_active_full = 0
    n_agree_full = 0
    n_active_fb = 0
    n_agree_fb = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            low = pd.to_numeric(df["low"], errors="coerce").values.astype(float)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            reg = df["regime"].astype(str).values if "regime" in df.columns else np.array([""] * len(df))
            for t in range(len(df)):
                if fc[t] == 0:
                    continue
                cnt = touch_count(low, close, t)
                if cnt is not None:
                    n_active_full += 1
                    if cnt >= MIN_TOUCHES and fc[t] < 0:
                        n_agree_full += 1
                else:
                    n_active_fb += 1
                    if reg[t] == "trending" and fc[t] < 0:
                        n_agree_fb += 1
    if n_active_full > 0:
        agreement = n_agree_full / n_active_full
    elif n_active_fb > 0:
        agreement = n_agree_fb / n_active_fb
    else:
        agreement = None

    reading = ("Situation recomputed from prices (swing low = lowest low of 2 bars each side, confirmed before bar t, "
               "within the 90 bars before t; count of swing lows within 2 % of the nearest one at or above the close >= 3, "
               "short side) on active bars with 90 bars of history in their window, the detector's 'trending' slot used only "
               "if no such bar exists; cases are grid bars with forecast < 0 (calm left to the record's forecast), the coin's "
               "mean 5-bar return is its non-overlapping grid mean over all its windows, the mean is over cases with its t "
               "clustered by day (deviations summed per day), and the slope is per-case OLS.")

    if agreement is not None and agreement < 0.9:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active_full if n_active_full > 0 else n_active_fb)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are short bars where the close sits below "
                           "a 90-day swing low tested 3 or more times, as the Fidelity requires."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    case_rows = []
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values.astype(float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            for t in range(0, len(df) - H, H):
                c0, c1 = close[t], close[t + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                if np.isfinite(fc[t]) and fc[t] < 0:
                    coin_cases.append((r, abs(fc[t]), ts.iloc[t].floor("D")))
        if not grid_rets:
            continue
        mu = float(np.mean(grid_rets))
        for r, af, d in coin_cases:
            case_rows.append({"x": -(r - mu), "af": af, "day": d})

    cases = pd.DataFrame(case_rows, columns=["x", "af", "day"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0

    mean = None
    tstat = None
    slope = None
    if n_cases > 0:
        mean = float(cases["x"].mean())
        dev = cases.assign(d=cases["x"] - mean).groupby("day")["d"].sum().values
        G = len(dev)
        if G > 1:
            var = np.sum(dev ** 2) * G / (G - 1) / (n_cases ** 2)
            if var > 0:
                tstat = float(mean / np.sqrt(var))
        if n_cases >= 2 and np.var(cases["af"].values) > 0:
            a = cases["af"].values
            x = cases["x"].values
            slope = float(np.sum((a - a.mean()) * (x - x.mean())) / np.sum((a - a.mean()) ** 2))

    slope_pass = None if slope is None else bool(slope > 0)

    if n_days < MIN_DAYS:
        status = "not observable"
        decided = f"Only {n_days} independent case-days, under the plan's minimum of 30."
    elif tstat is None:
        status = "inconclusive"
        decided = "The t of the mean excess short return could not be computed."
    elif mean > 0 and tstat >= 2:
        if slope_pass:
            status = "confirmed"
            decided = "The mean excess short return is above 0 with t >= 2 and the slope on abs(forecast) is above 0."
        else:
            status = "inconclusive"
            decided = "A t of 2 or more with a slope at or below 0 is inconclusive."
    elif mean < 0 and tstat <= -2:
        status = "rejected"
        decided = "The mean excess short return is below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2, which is inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {
            "name": "mean excess 5-bar short return on forecast < 0 grid cases",
            "value": mean,
            "statistic": None if tstat is None else {"name": "t of the mean, cases summed per day", "value": tstat},
            "threshold": "confirm: mean > 0 with t >= 2 (and slope > 0); reject: mean < 0 with t <= -2",
        },
        "supporting_check": {
            "name": "OLS slope of excess short return on abs(forecast) > 0",
            "value": slope,
            "passed": slope_pass,
        },
        "counts": {"independent case-days": n_days, "cases": n_cases},
        "decided_by": decided,
        "reading": reading,
    }
