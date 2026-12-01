import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "scaled_fall"
    FLAT_COL = "debug_info.components.%s.last_history_value" % COMP

    def _extract_raw(cell):
        if cell is None:
            return np.nan
        if isinstance(cell, float) and np.isnan(cell):
            return np.nan
        obj = cell
        if isinstance(obj, str):
            try:
                obj = json.loads(obj)
            except Exception:
                return np.nan
        if isinstance(obj, dict):
            comp = obj.get(COMP)
            if comp is None and "components" in obj and isinstance(obj["components"], dict):
                comp = obj["components"].get(COMP)
            if isinstance(comp, dict):
                v = comp.get("last_history_value")
                try:
                    return float(v)
                except Exception:
                    return np.nan
        return np.nan

    def _raw_series(df):
        if FLAT_COL in df.columns:
            raw = pd.to_numeric(df[FLAT_COL], errors="coerce")
        elif "debug_info.components" in df.columns:
            raw = df["debug_info.components"].apply(_extract_raw).astype(float)
        else:
            raw = pd.Series(np.nan, index=df.index)
        # where the component is not recorded, rebuild its sign from prices:
        # its raw value is the 1-day return over a positive std, so its sign is the return's sign
        ret_prev = df["close"].astype(float) / df["close"].astype(float).shift(1) - 1.0
        raw = raw.where(raw.notna(), ret_prev)
        return raw

    def _clustered_mean_t(u, days):
        n = len(u)
        m = float(np.mean(u))
        d = pd.Series(u - m).groupby(days.values).sum().values
        G = len(d)
        if n < 2 or G < 2:
            return m, None
        var = (d ** 2).sum() / n ** 2 * G / (G - 1)
        if var <= 0:
            return m, None
        return m, float(m / np.sqrt(var))

    def _clustered_slope_t(y, x, days):
        n = len(y)
        if n < 3:
            return None, None
        xc = x - x.mean()
        sxx = float((xc ** 2).sum())
        if sxx <= 0:
            return None, None
        b = float((xc * (y - y.mean())).sum() / sxx)
        a = y.mean() - b * x.mean()
        e = y - a - b * x
        s = pd.Series(xc * e).groupby(days.values).sum().values
        G = len(s)
        if G < 2:
            return b, None
        var = (s ** 2).sum() / sxx ** 2 * G / (G - 1)
        if var <= 0:
            return b, None
        return b, float(b / np.sqrt(var))

    # ---- 1. situation check ----
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _raw_series(df)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw < 0) & (fc > 0)
            n_agree += int(agree.sum())
    agreement = float(n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "mean next-day unusual move over bars with forecast > 0 (return minus coin's all-window mean daily return)"
    threshold = "confirm: mean > 0 with day-pooled t >= 2 and slope > 0 with t >= 2; reject: mean < 0 with t <= -2 or slope < 0 with t <= -2"
    reading = ("Situation = bars where the raw scaled return is below 0 (a down day) with a positive forecast (long), the regime being checked separately; "
               "cases are all bars with forecast > 0 having a next close in the same window (horizon 1 bar, so every bar is on the grid); "
               "the coin's mean daily return is over every 1-bar return of all its windows; day-pooled t uses deviations summed per UTC day "
               "(cluster-robust, G/(G-1) correction); the plan's 'fewer than 30 distinct case days' is applied as the minimum count (not observable).")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90 % of the active bars are down days (raw scaled return < 0) with a long forecast, "
                           "as the plan's situation and side require." if n_active > 0 else
                           "No active bar in the record, so the config's forecast cannot be shown to follow the plan's situation."),
            "reading": reading,
        }

    # ---- 2. criterion ----
    us, xs, ds = [], [], []
    for coin, wins in bars.items():
        rets = []
        frames = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce")
            r1 = c.shift(-1) / c - 1.0
            rets.append(r1.dropna().values)
            frames.append((df, r1))
        if not rets:
            continue
        allr = np.concatenate(rets)
        if len(allr) == 0:
            continue
        mu = float(np.mean(allr))
        for df, r1 in frames:
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            ts = pd.to_datetime(df["timestamp"], utc=True)
            mask = (fc > 0) & r1.notna()
            if mask.sum() == 0:
                continue
            us.append((r1[mask] - mu).values)
            xs.append(fc[mask].values.astype(float))
            ds.append(ts[mask].dt.floor("D").values)

    if us:
        u = np.concatenate(us)
        x = np.concatenate(xs)
        days = pd.Series(np.concatenate(ds))
    else:
        u = np.array([])
        x = np.array([])
        days = pd.Series([], dtype="datetime64[ns]")

    n_cases = int(len(u))
    n_days = int(days.nunique()) if n_cases else 0
    counts = {"cases": n_cases, "distinct case days": n_days}

    if n_days < 30:
        mval = float(np.mean(u)) if n_cases else None
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": mval, "statistic": None, "threshold": threshold},
            "supporting_check": {"name": "slope of next-day unusual move on forecast (day-pooled t)", "value": None, "passed": None},
            "counts": counts,
            "decided_by": "Fewer than 30 distinct case days, the plan's minimum, so the data could not show the idea.",
            "reading": reading,
        }

    m, t_m = _clustered_mean_t(u, days)
    b, t_b = _clustered_slope_t(u, x, days)

    sup_pass = bool(b is not None and t_b is not None and b > 0 and t_b >= 2)
    main_conf = bool(t_m is not None and m > 0 and t_m >= 2)
    rej_main = bool(t_m is not None and m < 0 and t_m <= -2)
    rej_slope = bool(b is not None and t_b is not None and b < 0 and t_b <= -2)

    if main_conf and sup_pass:
        status = "confirmed"
        decided = "The mean unusual move is above 0 with t >= 2 and the slope on the forecast is positive with t >= 2 (the confirm rule)."
    elif rej_main or rej_slope:
        status = "rejected"
        if rej_main and rej_slope:
            decided = "The mean unusual move is below 0 with t <= -2 and the slope is negative with t <= -2 (the reject rule)."
        elif rej_main:
            decided = "The mean unusual move is below 0 with t <= -2 (the reject rule)."
        else:
            decided = "The slope of the unusual move on the forecast is negative with t <= -2 (the reject rule)."
    else:
        status = "inconclusive"
        if main_conf and not sup_pass:
            decided = "The mean unusual move is positive with t >= 2 but the slope is not positive with t >= 2 (the inconclusive rule)."
        else:
            decided = "Neither the confirm nor the reject rule is met (the inconclusive rule: any other result)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": float(m),
            "statistic": ({"name": "t of the mean, cases of one day pooled", "value": float(t_m)} if t_m is not None else None),
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "slope of next-day unusual move on forecast (t, day-pooled: %s)" % (None if t_b is None else round(float(t_b), 4)),
            "value": (float(b) if b is not None else None),
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
