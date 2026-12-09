import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.young_fall_bounce.last_history_value"

    def _day_keys(ts):
        s = pd.Series(ts)
        if pd.api.types.is_numeric_dtype(s):
            v = s.astype(float)
            unit = "ms" if v.abs().max() > 1e11 else "s"
            d = pd.to_datetime(v, unit=unit, utc=True)
        else:
            d = pd.to_datetime(s, utc=True, errors="coerce")
        return d.dt.strftime("%Y-%m-%d").values

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = pd.to_numeric(df[RAW], errors="coerce") if RAW in df.columns else pd.Series(np.nan, index=df.index)
            close = pd.to_numeric(df["close"], errors="coerce")
            rise = close / close.shift(10) - 1.0  # inside the window only
            active = fc.notna() & (fc != 0)
            # situation: component rise x youth is positive (a 10-day rise inside the young falling run);
            # where the 10-day rise is computable from prices inside the window, it must be positive too
            sit = (raw > 0) & (rise.isna() | (rise > 0))
            ok = active & sit & (fc > 0)
            n_active += int(active.sum())
            n_agree += int(ok.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    main_name = "OLS slope of 5-bar forward return minus coin holding mean on forecast, falling-regime grid cases pooled"
    threshold = "confirm if slope t >= 2 and supporting check passes; reject if t <= -2; else inconclusive"
    sup_name = "mean 5-bar excess return on positive-forecast falling-regime grid cases > 0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": "Fewer than 90% of bars with a non-zero forecast are long bars where the component (10-day rise x youth of the falling run) is positive, so the forecast does not follow the plan's situation and side.",
            "reading": "The situation was taken as the raw component value being positive (with a positive 10-day price rise where computable within the window), on the long side.",
        }

    # ---------- 2. criterion ----------
    # holding: each coin's mean 5-bar return over all its windows (grid bars, all regimes)
    rows = []
    hold = {}
    for coin, wins in bars.items():
        allret = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            n = len(df)
            idx = np.arange(0, n, H)
            idx = idx[idx + H < n]
            if len(idx) == 0:
                continue
            fwd = close[idx + H] / close[idx] - 1.0
            fc = pd.to_numeric(df["forecast"], errors="coerce").values[idx]
            trend = df["regime_trend"].astype(str).values[idx]
            days = _day_keys(df["timestamp"])[idx]
            allret.extend(list(fwd[np.isfinite(fwd)]))
            for k in range(len(idx)):
                rows.append((coin, fwd[k], fc[k], trend[k], days[k]))
        hold[coin] = float(np.mean(allret)) if len(allret) else np.nan

    d = pd.DataFrame(rows, columns=["coin", "fwd", "fc", "trend", "day"])
    if len(d):
        d["hold"] = d["coin"].map(hold)
        d["ex"] = d["fwd"] - d["hold"]
        d = d[(d["trend"] == "falling") & np.isfinite(d["ex"]) & np.isfinite(d["fc"])].copy()
    else:
        d = pd.DataFrame(columns=["coin", "fwd", "fc", "trend", "day", "hold", "ex"])

    n_fall = int(len(d))
    pos = d[d["fc"] > 0] if n_fall else d
    n_pos = int(len(pos))
    n_days = int(d["day"].nunique()) if n_fall else 0

    mean_pos = float(pos["ex"].mean()) if n_pos > 0 else None
    sup_pass = (mean_pos is not None and mean_pos > 0)

    slope = None
    tval = None
    if n_fall >= 3:
        x = d["fc"].values.astype(float)
        y = d["ex"].values.astype(float)
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        if sxx > 0:
            b = float(np.sum(xc * (y - y.mean())) / sxx)
            a = y.mean() - b * x.mean()
            e = y - a - b * x
            sc = pd.Series(xc * e).groupby(d["day"].values).sum().values
            se = float(np.sqrt(np.sum(sc ** 2)) / sxx)
            slope = b
            tval = (b / se) if se > 0 else None

    counts = {
        "grid cases with a positive forecast": n_pos,
        "falling-regime grid cases": n_fall,
        "days of the falling-regime grid cases": n_days,
    }
    reading = ("Cases are falling-regime bars (regime_trend) at positions 0,5,10,... of each window with a 5-bar return inside it, holding is the coin's mean 5-bar grid return over all its windows, "
               "the slope is OLS with intercept and a day-clustered standard error (x-centred residual products summed per day, no small-sample factor), "
               "and the supporting check and the positive-forecast count use the same falling-regime grid cases.")

    if n_pos < 30 or n_fall < 100:
        status = "not observable"
        decided = ("Fewer than 30 grid cases with a positive forecast" if n_pos < 30
                   else "Fewer than 100 falling-regime grid cases") + " were available, below the plan's minimum."
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in the forecast), which meets neither the confirm nor the reject rule."
    elif tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and positive-forecast cases have a positive mean excess return."
    elif tval >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the mean excess return on positive-forecast cases is 0 or below."
    elif tval <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": None if slope is None else float(slope),
            "statistic": None if tval is None else {"name": "slope t, day-clustered SE", "value": float(tval)},
            "threshold": threshold,
        },
        "supporting_check": {"name": sup_name, "value": mean_pos,
                             "passed": None if mean_pos is None else bool(sup_pass)},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
