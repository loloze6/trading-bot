import numpy as np
import pandas as pd
from scipy import stats


def _to_ts(s):
    if pd.api.types.is_numeric_dtype(s):
        v = pd.to_numeric(s, errors="coerce")
        med = np.nanmedian(v.values) if len(v) else 0
        unit = "ms" if med > 1e11 else "s"
        return pd.to_datetime(v, unit=unit, utc=True, errors="coerce")
    return pd.to_datetime(s, utc=True, errors="coerce")


def measure(bars):
    H = 6
    BAND = 2.0
    VR_PERIOD = 30
    VR_MIN = 1.5
    MIN_CASES = 100
    eps = 1e-9

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    n_active_uncomputable = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            vol = pd.to_numeric(d["volume"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            prior_mean = vol.shift(1).rolling(VR_PERIOD, min_periods=VR_PERIOD).mean()
            vr = vol / prior_mean
            up = close > close.shift(1)
            computable = vr.notna() & close.shift(1).notna() & close.notna()
            sit = computable & (vr >= VR_MIN - eps) & up
            active = fc != 0
            act_c = active & computable
            n_active_uncomputable += int((active & ~computable).sum())
            n_active += int(act_c.sum())
            n_agree += int((act_c & sit & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "mean 6-bar return after each case minus the coin's normal 6-bar drift"
    threshold = "confirm: mean > 0 with day-pooled t >= 2 and slope > 0; reject: mean < 0 with t <= -2"
    reading_parts = [
        "Situation = close above prior close and volume >= 1.5x the mean of the 30 prior bars of the same window, long side; "
        "active bars whose 30-bar volume history or prior close is not in the window are left out of the agreement",
    ]

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars checked": n_active, "active bars not checkable": n_active_uncomputable},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are heavy (>=1.5x prior-30 mean volume) "
                           "up bars with a long forecast" if n_active > 0 else
                           "No checkable active bar: the forecast never matches the plan's heavy up-bar situation"),
            "reading": "; ".join(reading_parts) + ".",
        }

    # ---------- 2. criterion ----------
    # normal drift per coin: mean of non-overlapping 6-bar returns over all windows
    drift = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values
            for i in range(0, len(c) - H, H):
                a, b = c[i], c[i + H]
                if np.isfinite(a) and np.isfinite(b) and a > 0:
                    rets.append(b / a - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []  # (excess, forecast, day)
    for coin, wins in bars.items():
        if not np.isfinite(drift.get(coin, np.nan)):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            c = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0).values
            ts = _to_ts(d["timestamp"])
            n = len(d)
            # bets: rise of the long forecast of >= band from its lowest level since last bet (0 after flat)
            bet = np.zeros(n, dtype=bool)
            low = 0.0
            for i in range(n):
                f = fc[i]
                if f <= 0:
                    low = 0.0
                    continue
                if f - low >= BAND - eps:
                    bet[i] = True
                    low = f
                else:
                    low = min(low, f)
            # once per 6-bar grid cell: the first bet in the cell
            for start in range(0, n, H):
                idx = np.where(bet[start:min(start + H, n)])[0]
                if len(idx) == 0:
                    continue
                i = start + int(idx[0])
                if i + H >= n:
                    continue
                a, b = c[i], c[i + H]
                if not (np.isfinite(a) and np.isfinite(b) and a > 0):
                    continue
                ex = (b / a - 1.0) - drift[coin]
                day = ts.iloc[i]
                day = day.strftime("%Y-%m-%d") if pd.notna(day) else f"{coin}-{w}-{i}"
                cases.append((ex, float(fc[i]), day))

    n_cases = len(cases)
    days = sorted(set(x[2] for x in cases))
    n_days = len(days)

    mean_ex = None
    t_val = None
    slope = None
    if n_cases > 0:
        ex = np.array([x[0] for x in cases])
        fv = np.array([x[1] for x in cases])
        dy = np.array([x[2] for x in cases])
        mean_ex = float(ex.mean())
        if n_days >= 2:
            dev = pd.Series(ex - mean_ex).groupby(dy).sum().values
            var = (dev ** 2).sum() / (n_cases ** 2) * (n_days / (n_days - 1))
            se = np.sqrt(var)
            t_val = float(mean_ex / se) if se > 0 else None
        if n_cases >= 3 and np.std(fv) > 0:
            slope = float(stats.linregress(fv, ex).slope)

    counts = {"cases": n_cases, "days": n_days}
    slope_pass = None if slope is None else bool(slope > 0)

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_cases} cases across coins and windows, below the plan's minimum of 100."
    elif t_val is None:
        status = "inconclusive"
        decided = "The day-pooled t could not be computed, so neither the confirm nor the reject rule is met."
    elif mean_ex > 0 and t_val >= 2 and slope_pass:
        status = "confirmed"
        decided = "Mean excess 6-bar return above 0 with t >= 2 and a positive slope on the forecast (confirm rule)."
    elif mean_ex < 0 and t_val <= -2:
        status = "rejected"
        decided = "Mean excess 6-bar return below 0 with t <= -2 (reject rule)."
    elif t_val >= 2:
        status = "inconclusive"
        decided = "t >= 2 but the slope of excess return on forecast is at or below 0 (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "t between -2 and 2 (inconclusive rule)."

    reading_parts.append(
        "a case is the first long bet (forecast rise >= 2 points from its low since the last bet, from 0 after flat) "
        "in each 6-bar grid cell from each window's first row, measured from that bar's close over 6 bars inside the window, "
        "with the coin's drift as the mean of its non-overlapping 6-bar returns over all windows and the t pooling "
        "deviations by UTC day of the signal bar; fewer than 100 cases is reported as not observable"
    )

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_ex,
            "statistic": ({"name": "t of the mean, cases pooled by day", "value": t_val}
                          if t_val is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {"name": "OLS slope of excess 6-bar return on forecast at the case",
                             "value": slope, "passed": slope_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": "; ".join(reading_parts) + ".",
    }
