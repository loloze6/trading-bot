import numpy as np
import pandas as pd


def measure(bars):
    H = 5
    RAW = "debug_info.components.range_pos.last_history_value"
    PERIOD = 20

    def raw_range_pos(df):
        # Recorded raw value where present; recomputed from prices (20-bar Donchian
        # position on highs/lows, current bar included, -20 at low .. +20 at high) where missing.
        hi = pd.to_numeric(df["high"], errors="coerce")
        lo = pd.to_numeric(df["low"], errors="coerce")
        cl = pd.to_numeric(df["close"], errors="coerce")
        hh = hi.rolling(PERIOD, min_periods=PERIOD).max()
        ll = lo.rolling(PERIOD, min_periods=PERIOD).min()
        rng = hh - ll
        rec = 40.0 * (cl - ll) / rng.replace(0, np.nan) - 20.0
        rec = rec.where(rng != 0, 0.0)
        if RAW in df.columns:
            raw = pd.to_numeric(df[RAW], errors="coerce")
            return raw.where(raw.notna(), rec)
        return rec

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    prepared = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            raw = raw_range_pos(df)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            prepared[(coin, w)] = (df, raw, fc)
            active = fc.notna() & (fc != 0)
            n_active += int(active.sum())
            agree = active & (raw < 0) & (fc < 0)
            n_agree += int(agree.sum())

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = True if agreement is None else bool(agreement >= 0.90)

    main_name = "slope of 5-bar excess return on forecast (choppy calm, range_pos <= 0 grid bars)"
    threshold = "confirm: slope > 0 with t >= 2 and check passes; reject: slope < 0 with t <= -2; else inconclusive"
    reading = ("Situation is raw range_pos < 0 (below the middle) with forecast < 0, raw recomputed from prices where "
               "not recorded; the coin's mean 5-bar return is over all its grid bars in all windows; the slope's t uses "
               "cluster-robust (by UTC day, CR1) standard errors from OLS with an intercept; the plan's minimum counts "
               "give 'not observable' when not reached.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": float(agreement), "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"active bars": n_active, "active bars in situation on short side": n_agree},
            "decided_by": ("Fewer than 90% of bars with a non-zero forecast are bars with the close below the middle "
                           "of its 20-day range with a short forecast, as the Fidelity's situation and side require."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    rows = []
    coin_grid_rets = {}
    for (coin, w), (df, raw, fc) in prepared.items():
        cl = pd.to_numeric(df["close"], errors="coerce").values
        n = len(df)
        ts = pd.to_datetime(df["timestamp"], utc=True, errors="coerce")
        trend = df["regime_trend"].astype(str).values
        agit = df["regime_agitation"].astype(str).values
        for t in range(0, n, H):
            if t + H >= n:
                continue
            c0, c1 = cl[t], cl[t + H]
            if not (np.isfinite(c0) and np.isfinite(c1)) or c0 == 0:
                continue
            r = c1 / c0 - 1.0
            coin_grid_rets.setdefault(coin, []).append(r)
            rows.append({
                "coin": coin, "ret": r, "fc": fc.iloc[t], "raw": raw.iloc[t],
                "trend": trend[t], "agit": agit[t],
                "day": ts.iloc[t].strftime("%Y-%m-%d") if pd.notna(ts.iloc[t]) else None,
            })

    coin_mean = {c: float(np.mean(v)) for c, v in coin_grid_rets.items() if len(v) > 0}
    d = pd.DataFrame(rows)
    if len(d) > 0:
        d = d[(d["trend"] == "choppy") & (d["agit"] == "calm") & (d["raw"] <= 0)]
        d = d[d["fc"].notna() & d["day"].notna()]
        d = d.copy()
        d["excess"] = d["ret"] - d["coin"].map(coin_mean)
        d = d[d["excess"].notna()]
    else:
        d = pd.DataFrame(columns=["coin", "ret", "fc", "raw", "day", "excess"])

    neg = d[d["fc"] < 0]
    n_cases_neg = int(len(neg))
    n_days_neg = int(neg["day"].nunique()) if len(neg) else 0
    counts = {
        "grid cases with forecast < 0": n_cases_neg,
        "distinct days of those cases": n_days_neg,
        "grid cases in sample": int(len(d)),
    }

    # supporting check
    strong = d[d["fc"] <= -10]
    if len(strong) > 0:
        sc_val = float(strong["excess"].mean())
        sc_pass = bool(sc_val < 0)
    else:
        sc_val, sc_pass = None, False
    counts["grid cases with forecast <= -10"] = int(len(strong))
    supporting = {"name": "mean excess 5-bar return where forecast <= -10 below 0",
                  "value": sc_val, "passed": sc_pass}

    # clustered OLS slope
    slope, tval = None, None
    if len(d) >= 3 and d["fc"].astype(float).std(ddof=0) > 0:
        y = d["excess"].astype(float).values
        x = d["fc"].astype(float).values
        X = np.column_stack([np.ones_like(x), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        u = y - X @ beta
        groups = d["day"].values
        uniq = np.unique(groups)
        G = len(uniq)
        N, K = X.shape
        if G >= 2 and N > K:
            meat = np.zeros((K, K))
            for g in uniq:
                m = groups == g
                s = X[m].T @ u[m]
                meat += np.outer(s, s)
            V = XtX_inv @ meat @ XtX_inv * (G / (G - 1.0)) * ((N - 1.0) / (N - K))
            se = np.sqrt(V[1, 1]) if V[1, 1] > 0 else np.nan
            slope = float(beta[1])
            tval = float(beta[1] / se) if np.isfinite(se) and se > 0 else None
        else:
            slope = float(beta[1])

    main = {"name": main_name, "value": slope,
            "statistic": ({"name": "slope t, clustered by day", "value": tval} if tval is not None else None),
            "threshold": threshold}

    if n_cases_neg < 30 or n_days_neg < 20:
        status = "not observable"
        decided = (f"Minimum not reached: {n_cases_neg} grid cases with forecast < 0 (need 30) on "
                   f"{n_days_neg} distinct days (need 20).")
    elif tval is None:
        status = "inconclusive"
        decided = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tval >= 2:
        if sc_pass:
            status = "confirmed"
            decided = "The slope is positive with t >= 2 and the mean excess return where forecast <= -10 is below 0."
        else:
            status = "inconclusive"
            decided = "The slope is positive with t >= 2 but the supporting check fails, which the plan calls inconclusive."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        decided = "The slope is negative with t <= -2: closes nearer the bottom are followed by higher excess returns."
    else:
        status = "inconclusive"
        decided = "The slope's t lies between -2 and 2, which the plan calls inconclusive."

    return {
        "status": status,
        "situation_check": {"agreement": (float(agreement) if agreement is not None else None), "passed": True},
        "main_measure": main,
        "supporting_check": supporting,
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
