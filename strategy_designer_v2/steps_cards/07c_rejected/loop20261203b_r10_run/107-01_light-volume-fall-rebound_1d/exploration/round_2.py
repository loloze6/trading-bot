def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    coinmean = {}
    H = [1,2,3,5]
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c)-h, h):
                    rs.append(c[i+h]/c[i]-1)
            coinmean[(coin,h)] = np.mean(rs)
        sd5 = None
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; v = b["volume"]
            lr = np.log(c).diff()
            vol20 = lr.rolling(20).std()
            vr = np.log(v.rolling(3).mean()/v.rolling(20).mean())
            cc = (b["regime_trend"]=="choppy")&(b["regime_agitation"]=="calm")
            ts = pd.to_datetime(b["timestamp"])
            for h in H:
                fwd = c.shift(-h)/c-1
                for i in range(0, len(b)-h, h):
                    if not cc[i]: continue
                    d = dict(coin=coin, w=w, h=h, ret=fwd[i], ex=fwd[i]-coinmean[(coin,h)],
                             vr=vr[i], year=ts.iloc[i].year, day=ts.iloc[i].normalize(), sig=vol20[i])
                    for L in [2,3,5]:
                        d[f"r{L}"] = c[i]/c[i-L]-1 if i>=L else np.nan
                    rows.append(d)
    df = pd.DataFrame(rows).dropna(subset=["r3","ret","sig"])
    df["z3"] = df.r3/(df.sig*np.sqrt(3))
    df["z2"] = df.r2/(df.sig*np.sqrt(2))
    df["z5"] = df.r5/(df.sig*np.sqrt(5))
    def ols_cl(g, x):
        g = g.dropna(subset=[x,"ex"])
        X = np.c_[np.ones(len(g)), g[x].values]; y = g.ex.values
        if len(g) < 8: return (np.nan, np.nan, len(g))
        b = np.linalg.lstsq(X, y, rcond=None)[0]; e = y - X@b
        XtXi = np.linalg.inv(X.T@X)
        meat = np.zeros((2,2))
        for _, idx in g.reset_index(drop=True).groupby("day").groups.items():
            s = X[idx].T@e[idx]; meat += np.outer(s,s)
        V = XtXi@meat@XtXi
        return (b[1], b[1]/np.sqrt(V[1,1]), len(g))
    res = []
    for h in H:
        g = df[df.h==h]
        for x in ["z2","z3","z5","vr"]:
            s, t, n = ols_cl(g, x); res.append(dict(h=h, x=x, slope=s, t=t, n=n, sample="all cc"))
            gf = g[g.r3<0]
            s, t, n = ols_cl(gf, x); res.append(dict(h=h, x=x, slope=s, t=t, n=n, sample="cc fall"))
    out["clustered slopes"] = pd.DataFrame(res)
    g = df[df.h==2].copy()
    g["zq"] = pd.qcut(g.z3, 4, labels=["deep fall","fall","rise","big rise"])
    out["h2 by z3 quartile"] = g.groupby("zq").agg(n=("ex","size"), mean_ex=("ex","mean"), mean_ret=("ret","mean"), sd=("ex","std"))
    g3 = df[df.h==3].copy()
    g3["zq"] = pd.qcut(g3.z3, 4, labels=["deep fall","fall","rise","big rise"])
    out["h3 by z3 quartile"] = g3.groupby("zq").agg(n=("ex","size"), mean_ex=("ex","mean"), mean_ret=("ret","mean"))
    per = []
    for (coin), gg in df[df.h==2].groupby("coin"):
        s,t,n = ols_cl(gg,"z3"); per.append(dict(coin=coin, slope=s, t=t, n=n))
    out["h2 z3 slope by coin"] = pd.DataFrame(per)
    per = []
    for yr, gg in df[df.h==2].groupby("year"):
        s,t,n = ols_cl(gg,"z3"); per.append(dict(year=yr, slope=s, t=t, n=n))
    out["h2 z3 slope by year"] = pd.DataFrame(per)
    # falls only: light vs heavy at h2,h3 with depth
    gf = df[(df.h==2)&(df.r3<0)].copy()
    gf["vq"] = np.where(gf.vr<0,"light","heavy")
    out["h2 falls by vol sign"] = gf.groupby("vq").agg(n=("ex","size"), mean_ex=("ex","mean"), mean_z3=("z3","mean"))
    return out
