import json
import ast
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    NEAR, OFF = "near_high", "offset"

    # ---------- helpers ----------
    def _parse_cell(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str) and v.strip():
            try:
                return json.loads(v)
            except Exception:
                try:
                    r = ast.literal_eval(v)
                    return r if isinstance(r, dict) else None
                except Exception:
                    return None
        return None

    def _comp(df, cid, key):
        flat = f"debug_info.components.{cid}.{key}"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").reset_index(drop=True)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].values):
                d = _parse_cell(v)
                if not d:
                    continue
                c = d.get(cid)
                if isinstance(c, dict) and key in c:
                    try:
                        out[i] = float(c[key])
                    except Exception:
                        pass
        return pd.Series(out)

    def _standardise(raw, window=60, min_periods=20):
        # raw: values in time order (NaN where not recorded); history = recorded values only
        vals = raw.values.astype(float)
        out = np.full(len(vals), np.nan)
        hist = []
        for i, v in enumerate(vals):
            if np.isnan(v):
                continue
            past = hist[-window:]
            if len(past) < min_periods:
                out[i] = 0.0
            else:
                m = np.mean(np.abs(past))
                out[i] = 0.0 if m == 0 else float(np.clip(v * 10.0 / m, -20, 20))
            hist.append(v)
        return out

    # ---------- 1. situation check ----------
    n_active, n_agree = 0, 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            pp_near = _comp(df, NEAR, "post_pipeline_value").values
            pp_off = _comp(df, OFF, "post_pipeline_value").values
            raw_near = _comp(df, NEAR, "last_history_value")
            rebuilt_near = _standardise(raw_near)
            for i in range(len(df)):
                f = fc[i]
                if np.isnan(f) or f == 0:
                    continue
                n_active += 1
                if not np.isnan(pp_near[i]):
                    off = pp_off[i] if not np.isnan(pp_off[i]) else 10.0
                    exp = (pp_near[i] + off) / 2.0
                elif not np.isnan(rebuilt_near[i]):
                    exp = (rebuilt_near[i] + 10.0) / 2.0
                else:
                    continue  # component not recorded: not a bar of the situation
                exp = float(np.clip(exp, -20, 20))
                if np.sign(exp) != 0 and np.sign(exp) == np.sign(f):
                    n_agree += 1
    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)

    main_name = "clustered OLS slope of drift-removed 5-day return on forecast"
    thr = "slope t >= 2 (with positive supporting difference) confirms; t <= -2 rejects"
    reading = ("Situation side: long when the close is nearer its 20-day high than usual "
               "((standardised distance + 10)/2 > 0), short when further, read from post_pipeline_value "
               "or rebuilt from last_history_value; in-profile grid cases are grid bars with "
               "regime_trend == 'rising' and a non-missing forecast (zeros included); drift is the mean "
               "5-day return over all grid bars of all the coin's windows; t uses day-clustered standard "
               "errors; the plan's minimum counts are applied as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast have the sign the plan's situation "
                           "implies (long nearer the 20-day high than usual, short further below it)."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_cases = []
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").values
            rt = df["regime_trend"].astype(str).values if "regime_trend" in df.columns else np.array([""] * len(df))
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce").dt.floor("D")
            n = len(df)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_rets.append(r)
                if rt[i] == "rising" and np.isfinite(fc[i]) and not pd.isna(ts.iloc[i]):
                    coin_cases.append((r, float(fc[i]), ts.iloc[i]))
        if not coin_rets:
            continue
        drift = float(np.mean(coin_rets))
        for r, f, d in coin_cases:
            rows.append((r - drift, f, d))

    N = len(rows)
    days = pd.Series([r[2] for r in rows]) if N else pd.Series([], dtype="datetime64[ns, UTC]")
    n_days = int(days.nunique()) if N else 0
    counts = {"independent in-profile grid cases": int(N), "distinct days": n_days}

    y = np.array([r[0] for r in rows], dtype=float)
    x = np.array([r[1] for r in rows], dtype=float)

    # supporting check
    pos, neg = y[x > 0], y[x < 0]
    if len(pos) > 0 and len(neg) > 0:
        diff = float(pos.mean() - neg.mean())
        sup_pass = bool(diff > 0)
    else:
        diff, sup_pass = None, None

    # clustered OLS
    slope, tstat = None, None
    if N >= 3 and np.var(x) > 0:
        X = np.column_stack([np.ones(N), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        e = y - X @ beta
        codes = pd.factorize(days)[0]
        G = int(codes.max()) + 1
        meat = np.zeros((2, 2))
        for g in range(G):
            m = codes == g
            s = X[m].T @ e[m]
            meat += np.outer(s, s)
        V = XtX_inv @ meat @ XtX_inv
        if G > 1 and N > 2:
            V *= (G / (G - 1.0)) * ((N - 1.0) / (N - 2.0))
        slope = float(beta[1])
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        tstat = float(slope / se) if np.isfinite(se) and se > 0 else None

    if N < 100 or n_days < 50:
        status = "not observable"
        decided = (f"Minimum counts not reached: {N} in-profile grid cases (needs 100) "
                   f"and {n_days} distinct days (needs 50).")
    elif tstat is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tstat >= 2 and sup_pass is True:
        status = "confirmed"
        decided = "The slope's t is 2 or more and the supporting difference is positive."
    elif tstat <= -2:
        status = "rejected"
        decided = "The slope's t is -2 or less."
    elif tstat >= 2:
        status = "inconclusive"
        decided = "The slope's t is 2 or more but the supporting difference is not positive."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "slope t (day-clustered)", "value": tstat} if tstat is not None else None),
            "threshold": thr,
        },
        "supporting_check": {
            "name": "mean drift-removed 5-day return, forecast > 0 minus forecast < 0",
            "value": diff,
            "passed": sup_pass,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
