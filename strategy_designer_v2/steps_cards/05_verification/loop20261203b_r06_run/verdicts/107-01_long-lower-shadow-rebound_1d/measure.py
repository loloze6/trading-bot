import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "lower_wick"
    H = 3
    MIN_CASES = 100

    def _get_comp_raw(df):
        """Raw value of the lower_wick component (last_history_value), NaN where not recorded."""
        n = len(df)
        flat = f"debug_info.components.{COMP}.last_history_value"
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").to_numpy(dtype=float)
        out = np.full(n, np.nan)
        if "debug_info.components" in df.columns:
            col = df["debug_info.components"].tolist()
            for i, v in enumerate(col):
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
                        val = c.get("last_history_value")
                        try:
                            out[i] = float(val)
                        except (TypeError, ValueError):
                            pass
        return out

    # ---------------- 1. situation check ----------------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            raw = _get_comp_raw(df)
            o = pd.to_numeric(df["open"], errors="coerce").to_numpy(dtype=float)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            lo = pd.to_numeric(df["low"], errors="coerce").to_numpy(dtype=float)
            shadow = np.minimum(o, c) - lo  # sign of shadow / mean range = sign of shadow
            sit_val = np.where(np.isfinite(raw), raw, shadow)
            active = np.isfinite(fc) & (fc != 0)
            n_active += int(active.sum())
            n_agree += int((active & (sit_val > 0) & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = bool(agreement is not None and agreement >= 0.9)

    main_name = "OLS slope of 3-day excess return (vs coin's mean 3-day return) on forecast, regime grid bars"
    threshold_txt = "slope t >= 2 confirms (with top-third mean excess > 0); t <= -2 rejects; else inconclusive"
    reading = ("Situation = bars with a positive lower shadow (raw lower_wick > 0, from prices where not recorded) and side long; "
               "grid = positions 0,3,6,... of each window, regime = regime_trend 'rising' and regime_agitation 'agitated' on the grid bar; "
               "coin mean = mean of its non-overlapping 3-bar returns over all windows; OLS with intercept, day-clustered SE (CR1); "
               "top third = the ceil(n/3) cases with the highest forecast (stable sort); the plan's 'fewer than 100 grid cases' is applied as a minimum count, hence 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold_txt},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("No active bars: the forecast never took a position." if n_active == 0 else
                           f"Only {agreement:.3f} of active bars are long bars with a positive lower shadow (below 0.90): "
                           "the config's forecast does not follow the plan's situation/side."),
            "reading": reading,
        }

    # ---------------- 2. criterion ----------------
    rows = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_rows = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            c = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            ts = pd.to_datetime(df["timestamp"], utc=True)
            tr = df["regime_trend"].astype(str).str.lower().to_numpy()
            ag = df["regime_agitation"].astype(str).str.lower().to_numpy()
            n = len(df)
            for p in range(0, n, H):
                if p + H >= n:
                    break
                r = c[p + H] / c[p] - 1.0
                if not np.isfinite(r):
                    continue
                coin_rets.append(r)
                if tr[p] == "rising" and ag[p] == "agitated" and np.isfinite(fc[p]):
                    coin_rows.append((r, fc[p], ts[p].floor("D")))
        if not coin_rets:
            continue
        mu = float(np.mean(coin_rets))
        for r, f, d in coin_rows:
            rows.append({"coin": coin, "excess": r - mu, "forecast": f, "day": d})

    data = pd.DataFrame(rows, columns=["coin", "excess", "forecast", "day"])
    n_cases = int(len(data))
    n_days = int(data["day"].nunique()) if n_cases else 0
    counts = {"grid cases in the regime": n_cases, "days of the cases": n_days}

    # slope and clustered t
    slope = None
    t_val = None
    if n_cases >= 3 and data["forecast"].std(ddof=0) > 0:
        X = np.column_stack([np.ones(n_cases), data["forecast"].to_numpy(dtype=float)])
        y = data["excess"].to_numpy(dtype=float)
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        resid = y - X @ beta
        meat = np.zeros((2, 2))
        codes = pd.factorize(data["day"])[0]
        G = int(codes.max()) + 1
        for g in range(G):
            m = codes == g
            s = X[m].T @ resid[m]
            meat += np.outer(s, s)
        if G > 1:
            corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - 2.0))
            V = corr * XtX_inv @ meat @ XtX_inv
            se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
            slope = float(beta[1])
            t_val = float(slope / se) if np.isfinite(se) and se > 0 else None
        else:
            slope = float(beta[1])

    # top third
    top_mean = None
    n_top = 0
    if n_cases > 0:
        order = np.argsort(-data["forecast"].to_numpy(dtype=float), kind="mergesort")
        n_top = int(np.ceil(n_cases / 3.0))
        top_mean = float(data["excess"].to_numpy(dtype=float)[order[:n_top]].mean())
    counts["top-third cases"] = n_top
    sup_pass = (top_mean > 0) if top_mean is not None else None

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "slope t, day-clustered", "value": t_val} if t_val is not None else None),
            "threshold": threshold_txt}
    sup = {"name": "mean excess 3-day return of top-third forecast cases > 0", "value": top_mean,
           "passed": (bool(sup_pass) if sup_pass is not None else None)}

    if n_cases < MIN_CASES:
        status = "not observable"
        decided = f"Only {n_cases} grid cases in the regime, fewer than the plan's minimum of 100."
    elif t_val is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed (no variation in forecast or too few days), so neither confirm nor reject is met."
    elif t_val >= 2 and sup_pass:
        status = "confirmed"
        decided = f"The slope's t is {t_val:.2f} (>= 2) and the top-third mean excess return is above 0."
    elif t_val <= -2:
        status = "rejected"
        decided = f"The slope's t is {t_val:.2f} (<= -2): longer shadows bring a smaller rise."
    elif t_val >= 2:
        status = "inconclusive"
        decided = f"The slope's t is {t_val:.2f} (>= 2) but the top-third mean excess return is at or below 0."
    else:
        status = "inconclusive"
        decided = f"The slope's t is {t_val:.2f}, between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": main,
        "supporting_check": sup,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
