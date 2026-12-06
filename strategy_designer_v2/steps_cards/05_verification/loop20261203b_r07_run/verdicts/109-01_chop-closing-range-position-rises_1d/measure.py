import json
import math

import numpy as np
import pandas as pd


COMP = "range_pos"
H = 5
PERIOD = 30
STD_WIN = 60
STD_MINP = 20


def _parse_components(val):
    if isinstance(val, dict):
        return val
    if isinstance(val, str) and val.strip():
        try:
            out = json.loads(val)
            return out if isinstance(out, dict) else None
        except Exception:
            return None
    return None


def _component_series(df, comp, field):
    flat = f"debug_info.components.{comp}.{field}"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce").reset_index(drop=True)
    vals = []
    if "debug_info.components" in df.columns:
        for v in df["debug_info.components"].tolist():
            d = _parse_components(v)
            x = np.nan
            if d is not None:
                c = d.get(comp)
                if isinstance(c, dict) and field in c:
                    try:
                        x = float(c[field]) if c[field] is not None else np.nan
                    except Exception:
                        x = np.nan
                else:
                    k = f"{comp}.{field}"
                    if k in d:
                        try:
                            x = float(d[k])
                        except Exception:
                            x = np.nan
            vals.append(x)
        return pd.Series(vals, dtype=float)
    return pd.Series(np.nan, index=range(len(df)), dtype=float)


def _raw_position_from_prices(close):
    # Donchian position over the last 30 closes, current bar included: -1 low, 0 middle, +1 high
    hi = close.rolling(PERIOD, min_periods=PERIOD).max()
    lo = close.rolling(PERIOD, min_periods=PERIOD).min()
    rng = hi - lo
    pos = 2.0 * (close - lo) / rng - 1.0
    pos[rng == 0] = 0.0
    return pos


def _post_pipeline_from_raw(raw):
    # standardise: x * 10 / mean(|last 60 raw values|, bar t excluded), cap +-20, 0 until 20 past values; clip at 0
    absr = raw.abs()
    past = absr.shift(1)
    cnt = past.rolling(STD_WIN, min_periods=1).count()
    m = past.rolling(STD_WIN, min_periods=1).mean()
    out = raw * 10.0 / m
    out = out.clip(-20, 20)
    out[(cnt < STD_MINP) | (m == 0) | m.isna()] = 0.0
    out[raw.isna()] = np.nan
    return out.clip(lower=0.0)


def measure(bars):
    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    frames = []
    for coin in sorted(bars.keys()):
        for win in sorted(bars[coin].keys()):
            df = bars[coin][win]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).reset_index(drop=True)
            raw_rec = _component_series(df, COMP, "last_history_value")
            post_rec = _component_series(df, COMP, "post_pipeline_value")
            raw_px = _raw_position_from_prices(close)
            raw = raw_rec.where(raw_rec.notna(), raw_px)
            post_px = _post_pipeline_from_raw(raw_px)
            post = post_rec.where(post_rec.notna(), post_px)

            active = fc != 0
            situation = raw > 0  # close above the middle of its 30-close range
            agree = active & situation & (fc > 0)  # expected side: long (a rise)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

            # ---------- grid ----------
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            idx = np.arange(0, len(df), H)
            fwd = close.shift(-H) / close - 1.0
            g = pd.DataFrame({
                "coin": coin,
                "win": win,
                "day": ts.iloc[idx].dt.floor("D").values,
                "ret": fwd.iloc[idx].values,
                "x": post.iloc[idx].values,
                "trend": df["regime_trend"].iloc[idx].astype(str).values,
                "agit": df["regime_agitation"].iloc[idx].astype(str).values,
            })
            frames.append(g)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "slope of 5-bar excess return (minus coin's mean 5-bar return) on range_pos forecast, choppy agitated grid"
    threshold = "confirm: slope t >= 2 and supporting check passes; reject: slope t <= -2"
    sup_name = "mean excess 5-bar return of top third of positive forecasts > 0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars in situation on long side": int(n_agree)},
            "decided_by": ("No active bars: the forecast is never non-zero, so it cannot show the plan's situation (close above the middle of its 30-close range, long)."
                           if n_active == 0 else
                           "Fewer than 90% of the bars with a non-zero forecast are long bars where the close sits above the middle of its 30-close range, as the Fidelity's situation requires."),
            "reading": "The situation is the raw 30-close Donchian position above 0 (upper half) with a positive forecast; the regime is not part of this check.",
        }

    # ---------- 2. criterion ----------
    allg = pd.concat(frames, ignore_index=True) if frames else pd.DataFrame(
        columns=["coin", "win", "day", "ret", "x", "trend", "agit"])
    allg["ret"] = pd.to_numeric(allg["ret"], errors="coerce")
    allg["x"] = pd.to_numeric(allg["x"], errors="coerce")
    # holding: coin's mean 5-bar return over all its windows, on the non-overlapping grid
    hold = allg.dropna(subset=["ret"]).groupby("coin")["ret"].mean()
    allg["excess"] = allg["ret"] - allg["coin"].map(hold)

    s = allg[(allg["trend"] == "choppy") & (allg["agit"] == "agitated")]
    s = s.dropna(subset=["excess", "x", "day"]).copy()

    n_cases = int(len(s))
    n_days = int(s["day"].nunique()) if n_cases else 0
    n_pos = int((s["x"] > 0).sum()) if n_cases else 0
    counts = {"regime grid cases": n_cases, "distinct days": n_days, "cases at a positive forecast": n_pos}

    slope = None
    tval = None
    if n_cases >= 3 and s["x"].var() > 0:
        x = s["x"].values.astype(float)
        y = s["excess"].values.astype(float)
        xm, ym = x.mean(), y.mean()
        sxx = float(((x - xm) ** 2).sum())
        b = float(((x - xm) * (y - ym)).sum() / sxx)
        a = ym - b * xm
        e = y - a - b * x
        score = pd.Series((x - xm) * e).groupby(s["day"].values).sum()
        G = len(score)
        if G > 1:
            var = float((score ** 2).sum()) / sxx ** 2 * G / (G - 1)
            if var > 0:
                tval = b / math.sqrt(var)
        slope = b

    sup_val = None
    sup_pass = None
    pos = s[s["x"] > 0].sort_values("x", ascending=False, kind="mergesort")
    if len(pos) > 0:
        k = int(math.ceil(len(pos) / 3.0))
        sup_val = float(pos["excess"].iloc[:k].mean())
        sup_pass = bool(sup_val > 0)

    reading = ("Forecast is range_pos post_pipeline_value (recomputed from closes inside the window where not recorded); "
               "holding is each coin's mean 5-bar return on the non-overlapping grid of all its windows; "
               "the slope's t is OLS with deviations summed per UTC day (cluster-robust, G/(G-1) correction); "
               "the top third of positive forecasts is the ceil(n/3) highest positive grid forecasts; "
               "the plan's minimum counts not reached give 'not observable'.")

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "slope t, cases of one day summed", "value": float(tval)} if tval is not None else None),
            "threshold": threshold}
    sup = {"name": sup_name, "value": sup_val, "passed": sup_pass}
    sc = {"agreement": agreement, "passed": True}

    if n_cases < 100 or n_days < 50 or n_pos < 30:
        miss = []
        if n_cases < 100:
            miss.append(f"{n_cases} regime grid cases < 100")
        if n_days < 50:
            miss.append(f"{n_days} distinct days < 50")
        if n_pos < 30:
            miss.append(f"{n_pos} positive-forecast cases < 30")
        return {"status": "not observable", "situation_check": sc, "main_measure": main,
                "supporting_check": sup, "counts": counts,
                "decided_by": "The plan's minimum counts are not reached: " + "; ".join(miss) + ".",
                "reading": reading}

    if tval is None:
        return {"status": "inconclusive", "situation_check": sc, "main_measure": main,
                "supporting_check": sup, "counts": counts,
                "decided_by": "The slope's t could not be computed (no variation in the forecast or the residuals), so neither rule is met.",
                "reading": reading}

    if tval >= 2 and sup_pass:
        status, dec = "confirmed", "The slope's t is 2 or more and the supporting check passes."
    elif tval <= -2:
        status, dec = "rejected", "The slope's t is -2 or less."
    elif tval >= 2:
        status, dec = "inconclusive", "The slope's t is 2 or more but the supporting check fails."
    else:
        status, dec = "inconclusive", "The slope's t lies between -2 and 2."

    return {"status": status, "situation_check": sc, "main_measure": main,
            "supporting_check": sup, "counts": counts, "decided_by": dec, "reading": reading}
