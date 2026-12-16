import numpy as np
import pandas as pd


def measure(bars):
    COMP = "debug_info.components.updown_vol.last_history_value"
    POS = "postRebalance_current_allocation"

    def recompute_lean(df):
        # 20-day log ratio of mean up-day volume to mean down-day volume, inside the window only
        c = df["close"].astype(float).values
        v = df["volume"].astype(float).values
        n = len(df)
        out = np.full(n, np.nan)
        ch = np.full(n, np.nan)
        ch[1:] = c[1:] - c[:-1]
        for i in range(20, n):
            d = ch[i - 19:i + 1]
            vv = v[i - 19:i + 1]
            up = vv[d > 0]
            dn = vv[d < 0]
            if len(up) > 0 and len(dn) > 0:
                mu, md = up.mean(), dn.mean()
                if mu > 0 and md > 0:
                    out[i] = np.log(mu / md)
        return out

    # ---------- 1. situation check ----------
    n_active = 0
    n_agree = 0
    frames = []
    for coin, wins in bars.items():
        coin_rets = []
        coin_frames = []
        for w, df in wins.items():
            if df is None or len(df) == 0:
                continue
            df = df.sort_values("timestamp").reset_index(drop=True)
            fc = pd.to_numeric(df["forecast"], errors="coerce")
            if COMP in df.columns:
                raw = pd.to_numeric(df[COMP], errors="coerce").values.astype(float)
            else:
                raw = np.full(len(df), np.nan)
            if np.isnan(raw).any():
                rc = recompute_lean(df)
                raw = np.where(np.isnan(raw), rc, raw)
            active = fc.notna().values & (fc.fillna(0).values != 0)
            situ_long = (raw > 0) & (fc.fillna(0).values > 0)
            n_active += int(active.sum())
            n_agree += int((active & situ_long).sum())

            close = df["close"].astype(float)
            nxt = close.shift(-1) / close - 1.0
            coin_rets.append(nxt.dropna().values)
            f = pd.DataFrame({
                "coin": coin,
                "day": pd.to_datetime(df["timestamp"], utc=True).dt.floor("D"),
                "ret": nxt.values,
                "pos": pd.to_numeric(df[POS], errors="coerce").values,
                "fc": fc.values,
                "in_regime": (df["regime_trend"].astype(str) == "rising").values
                             & (df["regime_agitation"].astype(str) == "calm").values,
            })
            coin_frames.append(f)
        if not coin_frames:
            continue
        allr = np.concatenate(coin_rets) if coin_rets else np.array([])
        mu = float(np.mean(allr)) if len(allr) else np.nan
        for f in coin_frames:
            f["adj"] = f["ret"] - mu
            frames.append(f)

    agreement = (n_agree / n_active) if n_active > 0 else None
    passed = agreement is not None and agreement >= 0.90

    main_name = "slope of drift-adjusted next-day return on position held, in-regime coin-days"
    threshold = "confirm if slope t >= 2 (with supporting difference > 0); reject if slope t <= -2"
    reading = ("Situation bars are those whose 20-day up/down log volume lean (recorded raw value, recomputed inside "
               "the window where missing) is above 0 with a positive forecast; the slope t uses an OLS with intercept "
               "and day-clustered (CR1) standard errors, so cases of one day are summed; the coin's mean daily return "
               "is over all its bars in all windows; the 200-day minimum is counted on distinct UTC days with an "
               "in-regime position above 0, and a shortfall gives 'not observable'.")

    if not passed:
        return {
            "status": "mismatch",
            "situation_check": {"agreement": agreement, "passed": False},
            "main_measure": {"name": main_name, "value": None, "statistic": None, "threshold": threshold},
            "supporting_check": None,
            "counts": {"distinct days with an in-regime position above 0": None},
            "decided_by": ("Fewer than 90 % of the bars with a non-zero forecast are long bars where the 20-day "
                           "up-day volume outweighs down-day volume (log lean > 0)"
                           if agreement is not None else "No active bars: the forecast is never non-zero."),
            "reading": reading,
        }

    # ---------- 2. criterion ----------
    data = pd.concat(frames, ignore_index=True) if frames else pd.DataFrame(
        columns=["coin", "day", "ret", "pos", "fc", "in_regime", "adj"])
    reg = data[data["in_regime"].astype(bool)].copy()

    n_days_pos = int(reg.loc[reg["pos"] > 0, "day"].nunique())

    s = reg.dropna(subset=["adj", "pos"])
    slope = None
    t = None
    if len(s) >= 3 and s["pos"].var() > 0:
        x = s["pos"].values.astype(float)
        y = s["adj"].values.astype(float)
        X = np.column_stack([np.ones_like(x), x])
        XtX_inv = np.linalg.inv(X.T @ X)
        beta = XtX_inv @ X.T @ y
        e = y - X @ beta
        days = s["day"].values
        codes, uniq = pd.factorize(days)
        G = len(uniq)
        k = X.shape[1]
        meat = np.zeros((k, k))
        sc = np.zeros((G, k))
        np.add.at(sc, codes, X * e[:, None])
        meat = sc.T @ sc
        N = len(y)
        corr = (G / (G - 1.0)) * ((N - 1.0) / (N - k)) if G > 1 and N > k else 1.0
        V = corr * XtX_inv @ meat @ XtX_inv
        se = float(np.sqrt(V[1, 1])) if V[1, 1] > 0 else np.nan
        slope = float(beta[1])
        t = float(slope / se) if se and np.isfinite(se) else None

    sa = reg.dropna(subset=["adj", "fc"])
    g1 = sa.loc[sa["fc"] > 0, "adj"]
    g0 = sa.loc[sa["fc"] == 0, "adj"]
    diff = float(g1.mean() - g0.mean()) if len(g1) > 0 and len(g0) > 0 else None
    sup_pass = (diff > 0) if diff is not None else None

    counts = {
        "distinct days with an in-regime position above 0": n_days_pos,
        "in-regime coin-days in the regression": int(len(s)),
        "distinct days in the regression": int(s["day"].nunique()) if len(s) else 0,
    }

    if n_days_pos < 200:
        status = "not observable"
        decided = f"Only {n_days_pos} distinct days with an in-regime position above 0, fewer than the plan's 200."
    elif t is None:
        status = "inconclusive"
        decided = "The slope t could not be computed on the in-regime coin-days."
    elif t >= 2 and sup_pass:
        status = "confirmed"
        decided = "Slope t >= 2 and the supporting difference is greater than 0 (confirm rule)."
    elif t <= -2:
        status = "rejected"
        decided = "Slope t <= -2 (reject rule)."
    elif t >= 2:
        status = "inconclusive"
        decided = "Slope t >= 2 but the supporting difference is not greater than 0 (inconclusive rule)."
    else:
        status = "inconclusive"
        decided = "Slope t lies between -2 and 2 (inconclusive rule)."

    return {
        "status": status,
        "situation_check": {"agreement": float(agreement), "passed": True},
        "main_measure": {
            "name": main_name,
            "value": slope,
            "statistic": {"name": "slope t, day-clustered", "value": t} if t is not None else None,
            "threshold": threshold,
        },
        "supporting_check": {
            "name": "mean drift-adjusted next-day return, forecast > 0 minus forecast = 0, in regime",
            "value": diff,
            "passed": bool(sup_pass) if sup_pass is not None else None,
        },
        "counts": counts,
        "decided_by": decided,
        "reading": reading,
    }
