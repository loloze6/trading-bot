import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "vol_growth"
    H = 5

    def _extract_raw(df):
        """Raw value of the component (last_history_value), from the flat column,
        or from the nested 'debug_info.components' column, else recomputed from volume."""
        n = len(df)
        raw = pd.Series(np.nan, index=df.index, dtype=float)
        flat = f"debug_info.components.{COMP}.last_history_value"
        if flat in df.columns:
            raw = pd.to_numeric(df[flat], errors="coerce").astype(float)
        elif "debug_info.components" in df.columns:
            vals = []
            for v in df["debug_info.components"].values:
                x = np.nan
                try:
                    d = v
                    if isinstance(d, str):
                        d = json.loads(d)
                    if isinstance(d, dict):
                        c = d.get(COMP)
                        if isinstance(c, str):
                            c = json.loads(c)
                        if isinstance(c, dict):
                            lv = c.get("last_history_value")
                            if lv is not None:
                                x = float(lv)
                except Exception:
                    x = np.nan
                vals.append(x)
            raw = pd.Series(vals, index=df.index, dtype=float)
        # recompute from prices where missing (inside the window only)
        if raw.isna().any() and "volume" in df.columns:
            vol = pd.to_numeric(df["volume"], errors="coerce").astype(float)
            recent = vol.rolling(30, min_periods=30).mean()
            prior = recent.shift(30)
            with np.errstate(divide="ignore", invalid="ignore"):
                rc = np.log(recent / prior)
            rc = rc.replace([np.inf, -np.inf], np.nan)
            raw = raw.fillna(rc)
        return raw

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float)
            raw = _extract_raw(df)
            active = fc.notna() & (fc != 0)
            if not active.any():
                continue
            exp_sign = -np.sign(raw[active].values)  # grown volume -> short, shrunk -> long
            got_sign = np.sign(fc[active].values)
            ok = np.isfinite(exp_sign) & (exp_sign != 0) & (exp_sign == got_sign)
            n_active += int(active.sum())
            n_agree += int(ok.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.90)

    main_name = "mean of (forecast/10) x (5-bar return minus coin's mean 5-bar return), on a non-overlapping 5-bar grid where forecast != 0, same-day cases summed"
    threshold = "confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2; otherwise inconclusive; fewer than 30 independent days -> not enough cases"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("No active bars: the forecast is never non-zero, so the situation cannot be checked."
                           if n_active == 0 else
                           f"Only {n_agree} of {n_active} active bars have a forecast sign opposite to the sign of the 30-day log volume change, below the 90% required."),
            "reading": "The expected side on each bar is the opposite of the sign of the raw log volume ratio (grown volume short, shrunk volume long); the regime is not part of this check.",
        }

    # ---------- 2. criterion ----------
    # coin's mean 5-bar return over all its windows (non-overlapping grid)
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").astype(float).values
            for i in range(0, len(c) - H, H):
                if np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0:
                    rets.append(c[i + H] / c[i] - 1.0)
        coin_mean[coin] = float(np.mean(rets)) if rets else np.nan

    cases = []  # (day, product)
    for coin, wins in bars.items():
        m = coin_mean.get(coin, np.nan)
        if not np.isfinite(m):
            continue
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").astype(float).values
            fc = pd.to_numeric(df["forecast"], errors="coerce").astype(float).values
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            for i in range(0, len(df), H):
                if i + H >= len(df):
                    break
                f = fc[i]
                if not np.isfinite(f) or f == 0:
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                if pd.isna(ts.iloc[i]):
                    continue
                r = c[i + H] / c[i] - 1.0
                cases.append((ts.iloc[i].floor("D"), (f / 10.0) * (r - m)))

    n_cases = len(cases)
    if n_cases > 0:
        cdf = pd.DataFrame(cases, columns=["day", "prod"])
        daily = cdf.groupby("day")["prod"].sum()
        n_days = int(len(daily))
        mean_case = float(cdf["prod"].mean())
    else:
        daily = pd.Series(dtype=float)
        n_days = 0
        mean_case = None

    t = None
    if n_days >= 2:
        sd = float(daily.std(ddof=1))
        if sd > 0:
            t = float(daily.mean() / (sd / np.sqrt(n_days)))

    counts = {"independent cases (days) in the regime": n_days, "cases (coin-bars on the grid)": n_cases}
    reading = ("The sample is the grid bars (positions 0,5,10,... of each window with a full 5-bar return inside it) where the forecast is not 0, "
               "the coin's mean 5-bar return is taken on the same non-overlapping grid over all its windows, the value is the mean product per case "
               "and its t is the ordinary t of the per-day sums of the products.")

    if n_days < 30:
        status = "not observable"
        decided = f"Only {n_days} independent days in the regime, fewer than the plan's minimum of 30."
    elif t is None:
        status = "inconclusive"
        decided = "The t of the mean cannot be computed (no dispersion across days), so neither the confirm nor the reject rule is met."
    elif mean_case > 0 and t >= 2:
        status = "confirmed"
        decided = "The mean is above 0 with t >= 2: shrunk volume is followed by larger excess returns than grown volume."
    elif mean_case < 0 and t <= -2:
        status = "rejected"
        decided = "The mean is below 0 with t <= -2: grown volume is followed by larger excess returns than shrunk volume."
    else:
        status = "inconclusive"
        decided = "The t lies between -2 and 2 (or its sign disagrees with the mean), which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": None if mean_case is None else float(mean_case),
            "statistic": None if t is None else {"name": "t of the mean (same-day cases summed)", "value": float(t)},
            "threshold": threshold,
        },
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
