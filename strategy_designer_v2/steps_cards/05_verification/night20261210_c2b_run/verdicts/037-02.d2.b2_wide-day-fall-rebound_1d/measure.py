import json
import numpy as np
import pandas as pd


def measure(bars):
    COMP = "fall_x_width"
    HORIZON = 1
    MIN_CASES = 100
    MIN_DAYS = 60
    T_THR = 2.0

    def _to_day(ts):
        s = pd.Series(ts)
        if pd.api.types.is_numeric_dtype(s):
            v = s.astype(float)
            unit = "ms" if v.abs().max() > 1e11 else "s"
            dt = pd.to_datetime(v, unit=unit, utc=True)
        else:
            dt = pd.to_datetime(s, utc=True)
        return dt.dt.floor("D")

    def _parse_cell(cell):
        if cell is None:
            return np.nan
        if isinstance(cell, float) and np.isnan(cell):
            return np.nan
        d = cell
        if isinstance(d, str):
            try:
                d = json.loads(d)
            except Exception:
                return np.nan
        if not isinstance(d, dict):
            return np.nan
        c = d.get(COMP)
        if isinstance(c, dict):
            v = c.get("last_history_value", np.nan)
        else:
            v = d.get(COMP + ".last_history_value", np.nan)
        try:
            return float(v)
        except Exception:
            return np.nan

    def _raw_values(df):
        flat = "debug_info.components.%s.last_history_value" % COMP
        if flat in df.columns:
            raw = pd.to_numeric(df[flat], errors="coerce")
        elif "debug_info.components" in df.columns:
            raw = df["debug_info.components"].apply(_parse_cell).astype(float)
        else:
            raw = pd.Series(np.nan, index=df.index)
        # recomputation from prices where the component is not recorded
        close = df["close"].astype(float)
        high = df["high"].astype(float)
        low = df["low"].astype(float)
        pct = (close / close.shift(1) - 1.0) * 100.0
        fall = (-pct).clip(lower=0.0)
        rng = high - low
        mean_rng = rng.shift(1).rolling(20, min_periods=20).mean()
        rec = fall * rng / mean_rng.replace(0, np.nan)
        rec = rec.where(~(pct >= 0), 0.0)
        return raw.where(raw.notna(), rec)

    # ---------- collect ----------
    frames = []
    coin_means = {}
    for coin, wins in bars.items():
        all_rets = []
        coin_frames = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.reset_index(drop=True)
            close = df["close"].astype(float)
            nxt = close.shift(-HORIZON) / close - 1.0
            all_rets.append(nxt.dropna().values)
            f = pd.to_numeric(df["forecast"], errors="coerce")
            out = pd.DataFrame({
                "coin": coin,
                "window": w,
                "day": _to_day(df["timestamp"]).values,
                "forecast": f.values,
                "raw": _raw_values(df).values,
                "ret": nxt.values,
                "trend": df["regime_trend"].astype(str).str.lower().values if "regime_trend" in df.columns else "unknown",
                "agit": df["regime_agitation"].astype(str).str.lower().values if "regime_agitation" in df.columns else "unknown",
            })
            coin_frames.append(out)
        if all_rets:
            r = np.concatenate(all_rets)
            coin_means[coin] = float(np.mean(r)) if len(r) else np.nan
        for cf in coin_frames:
            cf["coin_mean"] = coin_means.get(coin, np.nan)
            frames.append(cf)

    if not frames:
        data = pd.DataFrame(columns=["coin", "window", "day", "forecast", "raw", "ret", "trend", "agit", "coin_mean"])
    else:
        data = pd.concat(frames, ignore_index=True)

    # ---------- situation check ----------
    active = data[data["forecast"].fillna(0) != 0]
    n_active = int(len(active))
    if n_active > 0:
        ok = (active["raw"] > 0) & (active["forecast"] > 0)
        agreement = float(ok.mean())
    else:
        agreement = float("nan")
    passed = bool(n_active > 0 and agreement >= 0.90)

    main_name = "slope of next-day excess return on forecast (day-clustered)"
    main_thr = "slope t >= 2 confirms (with positive weighted mean); slope t <= -2 rejects"
    sup_name = "forecast-weighted mean next-day excess return"
    reading = ("Situation = raw component > 0 (a down day) with forecast > 0; case bars = forecast > 0 with "
               "regime_trend 'falling' and regime_agitation 'agitated' and a next-day close in the same window; "
               "excess = next-day return minus the coin's mean 1-day return over all its windows; slope t uses "
               "CR1 day-clustered OLS SEs, and the weighted mean's t uses day-summed weighted deviations with a G/(G-1) correction; "
               "the plan's 'fewer cases -> inconclusive' is reported as 'not observable' per the workflow.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": None if np.isnan(agreement) else agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": None,
            "counts": {"active bars": n_active},
            "decided_by": ("Fewer than 90% of the bars with a non-zero forecast are long bars on a down day "
                           "(raw fall-times-width value > 0), so the config does not do what the Fidelity's situation says."
                           if n_active > 0 else "No bar has a non-zero forecast, so the config never takes the plan's situation."),
            "reading": reading,
        }

    # ---------- cases ----------
    cases = data[(data["forecast"] > 0) & (data["trend"] == "falling") & (data["agit"] == "agitated")].copy()
    cases = cases[cases["ret"].notna() & cases["coin_mean"].notna() & cases["forecast"].notna()]
    cases["x"] = cases["ret"] - cases["coin_mean"]
    n_cases = int(len(cases))
    n_days = int(cases["day"].nunique()) if n_cases else 0
    counts = {"case bars": n_cases, "distinct days": n_days}

    if n_cases < MIN_CASES or n_days < MIN_DAYS:
        return {
            "status": "not observable",
            "situation_check": {"agreement": agreement, "passed": True},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": main_thr},
            "supporting_check": {"name": sup_name, "value": None, "passed": None},
            "counts": counts,
            "decided_by": "The plan's minimum of 100 case bars on at least 60 distinct days is not reached (%d bars, %d days)." % (n_cases, n_days),
            "reading": reading,
        }

    f = cases["forecast"].values.astype(float)
    y = cases["x"].values.astype(float)
    groups = cases["day"].values
    N = len(y)

    # slope with day-clustered SE
    X = np.column_stack([np.ones(N), f])
    XtX_inv = np.linalg.pinv(X.T @ X)
    beta = XtX_inv @ X.T @ y
    u = y - X @ beta
    codes, uniq = pd.factorize(groups)
    G = len(uniq)
    K = X.shape[1]
    S = np.zeros((G, K))
    np.add.at(S, codes, X * u[:, None])
    meat = S.T @ S
    corr = (G / (G - 1.0)) * ((N - 1.0) / (N - K)) if G > 1 and N > K else 1.0
    V = corr * XtX_inv @ meat @ XtX_inv
    se_b = float(np.sqrt(max(V[1, 1], 0.0)))
    slope = float(beta[1])
    t_slope = float(slope / se_b) if se_b > 0 else float("nan")

    # forecast-weighted mean excess return and its day-clustered t
    sw = float(np.sum(f))
    wm = float(np.sum(f * y) / sw) if sw > 0 else float("nan")
    dev = f * (y - wm)
    dsum = np.zeros(G)
    np.add.at(dsum, codes, dev)
    se_wm = float(np.sqrt(np.sum(dsum ** 2) * (G / (G - 1.0))) / sw) if (sw > 0 and G > 1) else float("nan")
    t_wm = float(wm / se_wm) if se_wm and se_wm > 0 else float("nan")

    sup_pass = bool(np.isfinite(wm) and wm > 0)

    if np.isfinite(t_slope) and t_slope >= T_THR and sup_pass:
        status = "confirmed"
        decided = "Confirm rule met: the slope's t is %.2f (>= 2) and the forecast-weighted mean excess return is positive." % t_slope
    elif (np.isfinite(t_slope) and t_slope <= -T_THR) or (np.isfinite(t_wm) and t_wm <= -T_THR):
        status = "rejected"
        if np.isfinite(t_slope) and t_slope <= -T_THR:
            decided = "Reject rule met: the slope's t is %.2f (<= -2)." % t_slope
        else:
            decided = "Reject rule met: the forecast-weighted mean excess return has a t of %.2f (<= -2)." % t_wm
    else:
        status = "inconclusive"
        if np.isfinite(t_slope) and t_slope >= T_THR:
            decided = ("Inconclusive rule met: a confirming slope (t %.2f) with a weighted mean excess return of 0 or below "
                       "whose t (%.2f) is above -2." % (t_slope, t_wm))
        else:
            decided = "Inconclusive rule met: the slope's t (%.2f) is between -2 and 2 and the weighted mean's t is above -2." % t_slope

    return {
        "status": status,
        "situation_check": {"agreement": agreement, "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": {"name": "day-clustered OLS slope t", "value": t_slope},
            "threshold": main_thr,
        },
        "supporting_check": {"name": sup_name, "value": wm, "passed": sup_pass,
                             "t": t_wm} if False else {"name": sup_name, "value": wm, "passed": sup_pass},
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
