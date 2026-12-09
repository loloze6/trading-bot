import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "fall20"
    H = 10
    MIN_CASES = 100

    def _parse(v):
        if isinstance(v, dict):
            return v
        if isinstance(v, str):
            try:
                d = json.loads(v)
                return d if isinstance(d, dict) else None
            except Exception:
                return None
        return None

    def _component(df, field):
        flat = "debug_info.components.%s.%s" % (COMP, field)
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" in df.columns:
            for i, v in enumerate(df["debug_info.components"].to_numpy()):
                d = _parse(v)
                if not d:
                    continue
                c = d.get(COMP)
                c = _parse(c) if not isinstance(c, dict) else c
                if not c or field not in c:
                    continue
                try:
                    out[i] = float(c[field])
                except Exception:
                    pass
        return out

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _component(df, "last_history_value")
            pp = _component(df, "post_pipeline_value")
            # fallback: recompute the 20-bar return from prices where the raw value is not recorded
            ret20 = np.full(len(df), np.nan)
            if len(df) > 20:
                ret20[20:] = close[20:] / close[:-20] - 1.0
            raw_f = np.where(np.isnan(raw), ret20, raw)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & np.isfinite(raw_f) & (raw_f < 0) & (fc < 0)).sum())
            prepared[(coin, w)] = (df, close, fc, pp)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "slope of 10-bar excess return on the forecast (choppy, forecast < 0)"
    thr = "confirm t >= 2, reject t <= -2, over at least 100 independent cases"
    supp_name = "mean excess 10-bar return of the most negative third of the forecast < 0"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are short bars on a negative "
                           "20-bar return, the Fidelity's situation and side." if n_active > 0 else
                           "The forecast is never non-zero, so the config never takes the plan's situation."),
            "reading": "Situation taken as the fall20 raw 20-bar return below 0 (recomputed from closes where not recorded), side short.",
        }

    # ---------- coin mean 10-bar return (holding), same grid, all windows ----------
    coin_rets = {}
    cases = []
    for (coin, w), (df, close, fc, pp) in prepared.items():
        n = len(df)
        ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
        trend = df["regime_trend"].astype(str).to_numpy() if "regime_trend" in df.columns else np.array([""] * n)
        for i in range(0, n, H):
            if i + H >= n:
                continue
            if not (np.isfinite(close[i]) and np.isfinite(close[i + H]) and close[i] > 0):
                continue
            r = close[i + H] / close[i] - 1.0
            coin_rets.setdefault(coin, []).append(r)
            f = pp[i] if np.isfinite(pp[i]) else fc[i]
            if trend[i] == "choppy" and np.isfinite(f) and f < 0 and not pd.isna(ts.iloc[i]):
                cases.append((coin, ts.iloc[i].floor("D"), float(f), r))

    coin_mean = {c: float(np.mean(v)) for c, v in coin_rets.items() if len(v) > 0}
    x = np.array([c[2] for c in cases], dtype=float)
    y = np.array([c[3] - coin_mean[c[0]] for c in cases], dtype=float)
    days = np.array([str(c[1]) for c in cases])
    n_cases = int(len(cases))
    n_days = int(len(np.unique(days))) if n_cases else 0

    slope = None
    t = None
    if n_cases >= 3 and np.var(x) > 0:
        X = np.column_stack([np.ones(n_cases), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        e = y - X @ beta
        meat = np.zeros((2, 2))
        for d in np.unique(days):
            m = days == d
            s = X[m].T @ e[m]
            meat += np.outer(s, s)
        G = n_days
        k = 2
        corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - k)) if G > 1 and n_cases > k else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        slope = float(beta[1])
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        t = float(slope / se) if np.isfinite(se) and se > 0 else None

    supp_val = None
    supp_pass = None
    if n_cases > 0:
        q = np.quantile(x, 1.0 / 3.0)
        sel = x <= q
        if sel.sum() > 0:
            supp_val = float(np.mean(y[sel]))
            supp_pass = bool(supp_val < 0)

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = "Fewer than 100 independent cases (%d), the plan's minimum count, so the data could not show the idea." % n_cases
    elif t is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no spread in the forecast), so neither rule is met."
    elif t >= 2 and supp_pass:
        status = "confirmed"
        decided = "Confirm: the slope has t >= 2 over at least 100 independent cases and the supporting check passes."
    elif t >= 2:
        status = "inconclusive"
        decided = "Inconclusive: the slope has t >= 2 but the supporting check fails."
    elif t <= -2:
        status = "rejected"
        decided = "Reject: the slope has t <= -2 over at least 100 independent cases."
    else:
        status = "inconclusive"
        decided = "Inconclusive: the slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": passed},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": ({"name": "OLS slope t, standard errors with cases of the same day summed (clustered by day)",
                           "value": t} if t is not None else None),
            "threshold": thr,
        },
        "supporting_check": {"name": supp_name, "value": supp_val, "passed": supp_pass},
        "counts": {"independent cases": n_cases, "days": n_days},
        "decided_by": decided,
        "reading": ("Cases are grid bars (positions 0,10,20,... of each window, with a full 10-bar forward return) where regime_trend is "
                    "'choppy' and fall20's post_pipeline_value (the forecast where it is not recorded) is below 0; holding is the coin's mean "
                    "10-bar return on the same grid over all its windows; 'cases on the same day summed together' is read as a slope from "
                    "all cases with its standard error from per-day summed scores (clustered by day); the 100 independent cases are the grid "
                    "cases; the most negative third is the cases at or below the forecast's 1/3 quantile."),
    }
