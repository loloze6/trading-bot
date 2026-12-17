def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            m = b["market_return"].astype(float)
            gap = np.log1p(r) - np.log1p(m)
            scale = gap.abs().shift(1).rolling(60, min_periods=20).mean()
            mscale = m.abs().shift(1).rolling(60, min_periods=20).mean()
            df = pd.DataFrame({
                "coin": coin, "win": w, "wnum": int(w[1:]),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "z": gap / scale, "mz": m / mscale, "mret": m, "r": r,
                "fc": b["forecast"].astype(float),
                "trend": b["regime_trend"], "agit": b["regime_agitation"], "pos": np.arange(len(b))})
            for h in [1, 2, 3]:
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    for h in [1, 2, 3]:
        mu = d.groupby("coin")[f"f{h}"].mean()
        d[f"x{h}"] = d[f"f{h}"] - d["coin"].map(mu)
    d["lag"] = -d["z"]

    def clus(g, col="x1", wcol=None):
        g = g.dropna(subset=[col, "lag"])
        if len(g) < 10:
            return pd.Series({"n": len(g)})
        wts = g[wcol] if wcol else pd.Series(1.0, index=g.index)
        mean = (wts * g[col]).sum() / wts.sum()
        ds = (wts * (g[col] - mean)).groupby(g["day"]).sum()
        D = len(ds)
        se = np.sqrt(D / (D - 1) * (ds ** 2).sum()) / wts.sum()
        rho = stats.spearmanr(g["lag"], g[col]).correlation
        return pd.Series({"n": len(g), "days": D, "mean_bps": mean * 1e4, "t_day": mean / se, "rho": rho})

    out = {}
    ris = d[(d.trend == "rising") & (d.z < 0)].copy()
    ris["mktday"] = np.where(ris.mret > 0, "mkt_up", "mkt_down")
    ris["half"] = np.where(ris.wnum <= 12, "w1-w12", "w13-w18")
    out["rising_lag_mktday_clustered"] = ris.groupby("mktday").apply(clus)
    out["rising_lag_mktday_fcweighted"] = ris[ris.fc > 0].groupby("mktday").apply(lambda g: clus(g, "x1", "fc"))
    out["rising_lag_mktday_by_half"] = ris.groupby(["mktday", "half"]).apply(clus)
    out["rising_lag_mktday_by_agit"] = ris.groupby(["mktday", "agit"]).apply(clus)
    md = ris[ris.mktday == "mkt_down"].copy()
    md["lagb"] = pd.cut(md.lag, [0, 0.5, 1, 2, 100])
    out["mktdown_by_lagbucket"] = md.groupby("lagb").apply(clus)
    md["mktb"] = pd.cut(-md.mz, [0, 0.5, 1, 2, 100])
    out["mktdown_by_marketfallsize"] = md.groupby("mktb").apply(clus)
    out["mktdown_by_coin"] = md.groupby("coin").apply(clus)
    hz = {}
    for h in [1, 2, 3]:
        g = md[md.pos % h == 0]
        hz[f"mktdown_h{h}"] = clus(g, f"x{h}")
        g2 = ris[(ris.mktday == "mkt_up") & (ris.pos % h == 0)]
        hz[f"mktup_h{h}"] = clus(g2, f"x{h}")
    out["mktday_by_horizon"] = pd.DataFrame(hz).T
    allreg = d[d.z < 0].copy()
    allreg["mktday"] = np.where(allreg.mret > 0, "mkt_up", "mkt_down")
    out["all_trends_lag_mktday"] = allreg.groupby(["trend", "mktday"]).apply(clus)
    return out
