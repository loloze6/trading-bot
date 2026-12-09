import numpy as np
import pandas as pd


def measure(bars):
    H = 14
    PERIOD = 28
    RAW_COL = "debug_info.components.smooth_drift.last_history_value"

    # ---------- 1. Situation check ----------
    # The situation is the 28-day return times the efficiency ratio, signed, on every day.
    # The outcome is a rise, so the side is long when the raw value is positive and short when it is negative.
    # standardise scales without centring, so the forecast's sign should equal the raw value's sign.
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce")
            if RAW_COL in d.columns:
                raw = pd.to_numeric(d[RAW_COL], errors="coerce")
            else:
                raw = pd.Series(np.nan, index=d.index)

            # Where the component is not recorded, recompute it from the window's own prices.
            ret = close / close.shift(PERIOD) - 1.0
            net = (close - close.shift(PERIOD)).abs()
            path = close.diff().abs().rolling(PERIOD, min_periods=PERIOD).sum()
            er = net / path.replace(0, np.nan)
            recomputed = ret * er
            raw = raw.where(raw.notna(), recomputed)

            active = fc.notna() & (fc != 0) & raw.notna()
            n_active += int(active.sum())
            agree = active & (np.sign(raw) == np.sign(fc)) & (raw != 0)
            n_agree += int(agree.sum())

    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    reading = (
        "Active bars are bars with a non-zero forecast and a raw value that is recorded or can be "
        "recomputed inside the window; the main slope's t is the date-clustered (summed per day) "
        "sandwich t with a G/(G-1) correction; the supporting check uses grid cases with |forecast| "
        "strictly below the median; the 300-grid-case minimum maps to 'not observable'."
    )

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": (
                "Fewer than 90% of active bars have a forecast whose sign matches the sign of the "
                "28-day efficiency-weighted return; the long-after-rise side is not followed."
            ),
            "reading": reading,
        }

    # ---------- 2. Grid cases ----------
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce").values
            fc = pd.to_numeric(d["forecast"], errors="coerce").values
            ts = pd.to_datetime(d["timestamp"], utc=True)
            n = len(d)
            for i in range(0, n, H):
                j = i + H
                if j >= n:
                    break
                if not (np.isfinite(close[i]) and np.isfinite(close[j]) and close[i] > 0):
                    continue
                rows.append({
                    "coin": coin,
                    "date": ts.iloc[i].normalize(),
                    "ret": close[j] / close[i] - 1.0,
                    "fc": fc[i],
                })

    cases = pd.DataFrame(rows, columns=["coin", "date", "ret", "fc"])
    if len(cases) > 0:
        # Each coin's mean 14-bar return is taken over all its windows' grid returns.
        coin_mean = cases.groupby("coin")["ret"].transform("mean")
        cases["excess"] = cases["ret"] - coin_mean
        cases = cases[np.isfinite(cases["fc"]) & np.isfinite(cases["excess"])].reset_index(drop=True)
    n_cases = int(len(cases))

    def clustered_slope(sub):
        if len(sub) < 3:
            return None, None
        x = sub["fc"].values.astype(float)
        y = sub["excess"].values.astype(float)
        xm = x - x.mean()
        sxx = float(np.sum(xm ** 2))
        if sxx <= 0:
            return None, None
        b = float(np.sum(xm * (y - y.mean())) / sxx)
        a = y.mean() - b * x.mean()
        e = y - a - b * x
        s = pd.Series(xm * e).groupby(sub["date"].values).sum()
        G = len(s)
        if G < 2:
            return b, None
        var = float(np.sum(s.values ** 2)) / sxx ** 2 * G / (G - 1)
        if var <= 0:
            return b, None
        return b, float(b / np.sqrt(var))

    slope, t = clustered_slope(cases) if n_cases > 0 else (None, None)
    n_days = int(cases["date"].nunique()) if n_cases > 0 else 0

    sup_slope = None
    n_ordinary = 0
    if n_cases > 0:
        med = float(np.median(np.abs(cases["fc"].values)))
        ordinary = cases[np.abs(cases["fc"]) < med].reset_index(drop=True)
        n_ordinary = int(len(ordinary))
        sup_slope, _ = clustered_slope(ordinary)
    sup_passed = None if sup_slope is None else bool(sup_slope > 0)

    main = {
        "name": "slope of next-14-bar excess return on forecast, pooled",
        "value": slope,
        "statistic": None if t is None else {"name": "slope t, cases summed per day", "value": t},
        "threshold": "t >= 2 to confirm (with ordinary-day slope > 0); t <= -2 to reject",
    }
    support = {
        "name": "slope on grid cases with |forecast| below its median",
        "value": sup_slope,
        "passed": sup_passed,
    }
    counts = {
        "grid cases": n_cases,
        "days": n_days,
        "ordinary-day cases": n_ordinary,
        "active bars": n_active,
    }

    if n_cases < 300:
        status = "not observable"
        decided = f"Only {n_cases} grid cases, below the plan's minimum of 300."
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t >= 2 and sup_passed:
        status = "confirmed"
        decided = "The main slope's t is 2 or more and the ordinary-day slope is above 0."
    elif t <= -2:
        status = "rejected"
        decided = "The main slope's t is -2 or less."
    elif t >= 2:
        status = "inconclusive"
        decided = "The main slope's t is 2 or more but the ordinary-day slope is 0 or below (or not computable)."
    else:
        status = "inconclusive"
        decided = "The main slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": support,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
