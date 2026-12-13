def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        allret = []
        for w, b in wins.items():
            c = b["close"].values.astype(float)
            allret.append(c[1:]/c[:-1]-1)
        mu1 = np.nanmean(np.concatenate(allret))
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            h,l,c = [b[x].astype(float).values for x in ["high","low","close"]]
            n = len(b)
            prevc = np.r_[np.nan, c[:-1]]
            r0 = c/prevc-1
            rng = (h-l)/prevc
            mr = pd.Series(rng).shift(1).rolling(20, min_periods=20).mean().values
            sd20 = pd.Series(r0).shift(1).rolling(20, min_periods=20).std().values
            r5 = c/pd.Series(c).shift(5).values-1
            clv = (c-l)/(h-l)
            for i in range(n):
                if not (r0[i] < 0) or np.isnan(mr[i]): continue
                if not (b["regime_trend"].iloc[i]=="falling" and b["regime_agitation"].iloc[i]=="agitated"): continue
                d = dict(coin=coin, w=w, i=i, fall=-r0[i], ratio=rng[i]/mr[i], zfall=-r0[i]/sd20[i],
                         clv=clv[i], r5prior=r5[i], day=str(b["timestamp"].iloc[i])[:10])
                for H in [1,2,3,5]:
                    d[f"r{H}"] = c[i+H]/c[i]-1 - H*mu1 if i+H < n else np.nan
                rows.append(d)
    fa = pd.DataFrame(rows)
    out = {}
    def clslope(g, x, y):
        g = g[[x,y,"day"]].dropna()
        if len(g) < 8: return pd.Series({"n":len(g)})
        X = np.c_[np.ones(len(g)), g[x].values]; Y = g[y].values
        beta = np.linalg.lstsq(X, Y, rcond=None)[0]; e = Y - X@beta
        XtXi = np.linalg.inv(X.T@X)
        meat = np.zeros((2,2))
        for _, idx in g.groupby("day").indices.items():
            s = X[idx].T@e[idx]; meat += np.outer(s,s)
        V = XtXi@meat@XtXi
        return pd.Series({"n":len(g), "slope":beta[1], "t":beta[1]/np.sqrt(V[1,1]), "mean_y%":100*Y.mean(), "t_mean":Y.mean()/(Y.std(ddof=1)/np.sqrt(len(Y)))})
    res = {}
    for H in [1,2,3,5]:
        g = fa[fa.i % H == 0]
        for x in ["fall","zfall","ratio","clv","r5prior"]:
            res[(H,x)] = clslope(g, x, f"r{H}")
    out["slopes_by_H_and_measure"] = pd.DataFrame(res).T
    fa["zq"] = pd.qcut(fa.zfall, 3, labels=False)
    tab = {}
    for H in [1,2,3]:
        g = fa[fa.i % H == 0]
        for q, gg in g.groupby("zq"):
            x = gg[f"r{H}"].dropna()
            tab[(H,q)] = pd.Series({"n":len(x),"mean%":100*x.mean(),"t":x.mean()/(x.std()/np.sqrt(len(x)))})
    out["zfall_terciles_by_H"] = pd.DataFrame(tab).T
    top = fa[fa.zq==2]
    out["zfall_top_by_coin_r1"] = top.groupby("coin")["r1"].agg(["count","mean"])
    out["zfall_top_r1_by_width_half"] = top.groupby(top.ratio>top.ratio.median())["r1"].agg(["count","mean"])
    return out
