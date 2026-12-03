import json
import numpy as np
import pandas as pd


def measure(bars):
    H = 3
    COMP = "range_pos"

    def _parse_comp(cell):
        if cell is None:
            return None
        if isinstance(cell, float) and np.isnan(cell):
            return None
        if isinstance(cell, str):
            try:
                cell = json.loads(cell)
            except Exception:
                return None
        if not isinstance(cell, dict):
            return None
        c = cell.get(COMP)
        if isinstance(c, str):
            try:
                c = json.loads(c)
            except Exception:
                return None
        if not isinstance(c, dict):
            return None
        v = c.get("last_history_value")
        try:
            v = float(v)
        except (TypeError, ValueError):
            return None
        return v if np.isfinite(v) else None

    def _raw_recorded(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            return pd.to_numeric(df[flat], errors="coerce").reset_index(drop=True)
        if "debug_info.components" in df.columns:
            vals = [_parse_comp(x) for x in df["debug_info.components"].tolist()]
            return pd.Series([np.nan if v is None else v for v in vals], dtype=float)
        return pd.Series(np.nan, index=range(len(df)), dtype=float)

    def _raw_from_prices(df):
        # Donchian position, period 20, high_low, current bar included: -20 at low, +20 at high, 0 at middle
        hi = df["high"].astype(float).reset_index(drop=True).rolling(20, min_periods=20).max()
        lo = df["low"].astype(float).reset_index(drop=True).rolling(20, min_periods=20).min()
        c = df["close"].astype(float).reset_index(drop=True)
        rng = hi - lo
        pos = 20.0 * (2.0 * (c - lo) / rng - 1.0)
        return pos.where(rng > 0)

    # ---------- collect ----------
    active_total = 0
    active_agree = 0
    coin_grid_rets = {}
    cases = []  # (coin, day, ret3, x, forecast)

    for coin, wins in bars.items():
        coin_grid_rets.setdefault(coin, [])
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            raw_rec = _raw_recorded(df)
            raw_px = _raw_from_prices(df)
            raw_any = raw_rec.where(raw_rec.notna(), raw_px)

            # situation check: active bars must be bars with close below range middle, long side
            act = fc.notna() & (fc != 0)
            sit = raw_any.notna() & (raw_any < 0) & (fc > 0)
            active_total += int(act.sum())
            active_agree += int((act & sit).sum())

            n = len(df)
            ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
            rt = df["regime_trend"].astype(str) if "regime_trend" in df.columns else pd.Series([""] * n)
            ra = df["regime_agitation"].astype(str) if "regime_agitation" in df.columns else pd.Series([""] * n)
            for i in range(0, n, H):
                if i + H >= n:
                    break
                c0, c1 = close.iloc[i], close.iloc[i + H]
                if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                    continue
                r = c1 / c0 - 1.0
                coin_grid_rets[coin].append(r)
                if rt.iloc[i] == "choppy" and ra.iloc[i] == "agitated" and pd.notna(raw_rec.iloc[i]):
                    day = ts.iloc[i].floor("D") if pd.notna(ts.iloc[i]) else None
                    cases.append((coin, str(day), r, -float(raw_rec.iloc[i]),
                                  float(fc.iloc[i]) if pd.notna(fc.iloc[i]) else np.nan))

    agreement = (active_agree / active_total) if active_total > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.9)

    main_name = "slope of excess 3-bar return on negated raw range position (in-regime grid)"
    thr = "slope t >= 2 (with supporting mean > 0) confirms; t <= -2 rejects"
    reading_base = ("Situation = recorded raw range_pos < 0 (recomputed from prices where not recorded) with forecast > 0; "
                    "in-regime = regime_trend 'choppy' and regime_agitation 'agitated' on the grid bar; coin mean 3-bar return "
                    "taken over the same non-overlapping grid of all its bars in all windows; clustered SE by UTC day with the "
                    "usual G/(G-1)*(N-1)/(N-K) small-sample factor; plan's minimum counts treated as 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": int(active_total)},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are long bars with the close below the "
                           "20-day range middle (raw range_pos < 0), as the Fidelity's situation requires."),
            "reading": reading_base,
        }

    coin_mean = {c: (float(np.mean(v)) if len(v) else np.nan) for c, v in coin_grid_rets.items()}

    if cases:
        cd = pd.DataFrame(cases, columns=["coin", "day", "r", "x", "fc"])
        cd["y"] = cd["r"] - cd["coin"].map(coin_mean)
        cd = cd.dropna(subset=["y", "x"]).reset_index(drop=True)
    else:
        cd = pd.DataFrame(columns=["coin", "day", "r", "x", "fc", "y"])

    n_cases = int(len(cd))
    pos = cd[cd["fc"] > 0] if n_cases else cd
    n_pos = int(len(pos))

    # supporting check
    sup_mean = float(pos["y"].mean()) if n_pos > 0 else None
    sup_pass = (sup_mean is not None and sup_mean > 0)

    # main measure: OLS with day-clustered SE
    slope, tval = None, None
    if n_cases >= 3 and cd["x"].astype(float).var() > 0:
        X = np.column_stack([np.ones(n_cases), cd["x"].astype(float).values])
        y = cd["y"].astype(float).values
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        e = y - X @ beta
        meat = np.zeros((2, 2))
        groups = cd["day"].values
        for g in pd.unique(groups):
            m = groups == g
            s = X[m].T @ e[m]
            meat += np.outer(s, s)
        G = len(pd.unique(groups))
        K = 2
        if G > 1 and n_cases > K:
            corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - K))
            V = corr * XtX_inv @ meat @ XtX_inv
            se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
            slope = float(beta[1])
            tval = float(slope / se) if np.isfinite(se) and se > 0 else None
        else:
            slope = float(beta[1])

    counts = {"grid cases": n_cases, "grid cases with forecast > 0": n_pos}

    if n_cases < 100 or n_pos < 30:
        status = "not observable"
        decided = ("Minimum counts not reached: the plan needs at least 100 grid cases and at least 30 with forecast > 0 "
                   "(have %d and %d)." % (n_cases, n_pos))
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif tval >= 2 and sup_pass:
        status = "confirmed"
        decided = "Confirm rule: the slope's t is 2 or more and the mean excess return of forecast > 0 cases is above 0."
    elif tval <= -2:
        status = "rejected"
        decided = "Reject rule: the slope's t is -2 or less (lower closes in the range followed by smaller rises)."
    elif tval >= 2:
        status = "inconclusive"
        decided = "Inconclusive rule: a confirming slope t whose supporting mean is not above 0."
    else:
        status = "inconclusive"
        decided = "Inconclusive rule: the slope's t lies between -2 and 2."

    return {
        "status": status,
        "situation_check": {"agreement": None if agreement is None else float(agreement), "passed": bool(passed)},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": None if tval is None else {"name": "slope t, SE clustered by day", "value": tval},
            "threshold": thr,
        },
        "supporting_check": {
            "name": "mean excess 3-bar return of grid cases with forecast > 0 above 0",
            "value": sup_mean,
            "passed": bool(sup_pass) if sup_mean is not None else None,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading_base + ("" if agreement is not None else " No active bars: the situation check is passed vacuously."),
    }
