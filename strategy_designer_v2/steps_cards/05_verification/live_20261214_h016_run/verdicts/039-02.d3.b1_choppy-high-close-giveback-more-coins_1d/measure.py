import json
import numpy as np
import pandas as pd


def measure(bars):
    CID = "close_location"

    def _ts(s):
        if pd.api.types.is_numeric_dtype(s):
            v = pd.to_numeric(s, errors="coerce")
            unit = "ms" if v.abs().max() > 1e11 else "s"
            return pd.to_datetime(v, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True)

    def _comp(df, field):
        flat = f"debug_info.components.{CID}.{field}"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce")
        if "debug_info.components" not in df.columns:
            return pd.Series(np.nan, index=df.index)

        def get(v):
            if isinstance(v, str):
                try:
                    v = json.loads(v)
                except Exception:
                    return np.nan
            if isinstance(v, dict):
                c = v.get(CID)
                if isinstance(c, dict):
                    x = c.get(field)
                    try:
                        return float(x)
                    except (TypeError, ValueError):
                        return np.nan
            return np.nan

        return df["debug_info.components"].apply(get).astype(float)

    def _raw_from_prices(df):
        h = pd.to_numeric(df["high"], errors="coerce")
        l = pd.to_numeric(df["low"], errors="coerce")
        c = pd.to_numeric(df["close"], errors="coerce")
        rng = (h - l).where((h - l) > 0)
        return 2.0 * (c - l) / rng - 1.0

    def _post_from_raw(raw):
        absr = raw.abs()
        past = absr.shift(1)
        m = past.rolling(60, min_periods=20).mean()
        cnt = past.rolling(60, min_periods=1).count()
        val = (raw * 10.0 / m).clip(-20, 20)
        val = val.where((cnt >= 20) & (m != 0) & m.notna(), 0.0)
        val = val.where(raw.notna())
        return -val

    # ---------- build per-bar table ----------
    rows = []
    for coin, wins in bars.items():
        coin_parts = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            raw_rec = _comp(d, "last_history_value")
            raw_px = _raw_from_prices(d)
            raw = raw_rec.where(raw_rec.notna(), raw_px)
            post_rec = _comp(d, "post_pipeline_value")
            post_px = _post_from_raw(raw)
            post = post_rec.where(post_rec.notna(), post_px)
            out = pd.DataFrame({
                "coin": coin,
                "window": w,
                "day": _ts(d["timestamp"]).dt.floor("D"),
                "forecast": pd.to_numeric(d["forecast"], errors="coerce"),
                "raw": raw,
                "post": post,
                "alloc": pd.to_numeric(d["postRebalance_current_allocation"], errors="coerce"),
                "ret": close.shift(-1) / close - 1.0,
                "in_regime": (d["regime_trend"].astype(str) == "choppy")
                             & (d["regime_agitation"].astype(str) == "agitated"),
            })
            coin_parts.append(out)
        if coin_parts:
            cdf = pd.concat(coin_parts, ignore_index=True)
            cdf["mu"] = cdf["ret"].mean()  # coin's mean daily return over all its windows
            rows.append(cdf)

    if not rows:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": None, "supporting_check": None,
            "counts": {"regime bars": 0, "distinct days": 0},
            "decided_by": "The record holds no bars.",
            "reading": "none",
        }
    allb = pd.concat(rows, ignore_index=True)

    # ---------- situation check ----------
    active = allb[(allb["forecast"].fillna(0) != 0) & allb["raw"].notna()]
    n_active = int(len(active))
    if n_active == 0:
        agreement = None
        passed = False
    else:
        expected = -np.sign(active["raw"].values)  # short above mid-range, long below
        ok = (expected != 0) & (np.sign(active["forecast"].values) == expected)
        agreement = float(ok.mean())
        passed = agreement >= 0.9

    reading = ("Situation check compares the forecast's sign on active bars with minus the sign of the raw close "
               "location (regime left to its own columns); the slope uses post_pipeline_value where recorded and "
               "rebuilds it from prices (standardise 60/20, negate) within the window where not; regime bars are "
               "regime_trend 'choppy' and regime_agitation 'agitated'; the clustered t uses the sandwich variance "
               "with each UTC day's scores summed and a G/(G-1) correction; the timing gain uses "
               "postRebalance_current_allocation x next-day return minus allocation x coin mean, averaged over coins "
               "in the regime per day then over days; the plan's 300-bar/100-day floor is treated as the minimum count.")

    main_name = "slope of next-day excess return on post_pipeline_value, regime bars pooled"
    thr = "confirm: slope > 0 with t >= 2 and timing gain > 0; reject: slope < 0 with t <= -2"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None, "supporting_check": None, "counts": None,
            "decided_by": ("Fewer than 90% of active bars are short above mid-range / long below mid-range as the "
                           "Fidelity's outcome requires" if n_active else
                           "The forecast is never active, so the config does not take the plan's position."),
            "reading": reading,
        }

    # ---------- main measure ----------
    reg = allb[allb["in_regime"]].copy()
    reg["y"] = reg["ret"] - reg["mu"]
    m = reg.dropna(subset=["y", "post", "day"])
    n_bars = int(len(m))
    n_days = int(m["day"].nunique())

    slope = None
    tstat = None
    if n_bars >= 3:
        x = m["post"].values.astype(float)
        y = m["y"].values.astype(float)
        xc = x - x.mean()
        sxx = float((xc ** 2).sum())
        if sxx > 0:
            b = float((xc * (y - y.mean())).sum() / sxx)
            a = y.mean() - b * x.mean()
            e = y - a - b * x
            score = pd.Series(xc * e).groupby(m["day"].values).sum().values
            G = len(score)
            if G > 1:
                var = (score ** 2).sum() / sxx ** 2 * G / (G - 1)
                se = float(np.sqrt(var))
                tstat = float(b / se) if se > 0 else None
            slope = b

    # ---------- supporting check: timing gain on regime days ----------
    sb = reg.dropna(subset=["ret", "alloc", "day", "mu"]).copy()
    timing = None
    if len(sb):
        sb["gain"] = sb["alloc"] * sb["ret"]
        sb["mkt"] = sb["alloc"] * sb["mu"]
        daily = sb.groupby("day")[["gain", "mkt"]].mean()
        timing = float((daily["gain"] - daily["mkt"]).mean())
    sup_pass = None if timing is None else bool(timing > 0)

    counts = {"regime bars": n_bars, "distinct days": n_days}
    result = {
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name, "value": slope,
                         "statistic": None if tstat is None else {"name": "day-clustered t", "value": tstat},
                         "threshold": thr},
        "supporting_check": {"name": "book timing gain before costs on regime days", "value": timing,
                             "passed": sup_pass},
        "counts": counts,
        "reading": reading,
    }

    if n_bars < 300 or n_days < 100:
        result["status"] = "not observable"
        result["decided_by"] = (f"Minimum count not reached: {n_bars} regime bars on {n_days} distinct days, "
                                f"below the plan's 300 bars on at least 100 days.")
        return result

    if slope is None or tstat is None:
        result["status"] = "inconclusive"
        result["decided_by"] = "The slope or its t could not be computed, so neither the confirm nor the reject rule is met."
        return result

    if slope > 0 and tstat >= 2:
        if sup_pass:
            result["status"] = "confirmed"
            result["decided_by"] = "The slope is positive with t >= 2 and the timing gain is above 0 (confirm rule)."
        else:
            result["status"] = "inconclusive"
            result["decided_by"] = "The slope is positive with t >= 2 but the timing gain is at or below 0 (inconclusive rule)."
    elif slope < 0 and tstat <= -2:
        result["status"] = "rejected"
        result["decided_by"] = "The slope is negative with t <= -2 (reject rule)."
    else:
        result["status"] = "inconclusive"
        result["decided_by"] = "The slope's t lies between -2 and 2 (inconclusive rule)."
    return result
