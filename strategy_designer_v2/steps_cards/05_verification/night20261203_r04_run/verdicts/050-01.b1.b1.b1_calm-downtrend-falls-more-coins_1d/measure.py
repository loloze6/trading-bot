import numpy as np
import pandas as pd


def _to_datetime(s):
    if pd.api.types.is_numeric_dtype(s):
        v = pd.to_numeric(s, errors="coerce")
        med = np.nanmedian(np.abs(v.values)) if len(v) else 0
        if med > 1e17:
            unit = "ns"
        elif med > 1e14:
            unit = "us"
        elif med > 1e11:
            unit = "ms"
        else:
            unit = "s"
        return pd.to_datetime(v, unit=unit, utc=True)
    return pd.to_datetime(s, utc=True, errors="coerce")


def _scaled_return(close, period=7, vol_period=30):
    # Recompute VolatilityScaledReturnComponent from prices (used only where not recorded).
    ret_p = close / close.shift(period) - 1.0
    daily = close.pct_change()
    vol = daily.rolling(vol_period, min_periods=vol_period).std()
    out = ret_p / (vol * np.sqrt(period))
    return out.replace([np.inf, -np.inf], np.nan)


def measure(bars):
    H = 5
    RAW_COL = "debug_info.components.scaled_fall.last_history_value"

    # ---------------- 1. situation check ----------------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            recomputed = _scaled_return(close)
            if RAW_COL in df.columns:
                raw = pd.to_numeric(df[RAW_COL], errors="coerce")
                val = raw.where(raw.notna(), recomputed)
            else:
                val = recomputed
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (val <= -1.0) & (fc < 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean short-signed unusual 5-bar move on forecast<0 grid cases"
    threshold = "confirm: mean > 0 with t >= 2 and positive slope; reject: mean < 0 with t <= -2"
    reading_base = ("Agreement is the share of bars with forecast != 0 whose 7-day volatility-scaled return "
                    "(recorded scaled_fall raw value, recomputed from closes where missing) is <= -1 with a negative forecast; "
                    "the day-clustered t uses per-day summed deviations with a D/(D-1) correction, independent cases are the "
                    "distinct days of grid cases, the slope is an OLS of the short-signed unusual move on |forecast|, and the "
                    "plan's minimum of 30 independent cases is applied as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of the active bars are bars with a 7-day scaled return of at most -1 "
                           "on the short side, so the config does not do what the Fidelity's situation says."
                           if n_active > 0 else "The record has no active bars, so the situation cannot be matched."),
            "reading": reading_base,
        }

    # ---------------- 2. criterion ----------------
    cases = []  # (coin, day, ret, |forecast|)
    drift = {}
    for coin, wins in bars.items():
        grid_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            ts = _to_datetime(df["timestamp"])
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                grid_rets.append(r)
                f = fc[i]
                if np.isfinite(f) and f < 0:
                    t0 = ts.iloc[i]
                    if pd.isna(t0):
                        continue
                    coin_cases.append((coin, t0.floor("D"), r, abs(float(f))))
        if grid_rets:
            drift[coin] = float(np.mean(grid_rets))
            cases.extend(coin_cases)

    if cases:
        cdf = pd.DataFrame(cases, columns=["coin", "day", "ret", "absf"])
        cdf["u"] = -(cdf["ret"] - cdf["coin"].map(drift))
        cdf = cdf.dropna(subset=["u", "absf"])
    else:
        cdf = pd.DataFrame(columns=["coin", "day", "ret", "absf", "u"])

    n_cases = int(len(cdf))
    n_days = int(cdf["day"].nunique()) if n_cases else 0

    mean_u = float(cdf["u"].mean()) if n_cases else None
    t_val = None
    if n_cases > 0 and n_days > 1:
        dev = cdf["u"] - mean_u
        s_day = dev.groupby(cdf["day"]).sum().values
        var = (n_days / (n_days - 1.0)) * np.sum(s_day ** 2) / (n_cases ** 2)
        se = np.sqrt(var)
        t_val = float(mean_u / se) if se > 0 else None

    slope = None
    if n_cases >= 2:
        x = cdf["absf"].values.astype(float)
        y = cdf["u"].values.astype(float)
        if np.var(x) > 0:
            slope = float(np.sum((x - x.mean()) * (y - y.mean())) / np.sum((x - x.mean()) ** 2))
    slope_passed = None if slope is None else bool(slope > 0)

    counts = {"grid cases": n_cases, "independent cases (same-day cases merged)": n_days}

    if n_days < 30:
        status = "not observable"
        decided = f"Only {n_days} independent cases (grid cases, same-day merged), below the plan's minimum of 30."
    elif t_val is not None and mean_u > 0 and t_val >= 2 and slope_passed:
        status = "confirmed"
        decided = "The mean short-signed unusual move is above 0 with t >= 2 and the supporting slope is positive."
    elif t_val is not None and mean_u < 0 and t_val <= -2:
        status = "rejected"
        decided = "The mean short-signed unusual move is below 0 with t <= -2: the large calm-downtrend falls reverse."
    elif t_val is not None and t_val >= 2 and not slope_passed:
        status = "inconclusive"
        decided = "t >= 2 but the supporting slope is at or below 0, which the plan calls inconclusive."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (or cannot be computed), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": mean_u,
            "statistic": None if t_val is None else {"name": "t of the mean, same-day cases taken together", "value": t_val},
            "threshold": threshold,
        },
        "supporting_check": {"name": "OLS slope of short-signed unusual move on |forecast|", "value": slope,
                             "passed": slope_passed},
        "counts": counts,
        "decided_by": decided,
        "reading": reading_base,
    }
