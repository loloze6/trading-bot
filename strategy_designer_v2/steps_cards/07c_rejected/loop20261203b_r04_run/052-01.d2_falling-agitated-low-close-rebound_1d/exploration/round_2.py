import numpy as np, pandas as pd

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            allr.append(c[1:]/c[:-1]-1)
        drift1 = np.nanmean(np.concatenate(allr))
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; h = b["high"].values; l = b["low"].values
            n = len(b)
            r = np.full(n, np.nan); r[1:] = c[1:]/c[:-1]-1
            vol = pd.Series(r).rolling(30, min_periods=15).std().shift(1).values
            f1 = np.full(n, np.nan); f1[:-1] = c[1:]/c[:-1]-1
            rng = h - l
            loc = np.where(rng > 0, (h-c)/rng, np.nan)
            ts = pd.to_datetime(b["timestamp"])
            for i in range(n):
                rows.append(dict(coin=coin, win=w, day=ts.iloc[i].normalize(), year=ts.iloc[i].year,
                                 ret1=r[i], vol=vol[i], loc=loc[i], rng=rng[i]/c[i],
                                 ex1=f1[i]-drift1,
                                 fa=(b["regime_trend"].iloc[i]=="falling") and (b["regime_agitation"].iloc[i]=="agitated")))
    d = pd.DataFrame(rows)
    dn = d[d.fa & (d.ret1 < 0) & d.ex1.notna() & d.vol.notna()].copy()
    dn["zfall"] = -dn.ret1/dn.vol
    dn["zrng"] = dn.rng/dn.vol
    dn["fallabs"] = -dn.ret1

    def cl_slope(df, x):
        X = np.column_stack([np.ones(len(df)), df[x].values]); y = df.ex1.values
        XtX = np.linalg.inv(X.T@X); beta = XtX@X.T@y; e = y - X@beta
        meat = np.zeros((2,2))
        for _, idx in df.groupby("day").indices.items():
            s = X[idx].T@e[idx]; meat += np.outer(s, s)
        G = df.day.nunique(); N = len(df)
        V = XtX@meat@XtX * G/(G-1)*(N-1)/(N-2)
        return beta[1], beta[1]/np.sqrt(V[1,1])
    res = {}
    for x in ("zfall","fallabs","zrng","loc"):
        b_, t_ = cl_slope(dn, x); res[x] = dict(slope=b_, t_clustered=t_, n=len(dn), days=dn.day.nunique())
    out = {"slopes": pd.DataFrame(res).T}
    def summ(g):
        x = g.ex1
        return pd.Series(dict(n=len(x), mean_pct=100*x.mean(), t=x.mean()/(x.std(ddof=1)/np.sqrt(len(x))), hit=(x>0).mean()))
    dn["zq"] = pd.qcut(dn.zfall, 4, labels=["small","q2","q3","big"])
    out["by_zfall_q"] = dn.groupby("zq").apply(summ)
    dn["big"] = dn.zq.isin(["q3","big"])
    out["bigfall_by_coin"] = dn[dn.big].groupby("coin").apply(summ)
    out["bigfall_by_year"] = dn[dn.big].groupby("year").apply(summ)
    out["smallfall_by_year"] = dn[~dn.big].groupby("year").apply(summ)
    # loc within big falls
    bb = dn[dn.big].copy()
    bb["lh"] = np.where(bb["loc"]>=0.5, "lowerHalf", "upperHalf")
    out["bigfall_by_loc_half"] = bb.groupby("lh").apply(summ)
    # partial slopes: zfall and loc together
    X = np.column_stack([np.ones(len(dn)), dn.zfall, dn["loc"]]); y = dn.ex1.values
    beta = np.linalg.lstsq(X, y, rcond=None)[0]
    out["joint_beta_zfall_loc"] = f"{beta[1]:.5f}, {beta[2]:.5f}"
    return out
