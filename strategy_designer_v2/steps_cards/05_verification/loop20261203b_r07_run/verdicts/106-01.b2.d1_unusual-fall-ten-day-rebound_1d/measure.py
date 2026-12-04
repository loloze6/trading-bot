import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 10
    COMP = "scaled_fall"
    RAW_FLAT = "debug_info.components.%s.last_history_value" % COMP

    def _parse_comp(v):
        if isinstance(v, str):
            try:
                v = json.loads(v)
            except Exception:
                return np.nan
        if isinstance(v, dict):
            c = v.get(COMP)
            if isinstance(c, str):
                try:
                    c = json.loads(c)
                except Exception:
                    return np.nan
            if isinstance(c, dict):
                x = c.get("last_history_value")
                try:
                    return float(x) if x is not None else np.nan
                except Exception:
                    return np.nan
        return np.nan

    def _raw_series(df):
        if RAW_FLAT in df.columns:
            return pd.to_numeric(df[RAW_FLAT], errors="coerce").reset_index(drop=True)
        if "debug_info.components" in df.columns:
            return pd.Series([_parse_comp(v) for v in df["debug_info.components"]], dtype=float)
        return pd.Series(np.nan, index=range(len(df)), dtype=float)

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    grid_rows = []          # (coin, ts, forecast, r10)
    coin_grid_returns = {}  # coin -> list of all grid 10-bar returns

    for coin, wins in bars.items():
        coin_grid_returns.setdefault(coin, [])
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").values
            fc = pd.to_numeric(df["forecast"], errors="coerce").fillna(0.0).values
            raw = _raw_series(df).values
            ret1 = np.full(len(df), np.nan)
            if len(df) > 1:
                ret1[1:] = close[1:] / close[:-1] - 1.0
            # down day: raw scaled return < 0 (its sign is the day's return's sign);
            # where the raw value is missing, the close-to-close return inside the window
            down = np.where(~np.isnan(raw), raw < 0, np.where(~np.isnan(ret1), ret1 < 0, False))
            active = fc != 0
            n_active += int(active.sum())
            n_agree += int((active & down & (fc > 0)).sum())

            ts = pd.to_datetime(df["timestamp"], utc=True)
            for i in range(0, len(df), H):
                if i + H >= len(df):
                    break
                c0, c1 = close[i], close[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_grid_returns[coin].append(r)
                grid_rows.append((coin, ts.iloc[i], fc[i], r))

    agreement = (n_agree / n_active) if n_active > 0 else 0.0
    passed = n_active > 0 and agreement >= 0.90

    main_name = "slope of the 10-bar unusual move on the forecast (cases: forecast > 0 on the 10-bar grid)"
    thr = "slope t >= 2 confirms (with mean unusual move > 0); slope t <= -2 rejects"
    reading = ("Down day read as the raw scaled_fall value < 0 (close-to-close return where it is missing); "
               "the coin's mean 10-bar return is the mean over all its non-overlapping grid returns across windows; "
               "the regression has an intercept and the slope t uses day-clustered sandwich errors with the "
               "G/(G-1)*(N-1)/(N-K) correction; a day is the UTC date of the case's bar; the plan's 100 cases / "
               "40 days minimum is applied as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are down days with a positive "
                           "(long) forecast, as the plan's situation (a down day, long) requires."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    coin_mean = {c: (float(np.mean(v)) if len(v) else np.nan) for c, v in coin_grid_returns.items()}
    cases = [(c, t, f, r - coin_mean[c]) for (c, t, f, r) in grid_rows
             if f > 0 and np.isfinite(coin_mean.get(c, np.nan))]
    n_cases = len(cases)
    days = pd.Series([t.normalize() for (_, t, _, _) in cases]) if n_cases else pd.Series([], dtype="datetime64[ns, UTC]")
    n_days = int(days.nunique()) if n_cases else 0
    counts = {"cases": int(n_cases), "distinct days": n_days}

    slope = None
    t_slope = None
    mean_u = None
    if n_cases >= 3:
        f = np.array([x[2] for x in cases], dtype=float)
        u = np.array([x[3] for x in cases], dtype=float)
        mean_u = float(np.mean(u))
        X = np.column_stack([np.ones(n_cases), f])
        XtX = X.T @ X
        try:
            bread = np.linalg.inv(XtX)
            beta = bread @ X.T @ u
            e = u - X @ beta
            slope = float(beta[1])
            codes, _ = pd.factorize(days)
            G = int(codes.max()) + 1
            meat = np.zeros((2, 2))
            for g in range(G):
                m = codes == g
                s = X[m].T @ e[m]
                meat += np.outer(s, s)
            K = 2
            if G > 1 and n_cases > K:
                adj = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - K))
                V = adj * bread @ meat @ bread
                se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
                t_slope = float(slope / se) if np.isfinite(se) and se > 0 else None
        except np.linalg.LinAlgError:
            pass
    elif n_cases > 0:
        mean_u = float(np.mean([x[3] for x in cases]))

    sup_pass = (mean_u is not None and mean_u > 0) if mean_u is not None else None
    supporting = {"name": "mean unusual 10-bar move over the cases > 0",
                  "value": mean_u, "passed": sup_pass}
    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "slope t, day-clustered standard errors", "value": t_slope}
                          if t_slope is not None else None),
            "threshold": thr}

    if n_cases < 100 or n_days < 40:
        status = "not observable"
        decided = ("The plan's minimum of 100 cases on at least 40 distinct days is not reached (%d cases on %d days)."
                   % (n_cases, n_days))
    elif t_slope is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif t_slope >= 2 and sup_pass:
        status = "confirmed"
        decided = "Confirm: the slope's t is 2 or more and the mean unusual move over the cases is above 0."
    elif t_slope <= -2:
        status = "rejected"
        decided = "Reject: the slope's t is -2 or less: larger scaled falls are followed by smaller excess 10-day returns."
    elif t_slope >= 2:
        status = "inconclusive"
        decided = "Inconclusive: a confirming t with a mean unusual move of 0 or less."
    else:
        status = "inconclusive"
        decided = "Inconclusive: the slope's t is between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
