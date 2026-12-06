import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "lower_wick"
    H = 3

    def _to_days(ts):
        s = pd.Series(ts)
        if pd.api.types.is_numeric_dtype(s):
            v = s.astype(float)
            unit = "ms" if np.nanmax(np.abs(v.values)) > 1e11 else "s"
            d = pd.to_datetime(v, unit=unit, utc=True)
        else:
            d = pd.to_datetime(s, utc=True)
        return d.dt.floor("D").dt.strftime("%Y-%m-%d").values

    def _comp(df, key):
        col = "debug_info.components.%s.%s" % (COMP, key)
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce").values.astype(float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" not in df.columns:
            return out
        for i, cell in enumerate(df["debug_info.components"].values):
            c = cell
            if isinstance(c, str):
                try:
                    c = json.loads(c)
                except Exception:
                    continue
            if isinstance(c, dict):
                sub = c.get(COMP)
                if isinstance(sub, str):
                    try:
                        sub = json.loads(sub)
                    except Exception:
                        sub = None
                if isinstance(sub, dict):
                    v = sub.get(key)
                    try:
                        out[i] = float(v)
                    except Exception:
                        pass
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    # ---------- 2. data for the criterion ----------
    cases = []  # (coin, day, forecast, fwd_ret)
    coin_mean = {}

    for coin, wins in bars.items():
        all_fwd = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            o = pd.to_numeric(df["open"], errors="coerce").values.astype(float)
            h = pd.to_numeric(df["high"], errors="coerce").values.astype(float)
            l = pd.to_numeric(df["low"], errors="coerce").values.astype(float)
            c = pd.to_numeric(df["close"], errors="coerce").values.astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values.astype(float)

            raw = _comp(df, "last_history_value")
            rng_mean = pd.Series(h - l).rolling(20, min_periods=20).mean().values
            with np.errstate(divide="ignore", invalid="ignore"):
                raw_px = (np.minimum(o, c) - l) / rng_mean
            raw = np.where(np.isnan(raw), raw_px, raw)

            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & (fc > 0) & np.isfinite(raw) & (raw > 0)).sum())

            post = _comp(df, "post_pipeline_value")
            days = _to_days(df["timestamp"])
            rt = df["regime_trend"].astype(str).values
            ra = df["regime_agitation"].astype(str).values
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    continue
                if not (np.isfinite(c[i]) and np.isfinite(c[i + H]) and c[i] != 0):
                    continue
                r = c[i + H] / c[i] - 1.0
                all_fwd.append(r)
                if rt[i] == "rising" and ra[i] == "agitated" and np.isfinite(post[i]):
                    coin_rows.append((coin, days[i], float(post[i]), r))
        coin_mean[coin] = float(np.mean(all_fwd)) if all_fwd else np.nan
        for (cn, d, f, r) in coin_rows:
            if np.isfinite(coin_mean[cn]):
                cases.append((cn, d, f, r - coin_mean[cn]))

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.9)

    reading = ("Situation = bars whose raw lower-wick value (recorded, else recomputed from prices) is above 0, "
               "expected side long (forecast > 0); cases = grid bars (positions 0,3,6,... per window) where "
               "regime_trend is rising and regime_agitation agitated with a recorded post_pipeline_value and a full "
               "3-bar return in the window; coin mean = mean 3-day grid return over all its windows; slope t = OLS "
               "with intercept and day-clustered standard errors (CR1 small-sample correction); top third = the "
               "ceil(n/3) cases with the largest forecast (stable order on ties); minimum counts below 100 cases or "
               "50 days give 'not observable'.")

    main_name = "t of slope of 3-day excess return on forecast (regime bars, 3-bar grid, day-clustered)"
    thr = "t >= 2 confirms (with positive top-third excess); t <= -2 rejects; otherwise inconclusive"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"independent cases": None, "distinct days": None},
            "decided_by": "Fewer than 90% of the bars with a non-zero forecast are long bars with a positive lower "
                          "shadow, so the config does not trade the plan's situation on its side.",
            "reading": reading,
        }

    n_cases = len(cases)
    days_arr = np.array([x[1] for x in cases]) if cases else np.array([])
    n_days = int(len(np.unique(days_arr))) if n_cases else 0
    counts = {"independent cases": int(n_cases), "distinct days": int(n_days)}

    slope = None
    tval = None
    top_mean = None
    if n_cases >= 3:
        f = np.array([x[2] for x in cases], dtype=float)
        y = np.array([x[3] for x in cases], dtype=float)
        X = np.column_stack([np.ones(n_cases), f])
        XtX = X.T @ X
        try:
            XtX_inv = np.linalg.inv(XtX)
            beta = XtX_inv @ (X.T @ y)
            u = y - X @ beta
            meat = np.zeros((2, 2))
            uniq, inv = np.unique(days_arr, return_inverse=True)
            G = len(uniq)
            for g in range(G):
                m = inv == g
                s = X[m].T @ u[m]
                meat += np.outer(s, s)
            k = 2
            corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - k)) if G > 1 else np.nan
            V = corr * XtX_inv @ meat @ XtX_inv
            slope = float(beta[1])
            se = float(np.sqrt(V[1, 1])) if np.isfinite(V[1, 1]) and V[1, 1] > 0 else np.nan
            tval = float(slope / se) if np.isfinite(se) and se > 0 else None
        except np.linalg.LinAlgError:
            slope, tval = None, None
        order = np.argsort(-f, kind="stable")
        n_top = int(np.ceil(n_cases / 3.0))
        top_mean = float(np.mean(y[order[:n_top]])) if n_top > 0 else None

    sup_pass = (top_mean > 0) if top_mean is not None else None
    main = {"name": main_name, "value": tval,
            "statistic": ({"name": "day-clustered OLS slope t", "value": tval} if tval is not None else None),
            "threshold": thr}
    sup = {"name": "mean excess 3-day return of top-third forecast cases", "value": top_mean, "passed": sup_pass}

    if n_cases < 100 or n_days < 50:
        status = "not observable"
        decided = ("Minimum not reached: %d independent cases (need 100) on %d distinct days (need 50)."
                   % (n_cases, n_days))
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "Confirm rule: the slope's t is 2 or more and the top-third mean excess return is positive."
    elif tval <= -2:
        status = "rejected"
        decided = "Reject rule: the slope's t is -2 or less."
    elif tval >= 2:
        status = "inconclusive"
        decided = "Inconclusive rule: the slope's t is 2 or more but the top-third excess return is not positive."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: the slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
