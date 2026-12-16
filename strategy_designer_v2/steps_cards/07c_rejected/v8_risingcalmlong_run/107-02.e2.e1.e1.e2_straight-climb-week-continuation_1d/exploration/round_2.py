def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [5, 10, 20]
    recs = []
    for coin, wins in bars.items():
        drift = {}
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[h] = np.mean(rs) if rs else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            r1 = c.pct_change()
            er = (c - c.shift(10)).abs() / c.diff().abs().rolling(10).sum()
            up20 = (r1 > 0).rolling(20).mean()
            ret10 = c / c.shift(10) - 1
            ret20 = c / c.shift(20) - 1
            ret60 = c / c.shift(60) - 1
            vol20 = r1.rolling(20).std()
            rc = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")
            n = len(df)
            for i in range(n):
                row = dict(coin=coin, win=w, pos=i, rc=bool(rc.iloc[i]), er=er.iloc[i], up20=up20.iloc[i],
                           ret10=ret10.iloc[i], ret20=ret20.iloc[i], ret60=ret60.iloc[i], vol20=vol20.iloc[i],
                           day=str(df["timestamp"].iloc[i])[:10])
                for h in H:
                    row[f"f{h}"] = (c.iloc[i + h] / c.iloc[i] - 1 - drift[h]) if i + h < n else np.nan
                recs.append(row)
    d = pd.DataFrame(recs)
    d = d[d.rc & d.er.notna() & d.ret20.notna() & d.vol20.notna()].copy()
    d["z20"] = d.ret20 / (d.vol20 * np.sqrt(20))
    d["z10"] = d.ret10 / (d.vol20 * np.sqrt(10))
    d["y"] = d.day.str[:4]
    out = {}

    def clustered_t(g, xcol, ycol):
        g = g.dropna(subset=[xcol, ycol])
        X = np.column_stack([np.ones(len(g)), g[xcol].values])
        yv = g[ycol].values
        b, *_ = np.linalg.lstsq(X, yv, rcond=None)
        e = yv - X @ b
        XtXi = np.linalg.inv(X.T @ X)
        meat = np.zeros((2, 2))
        for _, idx in g.groupby("day").indices.items():
            s = X[idx].T @ e[idx]
            meat += np.outer(s, s)
        V = XtXi @ meat @ XtXi
        return b[1] / np.sqrt(V[1, 1]), len(g), g.day.nunique()

    rows = []
    for h in H:
        g = d[(d.pos % h == 0) & d[f"f{h}"].notna()].copy()
        lim = g[f"f{h}"].quantile([0.02, 0.98])
        g["fw"] = g[f"f{h}"].clip(lim.iloc[0], lim.iloc[1])
        for sig in ["z20", "z10", "ret20", "ret60", "up20", "er"]:
            for lab, sub in [("all", g), ("noXRP", g[g.coin != "XRPUSD"]), ("no2017", g[g.y != "2017"])]:
                t, n, nd = clustered_t(sub, sig, "fw")
                rho = stats.spearmanr(sub[sig], sub[f"f{h}"], nan_policy="omit").correlation
                rows.append(dict(h=h, sig=sig, sample=lab, n=n, days=nd, t_wins_clust=t, spearman=rho))
    out["robust"] = pd.DataFrame(rows)

    g = d[(d.pos % 5 == 0) & d.f5.notna()].copy()
    g["q"] = pd.qcut(g.z20.rank(method="first"), 5, labels=False)
    out["z20_quint_f5"] = g.groupby("q").agg(z20=("z20", "mean"), up20=("up20", "mean"), f5_mean=("f5", "mean"),
                                             f5_med=("f5", "median"), share_pos=("f5", lambda s: (s > 0).mean()), n=("f5", "size"))
    g["t3"] = pd.qcut(g.z20.rank(method="first"), 3, labels=["lo", "mid", "hi"])
    out["z20_t3_by_coin"] = g.pivot_table(index="coin", columns="t3", values="f5", aggfunc="median")
    out["z20_t3_by_year"] = g.pivot_table(index="y", columns="t3", values="f5", aggfunc="median")
    # within z20 terciles, up20 split: steadiness at equal rise
    g["u"] = g.groupby("t3")["up20"].transform(lambda s: pd.qcut(s.rank(method="first"), 2, labels=False))
    out["up20_within_z20"] = g.pivot_table(index="t3", columns="u", values="f5", aggfunc=["mean", "median", "count"])
    return out
