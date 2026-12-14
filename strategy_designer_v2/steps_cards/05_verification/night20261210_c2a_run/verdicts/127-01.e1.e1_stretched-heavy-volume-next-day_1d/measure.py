import json
import numpy as np
import pandas as pd


def measure(bars):
    THRESH_AGREE = 0.90
    MIN_CASES = 100

    def _parse_components(val):
        if val is None:
            return None
        if isinstance(val, float) and np.isnan(val):
            return None
        if isinstance(val, dict):
            return val
        if isinstance(val, str):
            try:
                return json.loads(val)
            except Exception:
                try:
                    import ast
                    return ast.literal_eval(val)
                except Exception:
                    return None
        return None

    def _stretch_raw(df):
        col = "debug_info.components.stretch.last_history_value"
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce")
        out = pd.Series(np.nan, index=df.index, dtype=float)
        if "debug_info.components" in df.columns:
            for i, v in df["debug_info.components"].items():
                d = _parse_components(v)
                if not isinstance(d, dict):
                    continue
                s = d.get("stretch")
                if isinstance(s, dict) and "last_history_value" in s:
                    try:
                        out.at[i] = float(s["last_history_value"])
                    except Exception:
                        pass
        return out

    # ---------- coin mean daily return over all windows ----------
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            d = df.sort_values("timestamp")
            c = pd.to_numeric(d["close"], errors="coerce").values
            if len(c) > 1:
                r = c[1:] / c[:-1] - 1.0
                rets.append(r[np.isfinite(r)])
        allr = np.concatenate(rets) if rets else np.array([])
        coin_mean[coin] = float(np.mean(allr)) if allr.size else np.nan

    # ---------- situation check + collect cases ----------
    n_active = 0
    n_active_checkable = 0
    n_agree = 0
    cases = []  # (day, forecast, excess, position)

    for coin, wins in bars.items():
        for w, df in wins.items():
            d = df.sort_values("timestamp").reset_index(drop=True)
            close = pd.to_numeric(d["close"], errors="coerce")
            vol = pd.to_numeric(d["volume"], errors="coerce")
            fc = pd.to_numeric(d["forecast"], errors="coerce").fillna(0.0)
            pos = pd.to_numeric(d.get("postRebalance_current_allocation", pd.Series(np.nan, index=d.index)),
                                errors="coerce")
            ts = pd.to_datetime(d["timestamp"], utc=True)

            # heavy volume: volume / its 30-bar mean (current bar included) > 1, inside the window
            vmean = vol.rolling(30, min_periods=30).mean()
            vr = vol / vmean
            # close above its 20-day mean: recorded raw stretch > 0, else recomputed from closes
            sraw = _stretch_raw(d)
            sma = close.rolling(20, min_periods=20).mean()
            above = pd.Series(np.where(sraw.notna(), sraw > 0,
                                       np.where(sma.notna(), close > sma, np.nan)), index=d.index)

            active = fc != 0
            for i in np.where(active.values)[0]:
                n_active += 1
                if not np.isfinite(vr.iloc[i]) or pd.isna(above.iloc[i]):
                    continue
                n_active_checkable += 1
                sit = (vr.iloc[i] > 1.0) and bool(above.iloc[i])
                if sit and fc.iloc[i] > 0:
                    n_agree += 1

            # cases for the criterion
            nxt = close.shift(-1)
            r1 = nxt / close - 1.0
            rt = d["regime_trend"].astype(str) if "regime_trend" in d.columns else pd.Series("", index=d.index)
            m = coin_mean.get(coin, np.nan)
            for i in range(len(d)):
                if fc.iloc[i] > 0 and rt.iloc[i] == "rising" and np.isfinite(r1.iloc[i]) and np.isfinite(m):
                    cases.append((ts.iloc[i].normalize(), float(fc.iloc[i]), float(r1.iloc[i] - m),
                                  float(pos.iloc[i]) if np.isfinite(pos.iloc[i]) else np.nan))

    agreement = (n_agree / n_active_checkable) if n_active_checkable > 0 else None
    passed = agreement is not None and agreement >= THRESH_AGREE

    main_name = "slope of next-day excess return on forecast (forecast > 0 bars)"
    thr = "confirm t >= 2, reject t <= -2, on at least 100 cases"
    reading = ("Situation check: heavy volume recomputed as volume over its 30-bar mean (current bar included, "
               "inside each window; first 29 bars of a window not checkable and left out) above 1, and close above "
               "its 20-day mean read from the recorded raw stretch > 0; cases are bars with forecast > 0 and "
               "regime_trend 'rising' with a next close in the window; the slope's t uses a day-clustered "
               "standard error (score terms summed per UTC day, G/(G-1) correction); the supporting check weights "
               "by postRebalance_current_allocation.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active), "active bars checkable": int(n_active_checkable)},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are heavy-volume (30-day volume "
                           "ratio > 1) bars with the close above its 20-day mean and a positive (long) forecast."),
            "reading": reading,
        }

    n = len(cases)
    days = pd.Series([c[0] for c in cases])
    x = np.array([c[1] for c in cases], dtype=float)
    y = np.array([c[2] for c in cases], dtype=float)
    p = np.array([c[3] for c in cases], dtype=float)
    n_days = int(days.nunique()) if n else 0

    slope = None
    tstat = None
    if n >= 3:
        xm = x.mean()
        ym = y.mean()
        sxx = float(np.sum((x - xm) ** 2))
        if sxx > 0:
            b = float(np.sum((x - xm) * (y - ym)) / sxx)
            a = ym - b * xm
            e = y - a - b * x
            score = pd.Series((x - xm) * e).groupby(days.values).sum().values
            G = len(score)
            if G > 1:
                var = (G / (G - 1)) * float(np.sum(score ** 2)) / (sxx ** 2)
                if var > 0:
                    slope = b
                    tstat = float(b / np.sqrt(var))
            if slope is None:
                slope = b

    okp = np.isfinite(p)
    sup_val = None
    if okp.any() and np.sum(p[okp]) != 0:
        sup_val = float(np.sum(p[okp] * y[okp]) / np.sum(p[okp]))
    sup_pass = (sup_val is not None and sup_val > 0)

    counts = {"cases with a forecast above 0": int(n), "days": n_days}

    if n < MIN_CASES:
        status = "not observable"
        decided = f"Only {n} cases with a forecast above 0, fewer than the plan's minimum of 100."
    elif tstat is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed; it meets neither the confirm nor the reject rule."
    elif tstat >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope has t >= 2 on at least 100 cases and the position-weighted mean excess return is above 0."
    elif tstat >= 2:
        status = "inconclusive"
        decided = "The slope has t >= 2 but the supporting check (position-weighted mean excess return above 0) fails."
    elif tstat <= -2:
        status = "rejected"
        decided = "The slope has t <= -2 on at least 100 cases."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {"name": main_name,
                         "value": slope,
                         "statistic": ({"name": "slope t, day-clustered", "value": tstat} if tstat is not None else None),
                         "threshold": thr},
        "supporting_check": {"name": "position-weighted mean next-day excess return",
                             "value": sup_val, "passed": bool(sup_pass) if sup_val is not None else None},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
