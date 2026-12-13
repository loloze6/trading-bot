import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "scaled_fall"

    def _parse(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str) and v.strip():
            try:
                return json.loads(v)
            except Exception:
                try:
                    return ast.literal_eval(v)
                except Exception:
                    return None
        return None

    def _comp_values(df, key):
        flat = "debug_info.components.%s.%s" % (COMP, key)
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].to_numpy()):
                d = _parse(v)
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, dict) and c.get(key) is not None:
                        try:
                            out[i] = float(c.get(key))
                        except Exception:
                            pass
        return out

    # ---------- gather per window ----------
    frames = []
    coin_rets = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.copy()
            if "timestamp" in df.columns:
                df = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            nxt = np.full(len(close), np.nan)
            if len(close) > 1:
                nxt[:-1] = close[1:] / close[:-1] - 1.0
            prev = np.full(len(close), np.nan)
            if len(close) > 1:
                prev[1:] = close[1:] / close[:-1] - 1.0
            rets.append(nxt[~np.isnan(nxt)])
            out = pd.DataFrame({
                "coin": coin,
                "window": w,
                "ts": pd.to_datetime(df["timestamp"], utc=True, errors="coerce"),
                "forecast": pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float),
                "raw": _comp_values(df, "last_history_value"),
                "post": _comp_values(df, "post_pipeline_value"),
                "ret_prev": prev,
                "ret_next": nxt,
                "trend": df["regime_trend"].astype(str).str.lower().to_numpy(),
                "agit": df["regime_agitation"].astype(str).str.lower().to_numpy(),
            })
            frames.append(out)
        allr = np.concatenate(rets) if rets else np.array([])
        coin_rets[coin] = float(np.mean(allr)) if len(allr) else np.nan

    threshold_words = ("confirm: slope t >= 2 and forecast-weighted mean excess > 0; "
                       "reject: slope t <= -2; at least 30 distinct days of forecast > 0 in the regime")
    reading = ("Situation checked as a down day (raw scaled_fall > 0, from the day's close-to-close fall "
               "when the raw value is not recorded) with a long forecast, regime left to code; the slope's t uses "
               "OLS of excess next-day return on post_pipeline_value with standard errors clustered by UTC day "
               "(score contributions summed per day, G/(G-1) correction); the coin's mean is over all its "
               "within-window next-day returns; the 30-day minimum counts distinct UTC days with forecast > 0 in "
               "the falling agitated regime and, being a minimum count, yields 'not observable'.")

    if not frames:
        return {"status": "not observable",
                "situation_check": {"agreement": None, "passed": False},
                "main_measure": {"name": "slope of next-day excess return on forecast", "value": None,
                                 "statistic": None, "threshold": threshold_words},
                "supporting_check": None,
                "counts": {"distinct days of forecast > 0 in the regime": 0},
                "decided_by": "No bars in the record.",
                "reading": reading}

    A = pd.concat(frames, ignore_index=True)

    # ---------- situation check ----------
    active = A["forecast"].fillna(0) != 0
    fall_raw = A["raw"]
    fall_px = np.where(np.isnan(A["ret_prev"]), np.nan, np.maximum(0.0, -A["ret_prev"]))
    fall = np.where(np.isnan(fall_raw), fall_px, fall_raw)
    situation = np.nan_to_num(fall, nan=0.0) > 0
    n_active = int(active.sum())
    if n_active > 0:
        agree = float(np.sum(active.to_numpy() & situation & (A["forecast"].to_numpy() > 0)) / n_active)
    else:
        agree = 0.0
    passed = (n_active > 0) and (agree >= 0.90)

    if not passed:
        return {"status": "mismatch",
                "situation_check": {"agreement": agree, "passed": False},
                "main_measure": {"name": "slope of next-day excess return on forecast", "value": None,
                                 "statistic": None, "threshold": threshold_words},
                "supporting_check": None,
                "counts": {"active bars": n_active},
                "decided_by": ("Only %.1f%% of active bars are long bars on a one-day fall (the plan's situation "
                               "and side); the config's forecast does not do what the Fidelity says."
                               % (100 * agree) if n_active > 0 else
                               "The forecast is never active, so the config never takes the plan's situation."),
                "reading": reading}

    # ---------- criterion ----------
    in_reg = (A["trend"] == "falling") & (A["agit"] == "agitated")
    sel = in_reg & (A["forecast"] > 0)
    S = A[sel].copy()
    S["day"] = S["ts"].dt.floor("D")
    n_days_all = int(S["day"].nunique())

    S["mu"] = S["coin"].map(coin_rets)
    S["y"] = S["ret_next"] - S["mu"]
    S = S.dropna(subset=["y", "post", "day"])
    n_cases = int(len(S))
    n_days_cases = int(S["day"].nunique())

    slope = None
    tstat = None
    wmean = None
    if n_cases >= 3 and n_days_cases >= 2:
        x = S["post"].to_numpy(dtype=float)
        y = S["y"].to_numpy(dtype=float)
        xd = x - x.mean()
        sxx = float(np.sum(xd ** 2))
        if sxx > 0:
            b = float(np.sum(xd * (y - y.mean())) / sxx)
            a = y.mean() - b * x.mean()
            e = y - a - b * x
            sc = pd.Series(xd * e).groupby(S["day"].to_numpy()).sum().to_numpy()
            G = len(sc)
            var = (G / (G - 1.0)) * float(np.sum(sc ** 2)) / sxx ** 2
            slope = b
            tstat = float(b / np.sqrt(var)) if var > 0 else None
        sw = float(np.sum(x))
        if sw != 0:
            wmean = float(np.sum(y * x) / sw)

    sup_pass = None if wmean is None else bool(wmean > 0)
    counts = {"distinct days of forecast > 0 in the regime": n_days_all,
              "days with a measured case": n_days_cases,
              "cases (coin-bars)": n_cases}

    if n_days_all < 30:
        status = "not observable"
        decided = "Fewer than 30 distinct days of forecast > 0 in the regime (%d), the plan's minimum." % n_days_all
    elif tstat is None:
        status = "not observable"
        decided = "The slope's t could not be computed from the cases (no spread in the forecast or too few days)."
    elif tstat >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the forecast-weighted mean excess return is above 0."
    elif tstat <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif tstat >= 2:
        status = "inconclusive"
        decided = "A confirming slope t with a forecast-weighted mean excess return of 0 or below."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agree, "passed": True},
        "main_measure": {
            "name": "slope of next-day excess return on forecast (post_pipeline_value), in regime, forecast > 0",
            "value": slope,
            "statistic": None if tstat is None else {"name": "slope t, clustered by day", "value": tstat},
            "threshold": threshold_words,
        },
        "supporting_check": {"name": "forecast-weighted mean next-day excess return > 0",
                             "value": wmean, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
