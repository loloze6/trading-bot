import numpy as np
import pandas as pd
from scipy import stats


def measure(bars):
    H = 5
    RAW = "debug_info.components.thin_fall.last_history_value"
    MIN_CASES = 30

    # ---------- 1. Situation check ----------
    # Situation: a 3-day fall, read from the raw component, where a negative value means a fall.
    # Expected side: long.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            close = pd.to_numeric(d["close"], errors="coerce")
            if RAW in d.columns:
                raw = pd.to_numeric(d[RAW], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)
            # Where the raw value is not recorded, fall back to the 3-day return from closes,
            # taken inside the window. It has the same sign, since the volume ratio and the
            # usual-move scale are positive.
            ret3 = close / close.shift(3) - 1.0
            fall = np.where(raw.notna(), raw < 0, ret3 < 0)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & pd.Series(fall, index=d.index) & (fc > 0)).sum())

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.9
    else:
        agreement = None
        passed = True

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"cases": None},
            "decided_by": (
                f"Only {agreement:.1%} of the active bars are long bars after a 3-day fall "
                "(a negative raw thin_fall value), below the 90 % the plan's situation requires."
            ),
            "reading": "none",
        }

    # ---------- 2. Criterion ----------
    # Each coin's mean 5-bar return over all its windows, on the non-overlapping grid.
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy()
            n = len(close)
            for i in range(0, n - H, H):
                c0, c1 = close[i], close[i + H]
                if np.isfinite(c0) and np.isfinite(c1) and c0 != 0:
                    rets.append(c1 / c0 - 1.0)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    xs, ys = [], []
    for coin, wins in bars.items():
        if not np.isfinite(coin_mean.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").to_numpy()
            fc = pd.to_numeric(d["forecast"], errors="coerce").to_numpy()
            tr = d["regime_trend"].astype(str).to_numpy()
            ag = d["regime_agitation"].astype(str).to_numpy()
            n = len(d)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                if tr[i] != "choppy" or ag[i] != "calm":
                    continue
                if not (np.isfinite(fc[i]) and fc[i] > 0):
                    continue
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                xs.append(float(fc[i]))
                ys.append(c1 / c0 - 1.0 - coin_mean[coin])

    n_cases = len(xs)
    x = np.array(xs)
    y = np.array(ys)

    slope = None
    t_slope = None
    if n_cases >= 3 and np.ptp(x) > 0:
        lr = stats.linregress(x, y)
        slope = float(lr.slope)
        if lr.stderr is not None and np.isfinite(lr.stderr) and lr.stderr > 0:
            t_slope = float(lr.slope / lr.stderr)

    mean_excess = float(np.mean(y)) if n_cases > 0 else None
    support_pass = (mean_excess > 0) if mean_excess is not None else None

    reading = (
        "Cases are grid bars at positions 0, 5, 10, ... of each window with a forward close "
        "5 bars later in the same window, choppy calm and forecast > 0. The coin's mean 5-bar "
        "return is taken on the same grid over all bars of all its windows. The slope is the OLS "
        "slope of excess return on forecast, and its t is slope/stderr. The supporting check uses "
        "the same cases. The situation check takes a negative raw thin_fall value as the 3-day "
        "fall, or the 3-day close return where the raw value is missing."
    )

    if n_cases < MIN_CASES:
        status = "not observable"
        decided_by = (
            f"Only {n_cases} cases, fewer than the plan's minimum of 30, "
            "so the data cannot show the idea."
        )
    elif t_slope is None:
        status = "inconclusive"
        decided_by = (
            "The slope's t could not be computed (no spread in the forecast "
            "or a zero standard error)."
        )
    elif t_slope >= 2 and support_pass:
        status = "confirmed"
        decided_by = "The slope's t is 2 or more and the mean excess 5-bar return is above 0."
    elif t_slope <= -2:
        status = "rejected"
        decided_by = (
            "The slope's t is -2 or less: gains shrink as the fall gets deeper and lighter."
        )
    elif t_slope >= 2:
        status = "inconclusive"
        decided_by = "The slope's t is 2 or more, but the mean excess 5-bar return is at or below 0."
    else:
        status = "inconclusive"
        decided_by = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {
            "agreement": (float(agreement) if agreement is not None else None),
            "passed": bool(passed),
        },
        "main_measure": {
            "name": "slope of excess 5-bar forward return on forecast",
            "value": slope,
            "statistic": (
                {"name": "regression slope t", "value": t_slope}
                if t_slope is not None else None
            ),
            "threshold": "confirm if t >= 2 (with mean excess > 0); reject if t <= -2",
        },
        "supporting_check": {
            "name": "mean excess 5-bar return over cases with forecast > 0 is above 0",
            "value": mean_excess,
            "passed": (bool(support_pass) if support_pass is not None else None),
        },
        "counts": {"cases": int(n_cases)},
        "decided_by": decided_by,
        "reading": reading,
    }
