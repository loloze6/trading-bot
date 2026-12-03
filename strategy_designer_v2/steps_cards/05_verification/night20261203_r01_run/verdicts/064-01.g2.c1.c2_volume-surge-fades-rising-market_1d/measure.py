import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "vol_jump"
    H = 5

    def _raw_component(df):
        col = "debug_info.components.%s.last_history_value" % COMP
        if col in df.columns:
            return pd.to_numeric(df[col], errors="coerce")
        out = []
        if "debug_info.components" not in df.columns:
            return pd.Series(np.nan, index=df.index)
        for v in df["debug_info.components"]:
            val = np.nan
            d = v
            if isinstance(d, str):
                try:
                    d = json.loads(d)
                except Exception:
                    d = None
            if isinstance(d, dict):
                c = d.get(COMP)
                if isinstance(c, dict):
                    x = c.get("last_history_value")
                    try:
                        val = float(x) if x is not None else np.nan
                    except Exception:
                        val = np.nan
            out.append(val)
        return pd.Series(out, index=df.index, dtype=float)

    def _lower(s):
        return s.astype(str).str.strip().str.lower()

    # ---------- prepare ----------
    prepared = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            d = df.reset_index(drop=True).copy()
            d["_ts"] = pd.to_datetime(d["timestamp"], utc=True)
            d["_day"] = d["_ts"].dt.floor("D")
            d["_close"] = pd.to_numeric(d["close"], errors="coerce")
            d["_fc"] = pd.to_numeric(d["forecast"], errors="coerce")
            d["_alloc"] = pd.to_numeric(d["postRebalance_current_allocation"], errors="coerce")
            d["_raw"] = _raw_component(d)
            d["_inreg"] = (_lower(d["regime_trend"]) == "rising") & (_lower(d["regime_agitation"]) == "agitated")
            d["_r1"] = d["_close"].shift(-1) / d["_close"] - 1.0
            d["_fwd"] = d["_close"].shift(-H) / d["_close"] - 1.0
            d["_grid"] = (np.arange(len(d)) % H) == 0
            prepared.setdefault(coin, {})[w] = d

    # ---------- situation check ----------
    n_active = 0
    n_agree = 0
    for coin, wins in prepared.items():
        for w, d in wins.items():
            act = d["_fc"].notna() & (d["_fc"] != 0)
            exp_side = -np.sign(d["_raw"])
            ok = act & d["_raw"].notna() & (d["_raw"] != 0) & (np.sign(d["_fc"]) == exp_side)
            n_active += int(act.sum())
            n_agree += int(ok.sum())
    agreement = float(n_agree / n_active) if n_active > 0 else 0.0
    passed = bool(n_active > 0 and agreement >= 0.9)

    main_name = "slope of 5-bar excess return on forecast, rising agitated grid bars"
    thr = "confirm: slope > 0 with t >= 2 (and timing > 0); reject: slope < 0 with t <= -2"
    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": thr},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": "Fewer than 90% of active bars have a forecast whose sign is opposite to the raw 30/30 log volume ratio (short on a volume jump, long on a shrinkage), as the Fidelity requires.",
            "reading": "Situation check uses the sign of the raw vol_jump value (negated) against the forecast sign on bars with nonzero forecast; the regime is not part of it.",
        }

    # ---------- main measure ----------
    rows = []
    for coin, wins in prepared.items():
        g_all = []
        for w, d in wins.items():
            g_all.append(d.loc[d["_grid"], "_fwd"].dropna())
        allg = pd.concat(g_all) if g_all else pd.Series(dtype=float)
        if len(allg) == 0:
            continue
        mu5 = float(allg.mean())
        for w, d in wins.items():
            sel = d["_grid"] & d["_inreg"] & d["_fwd"].notna() & d["_fc"].notna()
            s = d.loc[sel]
            for _, r in s.iterrows():
                rows.append((r["_day"], float(r["_fc"]), float(r["_fwd"]) - mu5))
    n_cases = len(rows)
    days = sorted(set(r[0] for r in rows))
    n_days = len(days)

    slope = None
    tval = None
    if n_cases >= 3:
        x = np.array([r[1] for r in rows])
        y = np.array([r[2] for r in rows])
        gid = pd.factorize(pd.Series([r[0] for r in rows]))[0]
        X = np.column_stack([np.ones(n_cases), x])
        XtX = X.T @ X
        if np.linalg.matrix_rank(XtX) == 2:
            XtX_inv = np.linalg.inv(XtX)
            beta = XtX_inv @ X.T @ y
            e = y - X @ beta
            G = int(gid.max()) + 1
            S = np.zeros((G, 2))
            np.add.at(S, gid, X * e[:, None])
            meat = S.T @ S
            k = 2
            corr = (G / (G - 1.0)) * ((n_cases - 1.0) / (n_cases - k)) if G > 1 else np.nan
            V = corr * XtX_inv @ meat @ XtX_inv
            slope = float(beta[1])
            se = float(np.sqrt(V[1, 1])) if np.isfinite(V[1, 1]) and V[1, 1] > 0 else np.nan
            tval = float(slope / se) if np.isfinite(se) and se > 0 else None

    # ---------- supporting check: timing part ----------
    cd = []
    for coin, wins in prepared.items():
        r1 = pd.concat([d["_r1"].dropna() for d in wins.values()]) if wins else pd.Series(dtype=float)
        if len(r1) == 0:
            continue
        mu1 = float(r1.mean())
        for w, d in wins.items():
            sel = d["_inreg"] & d["_r1"].notna() & d["_alloc"].notna()
            s = d.loc[sel]
            for _, r in s.iterrows():
                g = float(r["_alloc"]) * float(r["_r1"])
                m = float(r["_alloc"]) * mu1
                cd.append((r["_day"], g, m))
    timing = None
    if cd:
        cdf = pd.DataFrame(cd, columns=["day", "gain", "mkt"])
        daily = cdf.groupby("day")[["gain", "mkt"]].mean()
        timing = float(daily["gain"].mean() - daily["mkt"].mean())
    timing_pass = None if timing is None else bool(timing > 0)

    counts = {"grid cases in the regime": n_cases, "distinct days": n_days}
    stat = {"name": "OLS t, day-clustered", "value": tval} if tval is not None else None
    mm = {"name": main_name, "value": slope, "statistic": stat, "threshold": thr}
    sc = {"name": "book's mean daily gain minus market-rise part, regime days", "value": timing, "passed": timing_pass}
    reading = ("Excess return uses the coin's mean 5-bar return on the non-overlapping grid of all its windows; slope is "
               "OLS with intercept of excess on the forecast column with CR1 day-clustered t; timing uses "
               "postRebalance_current_allocation times next close-to-close return on rising-agitated coin-days, averaged "
               "per day across coins; the plan's minimum counts are applied as 'not observable'.")

    if n_cases < 100 or n_days < 40:
        status = "not observable"
        dec = "Minimum not reached: the plan needs at least 100 grid cases in the regime over at least 40 distinct days."
    elif slope is None or tval is None:
        status = "inconclusive"
        dec = "The slope's t could not be computed, so neither the confirm nor the reject rule is met."
    elif slope > 0 and tval >= 2 and timing_pass:
        status = "confirmed"
        dec = "The slope is positive with t >= 2 and the timing part is above 0 (confirm rule)."
    elif slope < 0 and tval <= -2:
        status = "rejected"
        dec = "The slope is negative with t <= -2 (reject rule)."
    elif slope > 0 and tval >= 2:
        status = "inconclusive"
        dec = "A positive slope with t >= 2 but the timing part is not above 0 (inconclusive rule)."
    else:
        status = "inconclusive"
        dec = "The slope has |t| < 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": mm,
        "supporting_check": sc,
        "counts": counts,
        "decided_by": dec,
        "reading": reading,
    }
