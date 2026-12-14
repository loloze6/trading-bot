import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "day_fall"

    def _parse_cell(v):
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

    def _comp_series(df, key):
        flat = f"debug_info.components.{COMP}.{key}"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce")
        if "debug_info.components" in df.columns:
            out = []
            for v in df["debug_info.components"].values:
                d = _parse_cell(v)
                val = np.nan
                if isinstance(d, dict):
                    c = d.get(COMP)
                    if isinstance(c, dict) and c.get(key) is not None:
                        try:
                            val = float(c.get(key))
                        except Exception:
                            val = np.nan
                out.append(val)
            return pd.Series(out, index=df.index, dtype=float)
        return pd.Series(np.nan, index=df.index, dtype=float)

    def _dates(ts):
        if pd.api.types.is_numeric_dtype(ts):
            s = pd.to_numeric(ts, errors="coerce")
            unit = "ms" if s.dropna().abs().median() > 1e11 else "s"
            t = pd.to_datetime(s, unit=unit, utc=True)
        else:
            t = pd.to_datetime(ts, utc=True, errors="coerce")
        return t.dt.floor("D")

    # ---------- per-coin mean daily return over all windows ----------
    coin_mean = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            if df is None or len(df) < 2:
                continue
            c = pd.to_numeric(df["close"], errors="coerce").reset_index(drop=True)
            r = (c.shift(-1) / c - 1).dropna()
            rets.append(r.values)
        allr = np.concatenate(rets) if rets else np.array([])
        coin_mean[coin] = float(np.mean(allr)) if allr.size else np.nan

    # ---------- situation check + collect measure rows ----------
    n_active = 0
    n_agree = 0
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce")
            fc = pd.to_numeric(df["forecast"], errors="coerce")

            raw = _comp_series(df, "last_history_value")
            computed = (-(close / close.shift(1) - 1)).clip(lower=0) * 100.0
            raw = raw.where(raw.notna(), computed)

            active = fc.notna() & (fc != 0)
            agree = active & (raw > 0) & (fc > 0)
            n_active += int(active.sum())
            n_agree += int(agree.sum())

            post = _comp_series(df, "post_pipeline_value")
            post = post.where(post.notna(), fc)

            nxt = close.shift(-1) / close - 1
            excess = nxt - coin_mean[coin]
            in_reg = (df["regime_trend"].astype(str) == "falling") & \
                     (df["regime_agitation"].astype(str) == "agitated")
            dates = _dates(df["timestamp"])
            sel = in_reg & (fc > 0) & post.notna() & excess.notna() & dates.notna()
            for i in np.where(sel.values)[0]:
                rows.append((float(post.iloc[i]), float(excess.iloc[i]), dates.iloc[i]))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    reading = ("Situation = bars with the raw day_fall above 0 (recomputed from closes where not recorded) on the long side, "
               "regime left out of the check; cases = in-regime (falling, agitated) bars with forecast > 0 and a next close in the "
               "same window, x = day_fall post_pipeline_value (forecast where missing), OLS with intercept and a day-clustered "
               "sandwich SE without small-sample correction, and the plan's 'fewer than the minimum' rule mapped to 'not observable'.")

    main_name = "slope of next-day excess return on the forecast (in-regime down days)"
    thr = "t >= 2 confirms (with weighted mean excess > 0); t <= -2 rejects"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": None,
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on long side": n_agree},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are down days with a positive (long) forecast, "
                           "so the config does not trade the plan's situation (a one-day fall, long)."),
            "reading": reading,
        }

    n_cases = len(rows)
    n_dates = len(set(r[2] for r in rows)) if rows else 0
    counts = {"in-regime down days": n_cases, "distinct dates": n_dates}

    slope = None
    t = None
    wmean = None
    if n_cases >= 3:
        x = np.array([r[0] for r in rows])
        y = np.array([r[1] for r in rows])
        g = pd.Series([r[2] for r in rows]).astype(str).values
        X = np.column_stack([np.ones_like(x), x])
        XtX = X.T @ X
        try:
            XtX_inv = np.linalg.inv(XtX)
            beta = XtX_inv @ (X.T @ y)
            u = y - X @ beta
            meat = np.zeros((2, 2))
            df_s = pd.DataFrame({"g": g, "s0": X[:, 0] * u, "s1": X[:, 1] * u})
            sums = df_s.groupby("g")[["s0", "s1"]].sum().values
            for s in sums:
                meat += np.outer(s, s)
            V = XtX_inv @ meat @ XtX_inv
            se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
            slope = float(beta[1])
            t = float(slope / se) if se and np.isfinite(se) and se > 0 else None
        except np.linalg.LinAlgError:
            slope, t = None, None
        if x.sum() > 0:
            wmean = float(np.sum(x * y) / np.sum(x))

    sup_pass = None if wmean is None else bool(wmean > 0)

    if n_cases < 60 or n_dates < 40:
        status = "not observable"
        decided = (f"The plan's minimum is not reached: {n_cases} in-regime down days (need 60) on "
                   f"{n_dates} distinct dates (need 40).")
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the forecast-weighted mean excess return is above 0."
    elif t <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less: larger falls are followed by smaller next-day returns than holding."
    elif t >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the forecast-weighted mean excess return is not above 0."
    else:
        status = "inconclusive"
        decided = "The slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if t is None else {"name": "slope t, SE clustered by day", "value": t},
            "threshold": thr,
        },
        "supporting_check": {
            "name": "forecast-weighted mean next-day excess return > 0",
            "value": wmean,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
