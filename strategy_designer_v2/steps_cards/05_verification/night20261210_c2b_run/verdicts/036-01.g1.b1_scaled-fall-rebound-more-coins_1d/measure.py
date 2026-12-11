import json
import numpy as np
import pandas as pd


def measure(bars):
    HORIZON = 3
    BAND = 2.0
    COMP = "scaled_fall"
    MIN_DAYS = 30

    def _parse_comp(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            try:
                d = json.loads(v)
                return d if isinstance(d, dict) else None
            except Exception:
                try:
                    import ast
                    d = ast.literal_eval(v)
                    return d if isinstance(d, dict) else None
                except Exception:
                    return None
        return None

    def _raw_values(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].to_numpy()):
                d = _parse_comp(v)
                if not d:
                    continue
                c = d.get(COMP)
                if isinstance(c, dict) and "last_history_value" in c:
                    try:
                        out[i] = float(c["last_history_value"])
                    except Exception:
                        pass
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    prepared = []
    for coin in sorted(bars):
        for win in sorted(bars[coin], key=lambda w: (len(str(w)), str(w))):
            df = bars[coin][win]
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _raw_values(df)
            # fallback when the component is not recorded: recompute from prices
            ret1 = np.full(len(df), np.nan)
            ret1[1:] = close[1:] / close[:-1] - 1.0
            r = pd.Series(ret1)
            sd = r.rolling(30, min_periods=30).std(ddof=1).to_numpy()
            scaled = np.where(sd > 0, ret1 / sd, np.nan)
            raw_used = np.where(np.isfinite(raw), raw, scaled)
            active = np.isfinite(fc) & (fc != 0)
            situ_long = np.isfinite(raw_used) & (raw_used < 0) & (fc > 0)
            n_active += int(active.sum())
            n_agree += int((active & situ_long).sum())
            ts = pd.to_datetime(df["timestamp"], utc=True)
            prepared.append((coin, win, df, close, fc, ts))

    if n_active == 0:
        return {
            "status": "not observable",
            "situation_check": {"agreement": None, "passed": False},
            "main_measure": {"name": "slope t of excess 3-day return on forecast", "value": None,
                             "statistic": None, "threshold": "t >= 2 confirm (with mean excess > 0), t <= -2 reject"},
            "supporting_check": {"name": "mean excess 3-day return > 0", "value": None, "passed": None},
            "counts": {"cases on distinct days": 0, "cases": 0},
            "decided_by": "The forecast is never active, so the minimum of 30 cases on distinct days is not reached.",
            "reading": "none",
        }

    agreement = n_agree / n_active
    passed = agreement >= 0.9
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {},
            "decided_by": "Fewer than 90% of the active bars are down days (negative scaled one-day return) with a long forecast, as the plan's situation and side require.",
            "reading": "none",
        }

    # ---------- 2. coin's mean 3-day return over all windows (non-overlapping grid) ----------
    coin_rets = {}
    for coin, win, df, close, fc, ts in prepared:
        idx = np.arange(0, len(close) - HORIZON, HORIZON)
        rr = close[idx + HORIZON] / close[idx] - 1.0
        rr = rr[np.isfinite(rr)]
        coin_rets.setdefault(coin, []).extend(rr.tolist())
    coin_mean = {c: (float(np.mean(v)) if len(v) else np.nan) for c, v in coin_rets.items()}

    # ---------- 3. cases: bets, once per 3-bar grid cell, inside the regime ----------
    xs, ys, days = [], [], []
    for coin, win, df, close, fc, ts in prepared:
        n = len(close)
        bet = np.zeros(n, dtype=bool)
        ref = 0.0
        for i in range(n):
            f = fc[i] if np.isfinite(fc[i]) else 0.0
            if f <= 0:
                ref = 0.0  # flat (never short in this idea): reset
                continue
            if f - ref >= BAND:
                bet[i] = True
                ref = f
            else:
                ref = min(ref, f)
        trend = df["regime_trend"].astype(str).to_numpy() if "regime_trend" in df.columns else np.array([""] * n)
        agit = df["regime_agitation"].astype(str).to_numpy() if "regime_agitation" in df.columns else np.array([""] * n)
        in_reg = (trend == "falling") & (agit == "agitated")
        for start in range(0, n, HORIZON):
            for i in range(start, min(start + HORIZON, n)):
                if bet[i] and in_reg[i]:
                    if i + HORIZON < n and np.isfinite(close[i]) and np.isfinite(close[i + HORIZON]) \
                            and np.isfinite(coin_mean.get(coin, np.nan)):
                        r3 = close[i + HORIZON] / close[i] - 1.0
                        xs.append(float(fc[i]))
                        ys.append(float(r3 - coin_mean[coin]))
                        days.append(ts.iloc[i].strftime("%Y-%m-%d"))
                    break  # first bet of the cell is the cell's case

    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    n_cases = int(len(x))
    n_days = int(len(set(days)))
    counts = {"cases on distinct days": n_days, "cases": n_cases}
    threshold = "confirm: slope t >= 2 and mean excess > 0; reject: slope t <= -2; at least 30 cases on distinct days"
    reading = ("A case is the first bet (forecast rise of at least 2 points from its lowest positive level since the last bet) "
               "in each 3-bar grid cell of a window whose bar is falling and agitated; the slope is OLS of excess return on forecast "
               "with a day-clustered standard error (each day's score contributions summed, G/(G-1) correction); "
               "the plan's 'fewer than 30 distinct days' is reported as not observable.")

    mean_ex = float(np.mean(y)) if n_cases else None
    slope = None
    tstat = None
    if n_cases >= 3 and np.var(x) > 0:
        xbar = x.mean()
        dx = x - xbar
        sxx = float(np.sum(dx * dx))
        b = float(np.sum(dx * (y - y.mean())) / sxx)
        a = float(y.mean() - b * xbar)
        e = y - a - b * x
        sc = pd.Series(dx * e).groupby(np.asarray(days)).sum().to_numpy()
        G = len(sc)
        if G > 1:
            var_b = (G / (G - 1.0)) * float(np.sum(sc ** 2)) / (sxx ** 2)
            if var_b > 0:
                tstat = float(b / np.sqrt(var_b))
        slope = b

    supp_pass = (mean_ex is not None and mean_ex > 0)
    main = {"name": "t of slope of excess 3-day return on forecast",
            "value": tstat,
            "statistic": ({"name": "slope t, cases of a day summed", "value": tstat} if tstat is not None else None),
            "threshold": threshold}
    supp = {"name": "mean excess 3-day return > 0", "value": mean_ex,
            "passed": (bool(supp_pass) if mean_ex is not None else None)}

    if n_days < MIN_DAYS or tstat is None:
        return {"status": "not observable",
                "situation_check": {"agreement": float(agreement), "passed": True},
                "main_measure": main, "supporting_check": supp, "counts": counts,
                "decided_by": "Fewer than the plan's minimum of 30 cases on distinct days (or no slope could be estimated).",
                "reading": reading}

    if tstat >= 2 and supp_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the mean excess 3-day return is above 0."
    elif tstat <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif tstat >= 2:
        status = "inconclusive"
        decided = "A positive slope (t >= 2) with a mean excess 3-day return at or below 0."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {"status": status,
            "situation_check": {"agreement": float(agreement), "passed": True},
            "main_measure": main, "supporting_check": supp, "counts": counts,
            "decided_by": decided, "reading": reading}
