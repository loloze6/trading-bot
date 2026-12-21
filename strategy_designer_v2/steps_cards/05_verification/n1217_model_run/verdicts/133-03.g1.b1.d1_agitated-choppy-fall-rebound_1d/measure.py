import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "scaled_fall"

    def _to_ts(s):
        if pd.api.types.is_numeric_dtype(s):
            v = pd.to_numeric(s, errors="coerce")
            med = np.nanmedian(v.values) if len(v) else 0
            unit = "ms" if med > 1e11 else "s"
            return pd.to_datetime(v, unit=unit, utc=True)
        return pd.to_datetime(s, utc=True, errors="coerce")

    def _parse(x):
        if isinstance(x, dict):
            return x
        if isinstance(x, str):
            try:
                return json.loads(x)
            except Exception:
                try:
                    return ast.literal_eval(x)
                except Exception:
                    return None
        return None

    def _raw(df):
        flat = "debug_info.components." + COMP + ".last_history_value"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce")
        vals = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, x in enumerate(df["debug_info.components"].values):
                d = _parse(x)
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, str):
                        c = _parse(c)
                    if isinstance(c, dict):
                        v = c.get("last_history_value")
                        try:
                            vals[i] = float(v) if v is not None else np.nan
                        except Exception:
                            pass
        return pd.Series(vals, index=df.index)

    # ---- coin mean daily return over all windows (pooled, within-window returns) ----
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").values
            r = c[1:] / c[:-1] - 1.0
            rets.append(r[np.isfinite(r)])
        allr = np.concatenate(rets) if rets else np.array([])
        coin_mean[coin] = float(np.mean(allr)) if len(allr) else np.nan

    n_active = 0
    n_agree = 0
    cases = []  # (day, forecast, excess)

    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            raw = _raw(df).values
            prev = np.concatenate([[np.nan], close[:-1]])
            price_fall = close < prev  # False where prev is NaN
            situation = np.where(np.isfinite(raw), raw > 0, price_fall)

            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & situation & (fc > 0)).sum())

            # criterion
            nxt = np.concatenate([close[1:], [np.nan]])
            fwd = nxt / close - 1.0
            trend = df["regime_trend"].astype(str).str.lower().values
            agit = df["regime_agitation"].astype(str).str.lower().values
            inreg = (trend == "choppy") & (agit == "agitated")
            ts = _to_ts(df["timestamp"])
            day = ts.dt.strftime("%Y-%m-%d").values
            mu = coin_mean.get(coin, np.nan)
            sel = inreg & (fc > 0) & np.isfinite(fwd) & np.isfinite(mu)
            for i in np.where(sel)[0]:
                cases.append((day[i], float(fc[i]), float(fwd[i] - mu)))

    reading = ("Situation = raw scaled_fall above 0 (the close below the previous close where the raw value is not "
               "recorded), expected side long; cases are choppy-agitated bars with forecast > 0 and a next close in the "
               "same window, every bar counted (1-bar horizon); slope by OLS with intercept of excess return on the "
               "forecast, its t from standard errors clustered by UTC calendar day (CR1 correction); 'down-day cases' "
               "= these cases.")

    threshold = "confirm: slope t >= 2 with mean excess > 0; reject: slope t <= -2; at least 100 cases on 60 distinct days"
    mm_name = "slope of next-day excess return on forecast (choppy agitated, forecast > 0)"

    if n_active > 0:
        agreement = n_agree / n_active
        passed = agreement >= 0.9
    else:
        agreement = None
        passed = True

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": mm_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"down-day cases in the regime": None, "distinct days": None},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars on a down day "
                           "(raw scaled fall above 0), as the plan's Fidelity requires."),
            "reading": reading,
        }

    n = len(cases)
    days = sorted(set(c[0] for c in cases))
    G = len(days)
    counts = {"down-day cases in the regime": int(n), "distinct days": int(G)}

    slope = None
    tval = None
    mean_ex = None
    if n > 0:
        y = np.array([c[2] for c in cases])
        mean_ex = float(np.mean(y))
    if n >= 3 and G >= 2:
        f = np.array([c[1] for c in cases])
        X = np.column_stack([np.ones(n), f])
        XtX = X.T @ X
        if np.linalg.matrix_rank(XtX) == 2:
            bread = np.linalg.inv(XtX)
            beta = bread @ X.T @ y
            u = y - X @ beta
            dkey = np.array([c[0] for c in cases])
            meat = np.zeros((2, 2))
            for d in days:
                m = dkey == d
                s = X[m].T @ u[m]
                meat += np.outer(s, s)
            corr = (G / (G - 1.0)) * ((n - 1.0) / (n - 2.0))
            V = corr * bread @ meat @ bread
            se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
            slope = float(beta[1])
            tval = float(beta[1] / se) if np.isfinite(se) and se > 0 else None

    sup_pass = (mean_ex > 0) if mean_ex is not None else None
    main = {"name": mm_name, "value": slope,
            "statistic": {"name": "OLS slope t, clustered by day", "value": tval} if tval is not None else None,
            "threshold": threshold}
    sup = {"name": "mean next-day excess return > 0", "value": mean_ex, "passed": sup_pass}

    if n < 100 or G < 60:
        status = "not observable"
        decided = ("Minimum not reached: %d down-day cases in the regime (need 100) over %d distinct days (need 60)."
                   % (n, G))
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tval >= 2 and mean_ex is not None and mean_ex > 0:
        status = "confirmed"
        decided = "Confirm: the slope's t is 2 or more and the mean next-day excess return is above 0."
    elif tval >= 2:
        status = "inconclusive"
        decided = "A slope t of 2 or more with a mean excess return at or below 0 is inconclusive."
    elif tval <= -2:
        status = "rejected"
        decided = "Reject: the slope's t is -2 or less."
    else:
        status = "inconclusive"
        decided = "A slope t between -2 and 2 is inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
