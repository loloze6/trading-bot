def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            m = b["market_return"].astype(float)
            usual = m.abs().shift(1).rolling(30, min_periods=20).mean()
            z = m / usual
            own = c.pct_change()
            ownz = own / own.abs().shift(1).rolling(30, min_periods=20).mean()
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "ts": pd.to_datetime(b["timestamp"]), "m": m, "z": z,
                               "own": own, "ownz": ownz,
                               "trend": b["regime_trend"], "agit": b["regime_agitation"]})
            for h in (1, 2, 3, 5, 10):
                df[f"r{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    d["day"] = d["ts"].dt.floor("D")
    # coin drift over all windows, per h
    for h in (1, 2, 3, 5, 10):
        drift = d[d["pos"] % h == 0].groupby("coin")[f"r{h}"].mean()
        d[f"x{h}"] = d[f"r{h}"] - d["coin"].map(drift)
    def tday(s, sub, col):
        g = sub.groupby("day")[col].sum()
        n = sub[col].notna().sum()
        mean = sub[col].mean()
        dev = (sub[col] - mean).groupby(sub["day"]).sum()
        se = np.sqrt((dev**2).sum()) / n if n > 0 else np.nan
        return mean, mean / se if se else np.nan, n, sub["day"].nunique()
    out = {}
    fall = d[(d["z"] < 0)]
    # by horizon, non-overlapping, all regimes and agitated
    res = []
    for h in (1, 2, 3, 5, 10):
        for lab, sub in [("all", fall), ("agit", fall[fall.agit == "agitated"]), ("calm", fall[fall.agit == "calm"])]:
            s = sub[(sub["pos"] % h == 0) & sub[f"x{h}"].notna()]
            mn, t, n, nd = tday(None, s, f"x{h}")
            res.append({"h": h, "set": lab, "mean_x": mn, "t_day": t, "n": n, "days": nd})
    out["horizon_fall_days"] = pd.DataFrame(res)
    # depth buckets, h=1, all regimes
    s = d[d["z"].notna() & d["x1"].notna()].copy()
    s["zb"] = pd.cut(s["z"], [-np.inf, -2.5, -1.5, -0.75, 0, 0.75, 1.5, 2.5, np.inf])
    out["x1_by_marketz"] = s.groupby(["zb"], observed=True)["x1"].agg(["mean", "count", lambda v: v.mean()/v.std()*np.sqrt(len(v))])
    s["reg"] = s["trend"].astype(str) + "_" + s["agit"].astype(str)
    f = s[s["z"] < 0]
    out["fall_x1_by_regime"] = f.groupby("reg")["x1"].agg(["mean", "count", lambda v: v.mean()/v.std()*np.sqrt(len(v))])
    out["fall_x1_by_coin"] = f.groupby("coin")["x1"].agg(["mean", "count", lambda v: v.mean()/v.std()*np.sqrt(len(v))])
    f2 = f.copy(); f2["yr"] = f2["ts"].dt.year
    out["fall_x1_by_year"] = f2.groupby("yr")["x1"].agg(["mean", "count", lambda v: v.mean()/v.std()*np.sqrt(len(v))])
    # deep falls: coin's own fall vs market
    deep = s[s["z"] < -1.5].copy()
    deep["rel"] = pd.qcut(deep["own"] - deep["m"], 3, labels=["fell_more", "mid", "fell_less"])
    out["deep_fall_by_own_vs_mkt"] = deep.groupby("rel", observed=True)["x1"].agg(["mean", "count"])
    # correlations
    out["corr_x1_z_all"] = float(s[["x1", "z"]].corr().iloc[0, 1])
    out["corr_x1_ownz_all"] = float(s[["x1", "ownz"]].corr().iloc[0, 1])
    # rise days: market up continuation?
    out["corr_x1_z_by_agit"] = s.groupby("agit").apply(lambda g: g[["x1", "z"]].corr().iloc[0, 1])
    return out
