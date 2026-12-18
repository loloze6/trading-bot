import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 20
    BAND = 2.0

    def _ts(s):
        if np.issubdtype(s.dtype, np.number):
            unit = "ms" if s.abs().max() > 1e11 else "s"
            return pd.to_datetime(s, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    def _parse(x):
        if isinstance(x, dict):
            return x
        if isinstance(x, str):
            try:
                v = json.loads(x)
                return v if isinstance(v, dict) else {}
            except Exception:
                return {}
        return {}

    def _comp(df, cid, field):
        col = "debug_info.components.%s.%s" % (cid, field)
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").reset_index(drop=True)
        if "debug_info.components" in df.columns:
            out = []
            for x in df["debug_info.components"].tolist():
                d = _parse(x).get(cid, {})
                v = d.get(field, np.nan) if isinstance(d, dict) else np.nan
                try:
                    out.append(float(v))
                except Exception:
                    out.append(np.nan)
            return pd.Series(out, dtype=float)
        return pd.Series(np.nan, index=range(len(df)), dtype=float)

    def _f(x):
        try:
            x = float(x)
        except Exception:
            return None
        return x if np.isfinite(x) else None

    # ---------- prepare frames ----------
    frames = []
    for coin in sorted(bars.keys()):
        for win in sorted(bars[coin].keys()):
            df = bars[coin][win]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True).copy()
            df["_ts"] = _ts(df["timestamp"])
            df = df.sort_values("_ts").reset_index(drop=True)
            frames.append((coin, win, df))

    # ---------- the 2-year yield series, by date (same macro feed for every coin) ----------
    yparts = []
    for coin, win, df in frames:
        if "us_2y_yield" in df.columns:
            yparts.append(pd.DataFrame({"ts": df["_ts"],
                                        "y": pd.to_numeric(df["us_2y_yield"], errors="coerce")}))
    if yparts:
        ys = pd.concat(yparts).dropna().groupby("ts")["y"].first().sort_index()
    else:
        ys = pd.Series(dtype=float)
    y_diff = ys - ys.shift(H)
    y_pct = ys / ys.shift(H) - 1.0

    # choose the yield change definition that matches the recorded raw values (constant ratio)
    rec_list = []
    for coin, win, df in frames:
        r = _comp(df, "yield_rise", "last_history_value")
        rec_list.append(pd.Series(r.values, index=df["_ts"].values))
    def _disp(cand):
        vals = []
        for s in rec_list:
            s = s.dropna()
            if len(s) == 0:
                continue
            c = cand.reindex(pd.DatetimeIndex(s.index))
            m = (c.abs() > 1e-12) & (s.abs().values > 1e-12) & c.notna()
            if m.sum() == 0:
                continue
            vals.append(np.log(np.abs(s.values[m.values] / c.values[m.values])))
            vals.append(np.where(np.sign(s.values[m.values]) == np.sign(c.values[m.values]), 0.0, 10.0))
        if not vals:
            return np.inf
        v = np.concatenate(vals)
        return float(np.nanstd(v)) if len(v) > 1 else 0.0
    ychg = y_diff if _disp(y_diff) <= _disp(y_pct) else y_pct
    denom = ychg.abs().shift(1).rolling(365, min_periods=91).mean()
    yz = ychg * 10.0 / denom
    yz = yz.where(denom > 0).clip(-40, 40)

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    for coin, win, df in frames:
        fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
        close = pd.to_numeric(df["close"], errors="coerce")
        ret_rec = _comp(df, "coin_held_up", "last_history_value")
        ret_calc = (close / close.shift(H) - 1.0).reset_index(drop=True)
        coin_ret = ret_rec.where(ret_rec.notna(), ret_calc).values
        yrec = _comp(df, "yield_rise", "last_history_value").values
        z = yz.reindex(pd.DatetimeIndex(df["_ts"])).values
        reg = df["regime"].astype(str).values if "regime" in df.columns else np.array([""] * len(df))
        for i in range(len(df)):
            if fc[i] == 0:
                continue
            n_active += 1
            if np.isfinite(z[i]):
                ycond = z[i] >= 20.0 - 1e-9
            else:
                ycond = bool(np.isfinite(yrec[i]) and yrec[i] > 0 and reg[i] == "unknown")
            rcond = bool(np.isfinite(coin_ret[i]) and coin_ret[i] >= 0)
            if ycond and rcond and fc[i] < 0:
                n_agree += 1
    agreement = float(n_agree) / float(n_active) if n_active > 0 else 1.0
    passed = bool(agreement >= 0.9)

    main_name = "mean unusual 20-bar move in the short direction per case"
    threshold = "confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2; at least 30 cases and 10 distinct case days"
    reading_base = ("Situation rebuilt from the 2y yield's 20-bar change (pooled by date over the record) standardised by its "
                    "mean absolute value over the prior 365 bars (min 91, x10 >= 20; where not computable, the detector's "
                    "regime 'unknown' with a positive recorded yield change) and the coin's recorded 20-bar return >= 0, side short; "
                    "cases are the first short bet (forecast fall of >= 2 points from its lowest short level since the last bet, "
                    "reset at flat) in each 20-bar grid cell from each window's first row, drift is the coin's mean "
                    "non-overlapping 20-bar return over all its windows, t is clustered by UTC day of the signal, and the "
                    "plan's too-few-cases rule is reported as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on the short side": int(n_agree)},
            "decided_by": ("Only %.1f%% of the bars with a non-zero forecast are short bars where the 2y yield's standardised "
                           "20-day rise is >= 20 and the coin's 20-day return is >= 0 (90%% needed)." % (100 * agreement)),
            "reading": reading_base,
        }

    # ---------- drift per coin ----------
    drift = {}
    for coin in sorted(set(c for c, _, _ in frames)):
        rets = []
        for c, win, df in frames:
            if c != coin:
                continue
            close = pd.to_numeric(df["close"], errors="coerce").values
            n = len(close)
            for p in range(0, n, H):
                if p + H < n and np.isfinite(close[p]) and np.isfinite(close[p + H]) and close[p] != 0:
                    rets.append(close[p + H] / close[p] - 1.0)
        drift[coin] = float(np.mean(rets)) if rets else np.nan

    # ---------- cases ----------
    cases = []
    for coin, win, df in frames:
        fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
        close = pd.to_numeric(df["close"], errors="coerce").values
        n = len(df)
        ref = 0.0
        bet = np.zeros(n, dtype=bool)
        for i in range(n):
            f = fc[i]
            if f >= 0:
                ref = 0.0
                continue
            m = -f
            if m - ref >= BAND - 1e-12:
                bet[i] = True
                ref = m
            else:
                ref = min(ref, m)
        for p in range(0, n, H):
            idx = np.where(bet[p:min(p + H, n)])[0]
            if len(idx) == 0:
                continue
            t = p + int(idx[0])
            if t + H >= n:
                continue
            if not (np.isfinite(close[t]) and np.isfinite(close[t + H]) and close[t] != 0):
                continue
            if not np.isfinite(drift.get(coin, np.nan)):
                continue
            r = close[t + H] / close[t] - 1.0
            u = -r - (-drift[coin])
            day = df["_ts"].iloc[t].strftime("%Y-%m-%d")
            cases.append((day, float(u)))

    n_cases = len(cases)
    days = sorted(set(d for d, _ in cases))
    n_days = len(days)
    mean = float(np.mean([u for _, u in cases])) if n_cases else None
    tstat = None
    if n_cases and n_days >= 2:
        dev = {}
        for d, u in cases:
            dev[d] = dev.get(d, 0.0) + (u - mean)
        ssum = float(np.sum(np.array(list(dev.values())) ** 2))
        se = np.sqrt(ssum * n_days / (n_days - 1.0)) / n_cases
        if se > 0:
            tstat = float(mean / se)

    counts = {"cases": int(n_cases), "distinct case days": int(n_days)}

    if n_cases < 30 or n_days < 10:
        status = "not observable"
        decided = ("Minimum counts not reached: %d cases (30 needed) on %d distinct days (10 needed)." % (n_cases, n_days))
    elif tstat is None:
        status = "inconclusive"
        decided = "The t of the mean unusual move could not be computed, which the plan's rule leaves inconclusive."
    elif mean > 0 and tstat >= 2:
        status = "confirmed"
        decided = "Confirm rule met: the mean unusual move is above 0 with t >= 2."
    elif mean < 0 and tstat <= -2:
        status = "rejected"
        decided = "Reject rule met: the mean unusual move is below 0 with t <= -2."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule met: the t of the mean unusual move is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": _f(mean),
            "statistic": ({"name": "t of the mean, cases of one day summed", "value": float(tstat)}
                          if tstat is not None else None),
            "threshold": threshold,
        },
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided,
        "reading": reading_base,
    }
