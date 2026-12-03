import json
import numpy as np
import pandas as pd


COMP_ID = "scaled_week_fall"
HORIZON = 3
MIN_CASES = 30
MIN_DAYS = 20


def _component_raw(df):
    """Raw value of the config's component (last_history_value), NaN where not recorded."""
    flat = f"debug_info.components.{COMP_ID}.last_history_value"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
    out = np.full(len(df), np.nan)
    if "debug_info.components" in df.columns:
        for i, v in enumerate(df["debug_info.components"].to_numpy()):
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(COMP_ID)
                if isinstance(c, dict):
                    x = c.get("last_history_value")
                    try:
                        out[i] = float(x)
                    except (TypeError, ValueError):
                        pass
    return out


def _price_scaled_week(close):
    """Fallback: 7-day return / 30-day std of daily returns, inside the window only."""
    s = pd.Series(close, dtype=float)
    r7 = s / s.shift(7) - 1.0
    sd = s.pct_change().rolling(30, min_periods=2).std()
    val = r7 / sd
    # the sign only needs the 7-day return; keep it when the std is not yet available
    val = val.where(sd.notna() & (sd > 0), r7)
    return val.to_numpy(dtype=float)


def measure(bars):
    # ---------------- 1. situation check ----------------
    n_active = 0
    n_agree = 0
    n_unknown = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            raw = _component_raw(df)
            fb = _price_scaled_week(close)
            raw = np.where(np.isnan(raw), fb, raw)
            active = np.isfinite(fc) & (fc != 0)
            for i in np.where(active)[0]:
                if not np.isfinite(raw[i]):
                    n_unknown += 1
                    continue
                n_active += 1
                if raw[i] < 0 and fc[i] > 0:
                    n_agree += 1
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9) if n_active > 0 else True

    reading = ("Situation = raw scaled 7-day return below 0 (from last_history_value, else recomputed from closes "
               "inside the window) with forecast > 0, active bars whose sign cannot be computed left out; "
               "the weighted t sums each case's weighted deviation from the weighted mean per UTC day "
               "(clustered standard error with n/(n-1) correction); the top half is the floor(n/2) cases "
               "with the largest forecast (ties by time), the bottom half the rest; the coin's mean 3-bar "
               "return is taken on the same non-overlapping grid over all its windows.")

    main_name = "forecast-weighted mean excess 3-bar return (grid, forecast > 0)"
    main_thr = "confirm: > 0 with t >= 2 (and top-minus-bottom > 0); reject: < 0 with t <= -2"

    if n_active > 0 and not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"cases": None, "distinct days": None},
            "decided_by": (f"Only {agreement:.1%} of active bars are long on bars with a negative 7-day "
                           "scaled return, below the 90 % the plan's situation (a down week, long) requires."),
            "reading": reading,
        }

    # ---------------- 2. criterion ----------------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_cases = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            for i in range(0, n - HORIZON, HORIZON):
                c0, c1 = close[i], close[i + HORIZON]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 <= 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                if np.isfinite(fc[i]) and fc[i] > 0:
                    coin_cases.append((ts.iloc[i].normalize(), fc[i], r, ts.iloc[i]))
        if not coin_rets:
            continue
        mu = float(np.mean(coin_rets))
        for day, f, r, t in coin_cases:
            rows.append({"coin": coin, "day": day, "f": f, "x": r - mu, "ts": t})

    cases = pd.DataFrame(rows, columns=["coin", "day", "f", "x", "ts"])
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct days": n_days}
    sit = {"agreement": (float(agreement) if agreement is not None else None), "passed": bool(passed)}

    value = None
    tstat = None
    if n_cases > 0 and cases["f"].sum() > 0:
        f = cases["f"].to_numpy(float)
        x = cases["x"].to_numpy(float)
        W = f.sum()
        value = float((f * x).sum() / W)
        dev = (f / W) * (x - value)
        D = pd.Series(dev).groupby(cases["day"].to_numpy()).sum().to_numpy()
        G = len(D)
        if G > 1:
            var = (G / (G - 1)) * float((D ** 2).sum())
            if var > 0:
                tstat = float(value / np.sqrt(var))

    diff = None
    if n_cases >= 2:
        s = cases.sort_values(["f", "ts"], ascending=[False, True]).reset_index(drop=True)
        k = n_cases // 2
        top = s.iloc[:k]["x"]
        bot = s.iloc[k:]["x"]
        if len(top) and len(bot):
            diff = float(top.mean() - bot.mean())
    sup_pass = (diff > 0) if diff is not None else None

    main = {"name": main_name, "value": value,
            "statistic": ({"name": "t of weighted mean, same-day deviations summed", "value": tstat}
                          if tstat is not None else None),
            "threshold": main_thr}
    sup = {"name": "mean excess return, top half minus bottom half of forecast", "value": diff,
           "passed": sup_pass}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        status = "not observable"
        decided = (f"Minimum counts not reached: {n_cases} cases (min {MIN_CASES}) and "
                   f"{n_days} distinct days (min {MIN_DAYS}).")
    elif value is None or tstat is None:
        status = "inconclusive"
        decided = "The weighted mean or its t could not be computed, so neither confirm nor reject is met."
    elif value > 0 and tstat >= 2 and sup_pass:
        status = "confirmed"
        decided = ("Confirm: the forecast-weighted mean excess return is above 0 with t >= 2 and the "
                   "top-half minus bottom-half difference is above 0.")
    elif value < 0 and tstat <= -2:
        status = "rejected"
        decided = "Reject: the forecast-weighted mean excess return is below 0 with t <= -2."
    elif tstat >= 2:
        status = "inconclusive"
        decided = "Inconclusive: t >= 2 but the supporting check (top minus bottom half above 0) fails."
    else:
        status = "inconclusive"
        decided = "Inconclusive: the t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": sit,
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
