import json
import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 3
    COMP = "range_floor"
    FLAT_COL = "debug_info.components." + COMP + ".last_history_value"

    def _raw_value(cell):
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
        if isinstance(c, str):
            try:
                c = json.loads(c)
            except Exception:
                return np.nan
        if not isinstance(c, dict):
            return np.nan
        v = c.get("last_history_value")
        try:
            return float(v)
        except Exception:
            return np.nan

    def _raw_series(df):
        if FLAT_COL in df.columns:
            return pd.to_numeric(df[FLAT_COL], errors="coerce").astype(float)
        if "debug_info.components" in df.columns:
            return df["debug_info.components"].apply(_raw_value).astype(float)
        return pd.Series(np.nan, index=df.index, dtype=float)

    # ---------- 1. situation check ----------
    all_raw = []
    prepared = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True).copy()
            df["close"] = pd.to_numeric(df["close"], errors="coerce").astype(float)
            df["high"] = pd.to_numeric(df["high"], errors="coerce").astype(float)
            df["low"] = pd.to_numeric(df["low"], errors="coerce").astype(float)
            df["forecast"] = pd.to_numeric(df["forecast"], errors="coerce").astype(float)
            df["_raw"] = _raw_series(df)
            prepared[(coin, w)] = df
            all_raw.append(df["_raw"].dropna().values)
    all_raw = np.concatenate(all_raw) if all_raw else np.array([])
    # scale of the Donchian position: centred (mid 0) if any value is negative, else 0..1 (mid 0.5)
    mid = 0.0 if (all_raw.size == 0 or np.nanmin(all_raw) < 0) else 0.5

    n_active, n_agree = 0, 0
    for (coin, w), df in prepared.items():
        c = df["close"]
        prev = c.shift(1)
        down = c < prev
        down_known = prev.notna() & c.notna()
        hi20 = df["high"].rolling(20, min_periods=20).max()
        lo20 = df["low"].rolling(20, min_periods=20).min()
        rng = hi20 - lo20
        pos_px = (c - lo20) / rng.where(rng > 0)
        lower_raw = df["_raw"] < mid
        lower_px = pos_px < 0.5
        lower = np.where(df["_raw"].notna(), lower_raw, lower_px)
        lower_known = df["_raw"].notna() | pos_px.notna()
        active = df["forecast"].fillna(0) != 0
        verifiable = active & down_known & lower_known
        n_active += int(verifiable.sum())
        agree = verifiable & down & pd.Series(lower, index=df.index).astype(bool) & (df["forecast"] > 0)
        n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "slope of excess 3-bar forward return on forecast (forecast > 0, non-overlapping grid)"
    thr = "slope t >= +2 with mean excess > 0 confirms; slope t <= -2 rejects; at least 100 cases"
    reading = ("Active bars are those with forecast != 0 whose down day and 20-day range position can be read "
               "(first row of a window excluded); the lower half is read from the recorded raw Donchian position "
               "(midpoint 0 if centred, 0.5 if on 0..1), else from the window's own 20-bar high/low; the slope's t "
               "uses day-clustered standard errors (each day's score contributions summed); the holding drift is the "
               "coin's mean 3-bar return on the non-overlapping grid of all its windows.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars checked": n_active},
            "decided_by": ("Fewer than 90 % of the active bars are down days with the close in the lower half of "
                           "the 20-day range carrying a long forecast, as the Fidelity's situation requires."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    coin_rets = {}
    cases = []
    for (coin, w), df in prepared.items():
        c = df["close"].values
        n = len(df)
        grid = np.arange(0, n, H)
        for i in grid:
            if i + H >= n:
                continue
            if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                continue
            r = c[i + H] / c[i] - 1.0
            coin_rets.setdefault(coin, []).append(r)
            f = df["forecast"].iloc[i]
            if np.isfinite(f) and f > 0:
                day = pd.to_datetime(df["timestamp"].iloc[i], utc=True).normalize()
                cases.append((coin, day, float(f), r))

    drift = {k: float(np.mean(v)) for k, v in coin_rets.items() if len(v) > 0}
    if cases:
        cdf = pd.DataFrame(cases, columns=["coin", "day", "f", "r"])
        cdf["ex"] = cdf["r"] - cdf["coin"].map(drift)
        cdf = cdf.dropna(subset=["f", "ex"])
    else:
        cdf = pd.DataFrame(columns=["coin", "day", "f", "r", "ex"])

    n_cases = int(len(cdf))
    n_days = int(cdf["day"].nunique()) if n_cases else 0
    counts = {"cases on the grid across all coins and windows": n_cases, "days": n_days}

    slope, t_slope, mean_ex = None, None, None
    if n_cases >= 3:
        x = cdf["f"].values.astype(float)
        y = cdf["ex"].values.astype(float)
        xm = x - x.mean()
        sxx = float(np.sum(xm ** 2))
        mean_ex = float(np.mean(y))
        if sxx > 0:
            slope = float(np.sum(xm * (y - y.mean())) / sxx)
            intercept = y.mean() - slope * x.mean()
            e = y - intercept - slope * x
            score = pd.Series(xm * e).groupby(cdf["day"].values).sum().values
            G = len(score)
            if G > 1:
                var = (G / (G - 1)) * float(np.sum(score ** 2)) / sxx ** 2
                if var > 0:
                    t_slope = float(slope / np.sqrt(var))
    elif n_cases > 0:
        mean_ex = float(cdf["ex"].mean())

    sup_pass = None if mean_ex is None else bool(mean_ex > 0)
    supporting = {"name": "mean excess 3-bar return over the cases", "value": mean_ex, "passed": sup_pass}
    main = {"name": main_name, "value": slope,
            "statistic": None if t_slope is None else {"name": "slope t (day-clustered)", "value": t_slope},
            "threshold": thr}

    if n_cases < 100:
        status = "not observable"
        decided = f"Only {n_cases} cases on the grid, fewer than the plan's minimum of 100."
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in forecast or days), which meets no confirm or reject rule."
    elif t_slope >= 2 and mean_ex is not None and mean_ex > 0:
        status = "confirmed"
        decided = "The slope's t is at least +2 and the mean excess return over the cases is positive."
    elif t_slope <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: lower closes in the range are followed by smaller rises or further falls."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "The slope's t is +2 or more but the mean excess return is at or below 0, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and +2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
