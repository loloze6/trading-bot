import json
import numpy as np
import pandas as pd
from scipy import stats


COMP = "scaled_fall"


def _to_ts(s):
    if pd.api.types.is_numeric_dtype(s):
        v = pd.to_numeric(s, errors="coerce")
        med = np.nanmedian(v.values) if len(v) else 0
        unit = "ms" if med > 1e11 else "s"
        return pd.to_datetime(v, unit=unit, utc=True, errors="coerce")
    return pd.to_datetime(s, utc=True, errors="coerce")


def _comp_field(df, field):
    flat = f"debug_info.components.{COMP}.{field}"
    if flat in df.columns:
        return pd.to_numeric(df[flat], errors="coerce")
    out = pd.Series(np.nan, index=df.index, dtype=float)
    if "debug_info.components" not in df.columns:
        return out
    vals = []
    for v in df["debug_info.components"].values:
        x = np.nan
        d = v
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                d = None
        if isinstance(d, dict):
            c = d.get(COMP)
            if isinstance(c, str):
                try:
                    c = json.loads(c)
                except Exception:
                    c = None
            if isinstance(c, dict):
                try:
                    x = float(c.get(field)) if c.get(field) is not None else np.nan
                except Exception:
                    x = np.nan
        vals.append(x)
    return pd.Series(vals, index=df.index, dtype=float)


def measure(bars):
    frames = []
    coin_rets = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.copy().reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            fwd = close.shift(-1) / close - 1.0
            prev_ret = close / close.shift(1) - 1.0
            coin_rets.setdefault(coin, []).append(fwd.dropna().values)
            raw = _comp_field(d, "last_history_value")
            post = _comp_field(d, "post_pipeline_value")
            # fallback for the raw sign: sign of the day's return (vol scaling keeps the sign)
            raw_sign = np.sign(raw)
            raw_sign = raw_sign.where(raw.notna(), np.sign(prev_ret))
            frames.append(pd.DataFrame({
                "coin": coin,
                "window": w,
                "ts": _to_ts(d["timestamp"]),
                "forecast": pd.to_numeric(d["forecast"], errors="coerce"),
                "raw_sign": raw_sign,
                "post": post,
                "fwd": fwd,
                "trend": d["regime_trend"].astype(str).str.lower(),
                "agit": d["regime_agitation"].astype(str).str.lower(),
            }))

    if not frames:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": "slope of next-day excess return on forecast", "value": None,
                             "statistic": None, "threshold": "slope t >= 2 confirms, <= -2 rejects"},
            "supporting_check": None,
            "counts": {"in-regime bars with a positive forecast": 0},
            "decided_by": "No bars in the record.",
            "reading": "none",
        }

    allb = pd.concat(frames, ignore_index=True)

    # ---- situation check: active bars must be falls (raw < 0) with a long forecast
    active = allb["forecast"].notna() & (allb["forecast"] != 0)
    n_active = int(active.sum())
    ok = active & (allb["raw_sign"] < 0) & (allb["forecast"] > 0)
    agreement = float(ok.sum() / n_active) if n_active > 0 else None
    passed = (agreement is None) or (agreement >= 0.9)

    reading = ("Situation checked as raw scaled_fall < 0 (day's return sign when unrecorded) with forecast > 0; "
               "in-regime = regime_trend 'falling' and regime_agitation 'agitated'; slope is OLS of excess return on "
               "post_pipeline_value over in-regime bars with that value recorded, its t clustered by UTC day "
               "(scores summed per day, G/(G-1) correction); positive-forecast bars use the forecast column; "
               "the supporting t is the ordinary t of the mean; the plan's minimum of 100 is reported as not observable.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": "slope of next-day excess return on forecast", "value": None,
                             "statistic": None, "threshold": "slope t >= 2 confirms, <= -2 rejects"},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": "Fewer than 90% of the active bars are one-day falls held long, as the plan's situation requires.",
            "reading": reading,
        }

    # ---- excess return
    means = {c: (float(np.mean(np.concatenate(v))) if sum(len(a) for a in v) else np.nan)
             for c, v in coin_rets.items()}
    allb["excess"] = allb["fwd"] - allb["coin"].map(means)
    allb["day"] = allb["ts"].dt.floor("D")

    inreg = (allb["trend"] == "falling") & (allb["agit"] == "agitated")

    # ---- main measure: slope, t with day clusters
    m = allb[inreg & allb["post"].notna() & allb["excess"].notna() & allb["day"].notna()].copy()
    slope = None
    t_slope = None
    n_days_slope = int(m["day"].nunique()) if len(m) else 0
    if len(m) >= 3:
        x = m["post"].values.astype(float)
        y = m["excess"].values.astype(float)
        xc = x - x.mean()
        sxx = float(np.sum(xc ** 2))
        if sxx > 0:
            b = float(np.sum(xc * (y - y.mean())) / sxx)
            a = y.mean() - b * x.mean()
            e = y - a - b * x
            m["score"] = xc * e
            S = m.groupby("day")["score"].sum().values
            G = len(S)
            if G > 1:
                var = float(np.sum(S ** 2)) / sxx ** 2 * G / (G - 1)
                slope = b
                t_slope = float(b / np.sqrt(var)) if var > 0 else None
            else:
                slope = b

    # ---- supporting check
    s = allb[inreg & (allb["forecast"] > 0) & allb["excess"].notna()]
    n_pos = int(len(s))
    sup_mean = float(s["excess"].mean()) if n_pos > 0 else None
    sup_t = None
    if n_pos > 1:
        sd = float(s["excess"].std(ddof=1))
        if sd > 0:
            sup_t = float(sup_mean / (sd / np.sqrt(n_pos)))
    sup_pass = (sup_mean is not None and sup_t is not None and sup_mean > 0 and sup_t >= 1)

    counts = {
        "in-regime bars with a positive forecast": n_pos,
        "in-regime bars in the slope": int(len(m)),
        "days in the slope": n_days_slope,
    }

    main = {
        "name": "slope of next-day excess return on forecast (post_pipeline_value), in-regime bars",
        "value": slope,
        "statistic": ({"name": "slope t, cases summed per day", "value": t_slope} if t_slope is not None else None),
        "threshold": "slope t >= 2 (with supporting check) confirms; slope t <= -2 rejects",
    }
    supporting = {
        "name": "mean next-day excess return on positive-forecast bars > 0 with t >= 1",
        "value": sup_mean,
        "passed": bool(sup_pass) if sup_mean is not None else None,
    }

    if n_pos < 100:
        status = "not observable"
        decided = f"Only {n_pos} in-regime bars with a positive forecast, below the plan's minimum of 100."
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_slope >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the supporting check passes."
    elif t_slope <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: bigger scaled falls are followed by weaker next days."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting check fails."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
