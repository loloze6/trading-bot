import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    BAND = 2.0
    COMP = "rejected_high"
    FLAT_COL = "debug_info.components.%s.last_history_value" % COMP

    def _raw_from_dict(v):
        if v is None:
            return np.nan
        if isinstance(v, float) and np.isnan(v):
            return np.nan
        d = v
        if isinstance(v, str):
            try:
                d = json.loads(v)
            except Exception:
                return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(COMP)
        if isinstance(c, dict):
            x = c.get("last_history_value")
            try:
                return float(x) if x is not None else np.nan
            except Exception:
                return np.nan
        return np.nan

    def _recompute(df):
        # NewHighGatedUpperWickVolumeComponent from prices, inside the window (fallback only)
        h = df["high"].astype(float)
        l = df["low"].astype(float)
        o = df["open"].astype(float)
        c = df["close"].astype(float)
        v = df["volume"].astype(float)
        prior_high = h.shift(1).rolling(20, min_periods=20).max()
        mean_rng = (h - l).shift(1).rolling(20, min_periods=20).mean()
        mean_vol = v.shift(1).rolling(20, min_periods=20).mean()
        shadow = h - np.maximum(o, c)
        prod = (shadow / mean_rng) * (v / mean_vol)
        out = pd.Series(np.where(h > prior_high, prod, 0.0), index=df.index)
        out[prior_high.isna() | mean_rng.isna() | mean_vol.isna()] = np.nan
        return out

    def _raw(df):
        if FLAT_COL in df.columns:
            raw = pd.to_numeric(df[FLAT_COL], errors="coerce")
        elif "debug_info.components" in df.columns:
            raw = df["debug_info.components"].apply(_raw_from_dict).astype(float)
        else:
            raw = pd.Series(np.nan, index=df.index)
        if raw.isna().any():
            rc = _recompute(df)
            raw = raw.where(raw.notna(), rc)
        return raw

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            f = pd.to_numeric(df["forecast"], errors="coerce")
            raw = _raw(df)
            active = f.notna() & (f != 0)
            agree = active & (raw > 0) & (f < 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())
    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "OLS slope of drift-adjusted 3-bar return on abs forecast"
    threshold = "confirm: slope < 0 with day-clustered t <= -2 and supporting check passes; reject: slope > 0 with t >= +2; else inconclusive; minimum 30 cases on 20 distinct days"
    sup_name = "mean drift-adjusted 3-bar fall of the cases > 0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on short side": n_agree},
            "decided_by": "Fewer than 90% of the bars with a nonzero forecast are short bars on a positive NewHighGatedUpperWickVolume product (a new 20-day high with an upper shadow), so the forecast does not follow the plan's situation.",
            "reading": "The situation is read as the component's raw value being strictly positive, with the expected side short (forecast < 0).",
        }

    # ---------- 2. criterion ----------
    xs, ys, days = [], [], []
    for coin, wins in bars.items():
        # coin's normal 3-bar drift: non-overlapping 3-bar returns over all its windows
        drift_rets = []
        frames = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            frames.append(df)
            c = df["close"].astype(float).values
            for p in range(0, len(c) - H, H):
                if np.isfinite(c[p]) and np.isfinite(c[p + H]) and c[p] > 0:
                    drift_rets.append(c[p + H] / c[p] - 1.0)
        if len(drift_rets) == 0:
            continue
        drift = float(np.mean(drift_rets))

        for df in frames:
            f = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            in_reg = ((df["regime_trend"].astype(str) == "rising") &
                      (df["regime_agitation"].astype(str) == "agitated")).values
            feff = np.where(in_reg, f, 0.0)
            c = df["close"].astype(float).values
            ts = pd.to_datetime(df["timestamp"], utc=True)
            n = len(df)
            # short bets: rise of the short forecast's magnitude by >= band from its lowest level since last bet
            ref = 0.0
            bet = np.zeros(n, dtype=bool)
            for i in range(n):
                if feff[i] >= 0:
                    ref = 0.0
                    continue
                m = -feff[i]
                if m - ref >= BAND - 1e-12:
                    bet[i] = True
                    ref = m
                else:
                    ref = min(ref, m)
            # once per 3-bar grid cell of the window
            for start in range(0, n, H):
                idx = [i for i in range(start, min(start + H, n)) if bet[i]]
                if not idx:
                    continue
                i = idx[0]
                if i + H >= n:
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] > 0):
                    continue
                r = c[i + H] / c[i] - 1.0
                xs.append(abs(feff[i]))
                ys.append(r - drift)
                days.append(ts.iloc[i].strftime("%Y-%m-%d"))

    n_cases = len(xs)
    n_days = len(set(days))
    counts = {"cases": n_cases, "distinct days": n_days}
    reading = ("Cases are short bets (forecast magnitude rising >= 2 points from its lowest level since the last bet) on bars "
               "in the plan's rising-agitated regime read from regime_trend/regime_agitation, first such bet per 3-bar grid cell "
               "of each window; the t is the OLS slope over a day-clustered (cases summed per day, G/(G-1) corrected) standard error.")

    slope = None
    tval = None
    sup_val = None
    sup_pass = None
    if n_cases >= 2:
        x = np.asarray(xs, float)
        y = np.asarray(ys, float)
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        if sxx > 0:
            slope = float(np.sum(xc * y) / sxx)
            intercept = y.mean() - slope * x.mean()
            e = y - intercept - slope * x
            sc = pd.Series(xc * e).groupby(pd.Series(days)).sum().values
            G = len(sc)
            var = float(np.sum(sc ** 2)) / sxx ** 2
            if G > 1:
                var *= G / (G - 1.0)
            if var > 0:
                tval = float(slope / np.sqrt(var))
        sup_val = float(np.mean(-y))
        sup_pass = bool(sup_val > 0)
    elif n_cases == 1:
        sup_val = float(-ys[0])
        sup_pass = bool(sup_val > 0)

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "day-clustered OLS slope t", "value": tval} if tval is not None else None),
            "threshold": threshold}
    sup = {"name": sup_name, "value": sup_val, "passed": sup_pass}
    sc_out = {"agreement": (float(agreement) if agreement is not None else None), "passed": True}

    if n_cases < 30 or n_days < 20:
        status = "not observable"
        decided = "The plan's minimum of 30 cases on at least 20 distinct days is not reached (%d cases on %d days)." % (n_cases, n_days)
    elif slope is None or tval is None:
        status = "inconclusive"
        decided = "The slope's t cannot be computed (no spread in the forecast magnitudes or zero error), so neither the confirm nor the reject rule is met."
    elif slope < 0 and tval <= -2:
        if sup_pass:
            status = "confirmed"
            decided = "The slope is negative with t <= -2 and the mean drift-adjusted fall is above 0: confirm rule met."
        else:
            status = "inconclusive"
            decided = "The slope is negative with t <= -2 but the supporting check (mean drift-adjusted fall above 0) fails."
    elif slope > 0 and tval >= 2:
        status = "rejected"
        decided = "The slope is positive with t >= +2: reject rule met."
    else:
        status = "inconclusive"
        decided = "The slope's |t| is below 2: inconclusive rule."

    return {
        "status": status,
        "situation_check": sc_out,
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
