import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    COMP = "agitation_age"
    FLAT_COL = "debug_info.components.%s.last_history_value" % COMP

    def _raw_component(df):
        # Raw value of the strategy component, NaN where not recorded.
        if FLAT_COL in df.columns:
            return pd.to_numeric(df[FLAT_COL], errors="coerce").to_numpy(dtype=float)
        out = np.full(len(df), np.nan)
        if "debug_info.components" not in df.columns:
            return out
        for i, v in enumerate(df["debug_info.components"].tolist()):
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
                    x = c.get("last_history_value")
                    try:
                        x = float(x)
                        if np.isfinite(x):
                            out[i] = x
                    except Exception:
                        pass
        return out

    def _regime_mask(df):
        tr = df["regime_trend"].astype(str).str.strip().str.lower()
        ag = df["regime_agitation"].astype(str).str.strip().str.lower()
        return ((tr == "falling") & (ag == "agitated")).to_numpy()

    # ---------- 1. Situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            fc = pd.to_numeric(df["forecast"], errors="coerce").to_numpy(dtype=float)
            active = np.isfinite(fc) & (fc != 0)
            sit = _regime_mask(df)
            n_active += int(active.sum())
            n_agree += int((active & sit & (fc > 0)).sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if n_active == 0 else (agreement >= 0.90)

    reading = ("Situation = bars with regime_trend 'falling' and regime_agitation 'agitated', expected side long; "
               "cases = falling-agitated bars at positions 0,5,10,... of each window with the raw agitation_age recorded "
               "and a close 5 bars later in the same window; normal drift = the coin's mean 5-bar return on that grid over "
               "all its windows; slope from OLS with intercept, t with day-clustered (CR1) standard errors; "
               "fewer than 50 cases is 'not observable'")
    if n_active == 0:
        reading += "; no active bars, so the situation check is passed vacuously"
    reading += "."

    main_name = "OLS slope of 5-day excess return on raw agitation age"
    threshold = "confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; at least 50 cases"

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": int(n_active)},
            "decided_by": ("Only %.1f%% of the bars with a non-zero forecast are long bars of the falling agitated "
                           "regime, below the 90%% required." % (100.0 * agreement)),
            "reading": reading,
        }

    # ---------- 2. Criterion ----------
    xs, ys, days = [], [], []
    for coin, wins in bars.items():
        # normal drift: mean 5-bar return on the non-overlapping grid of all windows
        drift_rets = []
        per_win = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = pd.to_numeric(df["close"], errors="coerce").to_numpy(dtype=float)
            n = len(df)
            grid = np.arange(0, n, H)
            grid = grid[grid + H < n]
            fwd = close[grid + H] / close[grid] - 1.0
            ok = np.isfinite(fwd)
            drift_rets.extend(fwd[ok].tolist())
            per_win.append((df, grid, fwd))
        if len(drift_rets) == 0:
            continue
        drift = float(np.mean(drift_rets))
        for df, grid, fwd in per_win:
            if len(grid) == 0:
                continue
            raw = _raw_component(df)[grid]
            reg = _regime_mask(df)[grid]
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce").dt.floor("D").to_numpy()[grid]
            keep = reg & np.isfinite(raw) & np.isfinite(fwd)
            for x, r, d in zip(raw[keep], fwd[keep], ts[keep]):
                xs.append(float(x))
                ys.append(float(r - drift))
                days.append(str(d))

    n_cases = len(xs)
    n_days = len(set(days))
    counts = {"grid cases in the regime": int(n_cases), "days": int(n_days)}

    slope = None
    t = None
    if n_cases >= 3:
        x = np.asarray(xs)
        y = np.asarray(ys)
        X = np.column_stack([np.ones(n_cases), x])
        XtX = X.T @ X
        if np.linalg.matrix_rank(XtX) == 2:
            XtX_inv = np.linalg.inv(XtX)
            beta = XtX_inv @ X.T @ y
            e = y - X @ beta
            slope = float(beta[1])
            g = pd.Series(days)
            meat = np.zeros((2, 2))
            for _, idx in g.groupby(g).groups.items():
                idx = np.asarray(list(idx))
                s = X[idx].T @ e[idx]
                meat += np.outer(s, s)
            G = n_days
            if G >= 2 and n_cases > 2:
                corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - 2.0))
                V = corr * XtX_inv @ meat @ XtX_inv
                se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else float("nan")
                if np.isfinite(se) and se > 0:
                    t = slope / se

    if n_cases < 50:
        status = "not observable"
        decided_by = "Only %d grid cases in the regime, fewer than the 50 the plan requires." % n_cases
    elif t is None or not np.isfinite(t):
        status = "inconclusive"
        decided_by = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and t >= 2:
        status = "confirmed"
        decided_by = "The slope is positive with t >= 2 from at least 50 cases (confirm rule)."
    elif slope < 0 and t <= -2:
        status = "rejected"
        decided_by = "The slope is negative with t <= -2 from at least 50 cases (reject rule)."
    else:
        status = "inconclusive"
        decided_by = "The slope's t lies between -2 and 2 with at least 50 cases (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": (float(slope) if slope is not None else None),
            "statistic": ({"name": "slope t, day-clustered", "value": float(t)}
                          if (t is not None and np.isfinite(t)) else None),
            "threshold": threshold,
        },
        "supporting_check": None,
        "counts": counts,
        "decided_by": decided_by,
        "reading": reading,
    }
