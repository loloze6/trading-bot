import json
import numpy as np
import pandas as pd


def _component_raw(cell, comp_id):
    """Return last_history_value of a component from a debug_info.components cell, or NaN."""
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
    c = d.get(comp_id)
    if not isinstance(c, dict):
        return np.nan
    v = c.get("last_history_value")
    try:
        return float(v)
    except Exception:
        return np.nan


def _day_fall_raw(df):
    flat = "debug_info.components.day_fall.last_history_value"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
    if "debug_info.components" in df.columns:
        return np.array([_component_raw(c, "day_fall") for c in df["debug_info.components"]], dtype=float)
    return np.full(len(df), np.nan)


def measure(bars):
    H = 3
    MIN_CASES = 100

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    n_active_uncomputable = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).to_numpy(dtype=float)
            raw_day = _day_fall_raw(df)
            n = len(df)
            for t in range(n):
                if fc[t] == 0:
                    continue
                # day's one-bar return: recorded raw value if present, else from prices
                r1 = raw_day[t]
                if not np.isfinite(r1):
                    r1 = close[t] / close[t - 1] - 1.0 if t >= 1 else np.nan
                # prior 5-day fall to the prior close: close[t-1] vs close[t-6]
                p5 = close[t - 1] / close[t - 6] - 1.0 if t >= 6 else np.nan
                if not (np.isfinite(r1) and np.isfinite(p5)):
                    n_active_uncomputable += 1
                    continue
                n_active += 1
                if r1 < 0 and p5 < 0 and fc[t] > 0:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of 3-bar excess forward return on forecast, grid bars with forecast > 0"
    threshold = "confirm: t >= 2 with forecast-weighted mean excess > 0; reject: t <= -2; fewer than 100 cases: inconclusive (not observable)"
    reading_base = ("Situation = 1-bar return < 0 (recorded day_fall raw value, else prices) and close[t-1] < close[t-6] inside the window, "
                    "long side; active bars whose 6 prior in-window bars are missing are left out of the agreement share")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars checked": int(n_active), "active bars not computable": int(n_active_uncomputable)},
            "decided_by": ("Fewer than 90 % of active bars are long bars on a down day after a 5-day fall to the prior close "
                           "(or no active bar could be checked), so the config does not do what the Fidelity says."),
            "reading": reading_base + ".",
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for t in range(0, n, H):
                if t + H >= n:
                    break
                fr = close[t + H] / close[t] - 1.0
                if not np.isfinite(fr):
                    continue
                coin_rows.append((coin, ts.iloc[t].normalize(), fc[t], fr))
        if not coin_rows:
            continue
        drift = float(np.mean([r[3] for r in coin_rows]))
        for c, d, f, fr in coin_rows:
            rows.append((c, d, f, fr - drift))

    cases = pd.DataFrame(rows, columns=["coin", "day", "f", "ex"])
    cases = cases[np.isfinite(cases["f"]) & (cases["f"] > 0) & np.isfinite(cases["ex"])]
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"grid cases with forecast > 0": n_cases, "days of cases": n_days}

    slope = None
    t_stat = None
    wmean = None
    if n_cases >= 3:
        x = cases["f"].to_numpy(dtype=float)
        y = cases["ex"].to_numpy(dtype=float)
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        if sxx > 0:
            b = float(np.sum(xc * (y - y.mean())) / sxx)
            a = y.mean() - b * x.mean()
            e = y - a - b * x
            score = pd.Series(xc * e).groupby(cases["day"].to_numpy()).sum().to_numpy()
            G = len(score)
            if G > 1:
                var_b = (G / (G - 1)) * float(np.sum(score ** 2)) / sxx ** 2
                if var_b > 0:
                    t_stat = float(b / np.sqrt(var_b))
            slope = b
    if n_cases > 0 and cases["f"].sum() > 0:
        wmean = float(np.sum(cases["ex"] * cases["f"]) / np.sum(cases["f"]))
    sup_pass = None if wmean is None else bool(wmean > 0)

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_cases} grid cases with forecast > 0, below the plan's minimum of 100."
    elif t_stat is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in the forecast or a single day), so it meets neither rule."
    elif t_stat >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the forecast-weighted mean excess return is positive."
    elif t_stat >= 2:
        status = "inconclusive"
        decided = "A confirming slope t with a forecast-weighted mean excess return of 0 or below is inconclusive."
    elif t_stat <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    reading = (reading_base + "; the drift is the coin's mean 3-bar return over all grid bars of all its windows, and "
               "'cases on the same day summed together' is read as a day-clustered standard error of the OLS slope "
               "(slope x residual contributions summed per UTC day, with a G/(G-1) correction).")

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if t_stat is None else {"name": "slope t, day-clustered", "value": t_stat},
            "threshold": threshold,
        },
        "supporting_check": {"name": "forecast-weighted mean excess 3-bar return > 0", "value": wmean, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
