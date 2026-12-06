import numpy as np
import pandas as pd
from scipy import stats

H = 5
RAW = "debug_info.components.wide_day.last_history_value"


def _raw_from_prices(df):
    # Day's high-low range over the mean range of the last 20 days (day included), minus 1, inside the window.
    rng = (df["high"].astype(float) - df["low"].astype(float))
    mean20 = rng.rolling(20, min_periods=20).mean()
    out = rng / mean20 - 1.0
    out[mean20 == 0] = np.nan
    return out


def measure(bars):
    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            if RAW in df.columns:
                raw = pd.to_numeric(df[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=df.index)
            raw = raw.where(raw.notna(), _raw_from_prices(df))
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw > 0) & (fc > 0)
            n_agree += int(agree.sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": None,
            "decided_by": ("No active bars to compare with the plan's situation (a day wider than its 20-day mean range, long)."
                           if agreement is None else
                           "Fewer than 90% of the bars with a non-zero forecast are long bars on a day wider than its "
                           "20-day mean range (range multiple minus 1 > 0), the plan's situation and side."),
            "reading": "none",
        }

    # ---------- 2. Criterion ----------
    rows = []
    for coin, wins in bars.items():
        # coin's mean 5-day return over all its windows (non-overlapping grid of each window)
        all_rets = []
        per_win = {}
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            n = len(df)
            grid = np.arange(0, n, H)
            for i in grid:
                if i + H < n and np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0:
                    all_rets.append(close[i + H] / close[i] - 1.0)
            per_win[w] = (df, close, grid)
        if len(all_rets) == 0:
            continue
        coin_mean = float(np.mean(all_rets))
        for w, (df, close, grid) in per_win.items():
            if RAW not in df.columns:
                continue
            raw = pd.to_numeric(df[RAW], errors="coerce").values.astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values.astype(float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in grid:
                if i + H >= n:
                    continue
                if not np.isfinite(raw[i]):
                    continue
                if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0):
                    continue
                r = close[i + H] / close[i] - 1.0
                rows.append({
                    "day": ts.iloc[i].floor("D"),
                    "x": raw[i],
                    "y": r - coin_mean,
                    "fc": fc[i],
                })

    g = pd.DataFrame(rows, columns=["day", "x", "y", "fc"])
    if len(g):
        pooled = g.groupby("day")[["x", "y"]].mean()
        n_days = int(len(pooled))
        n_days_pos = int(g.loc[g["fc"] > 0, "day"].nunique())
    else:
        pooled = pd.DataFrame(columns=["x", "y"])
        n_days = 0
        n_days_pos = 0

    counts = {
        "independent grid cases (days)": n_days,
        "independent grid cases with forecast > 0 (days)": n_days_pos,
        "grid cases before pooling": int(len(g)),
    }

    slope = None
    slope_t = None
    if n_days >= 3 and pooled["x"].nunique() > 1:
        lr = stats.linregress(pooled["x"].values.astype(float), pooled["y"].values.astype(float))
        slope = float(lr.slope)
        slope_t = float(lr.slope / lr.stderr) if lr.stderr and lr.stderr > 0 else None

    wide = g.loc[g["fc"] > 0, "y"].dropna().values.astype(float)
    narrow = g.loc[g["fc"] == 0, "y"].dropna().values.astype(float)
    diff = None
    welch_t = None
    if len(wide) > 0 and len(narrow) > 0:
        diff = float(np.mean(wide) - np.mean(narrow))
        if len(wide) > 1 and len(narrow) > 1:
            t, _ = stats.ttest_ind(wide, narrow, equal_var=False)
            welch_t = float(t) if np.isfinite(t) else None
    check_passed = None if diff is None else bool(diff > 0)

    main = {
        "name": "OLS slope of 5-day excess return on the raw range multiple (days pooled)",
        "value": slope,
        "statistic": None if slope_t is None else {"name": "OLS slope t", "value": slope_t},
        "threshold": "confirm if t >= 2 with wide-minus-narrow difference > 0; reject if t <= -2",
    }
    supp = {
        "name": "mean excess 5-day return, forecast > 0 minus forecast = 0 (Welch t %s)"
                % ("n/a" if welch_t is None else "%.3f" % welch_t),
        "value": diff,
        "passed": check_passed,
    }
    reading = ("The grid holds the window's bars at positions 0, 5, 10, ... where wide_day is recorded; the coin's mean "
               "5-day return is taken on the same grid over all bars of all its windows; 'cases of the same day pooled "
               "into one' is read as averaging the range multiple and the excess return per UTC day before the OLS, and "
               "the independent cases (all and with forecast > 0) are counted as those distinct days, while the "
               "supporting Welch comparison uses the grid cases unpooled.")

    if n_days < 100 or n_days_pos < 30:
        status = "not observable"
        decided = ("Minimum count not reached: %d independent grid cases (needs 100) and %d with forecast > 0 (needs 30)."
                   % (n_days, n_days_pos))
    elif slope_t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope_t >= 2 and check_passed:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the wide-minus-narrow difference is positive."
    elif slope_t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif slope_t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the wide-minus-narrow difference is at or below 0."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supp,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
