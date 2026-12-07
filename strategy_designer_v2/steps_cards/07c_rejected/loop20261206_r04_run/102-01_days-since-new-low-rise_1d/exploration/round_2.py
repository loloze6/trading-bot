def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            lo = b["low"].astype(float).values; cl = b["close"].astype(float).values
            hi = b["high"].astype(float).values
            n = len(b)
            ds = np.full(n, np.nan); dist = np.full(n, np.nan); depth = np.full(n, np.nan)
            for i in range(29, n):
                seg = lo[i-29:i+1]
                j = int(np.argmin(seg[::-1]))
                ds[i] = j
                dist[i] = cl[i] / seg.min() - 1
                depth[i] = seg.min() / hi[i-29:i+1].max() - 1
            for h in (1, 2, 3, 5):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, i=i,
                        day=str(pd.Timestamp(b["timestamp"].iloc[i]).date()),
                        year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                        tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                        ds=ds[i], dist=dist[i], depth=depth[i],
                        fwd=cl[i+h]/cl[i]-1))
    df = pd.DataFrame(rows)
    df["ex"] = df["fwd"] - df.groupby(["coin","h"])["fwd"].transform("mean")
    fa = df[(df.tr=="falling")&(df.ag=="agitated")].dropna(subset=["ds"]).copy()
    fa["rec"] = 1.0/(1.0+fa.ds)   # recency: larger just after a fresh low
    out = {}
    res = []
    for h, g in fa.groupby("h"):
        s = stats.linregress(g.rec, g.ex)
        X = np.column_stack([np.ones(len(g)), g.rec, g.dist])
        beta, *_ = np.linalg.lstsq(X, g.ex.values, rcond=None)
        r = g.ex.values - X@beta; cov = r.var(ddof=3)*np.linalg.inv(X.T@X)
        near = g[g.ds<=5]; far = g[g.ds>5]
        wt = stats.ttest_ind(near.ex, far.ex, equal_var=False)
        res.append(dict(h=h, n=len(g), t_rec=s.slope/s.stderr, t_rec_joint=beta[1]/np.sqrt(cov[1,1]),
                        t_dist_joint=beta[2]/np.sqrt(cov[2,2]), n_near=len(near), ex_near=near.ex.mean(),
                        fwd_near=near.fwd.mean(), ex_far=far.ex.mean(), welch_t=wt.statistic))
    out["recency_by_h"] = pd.DataFrame(res)
    def tt(g):
        if len(g) < 8 or g.rec.std()==0: return pd.Series(dict(n=len(g), t=np.nan))
        s = stats.linregress(g.rec, g.ex); return pd.Series(dict(n=len(g), t=s.slope/s.stderr, near_ex=g[g.ds<=5].ex.mean(), far_ex=g[g.ds>5].ex.mean()))
    g1 = fa[fa.h==1]; g3 = fa[fa.h==3]
    out["h1_rec_by_coin"] = g1.groupby("coin").apply(tt)
    out["h1_rec_by_year"] = g1.groupby("year").apply(tt)
    out["h3_rec_by_coin"] = g3.groupby("coin").apply(tt)
    # day-clustered t of near-low excess, h=1 and h=3
    dc = []
    for h in (1,2,3,5):
        g = fa[(fa.h==h)&(fa.ds<=5)]
        d = g.groupby("day").ex.sum()
        dc.append(dict(h=h, cases=len(g), days=len(d), mean_ex=g.ex.mean(),
                       t_day=g.ex.mean()/(np.sqrt((d**2).sum())/len(g)) if len(g)>1 else np.nan))
    out["near_low_dayclustered"] = pd.DataFrame(dc)
    # depth of the fall into the low, near-low cases, h=3
    gn = fa[(fa.h==1)&(fa.ds<=5)].copy()
    gn["depthq"] = pd.qcut(gn.depth, 3, duplicates="drop")
    out["h1_near_by_depth"] = gn.groupby("depthq").agg(n=("ex","size"), ex=("ex","mean"))
    # outside regime, for comparison: h1 recency t
    oth = df[~((df.tr=="falling")&(df.ag=="agitated"))].dropna(subset=["ds"]).copy()
    oth["rec"] = 1.0/(1.0+oth.ds)
    o = []
    for h, g in oth.groupby("h"):
        s = stats.linregress(g.rec, g.ex); o.append(dict(h=h, n=len(g), t_rec=s.slope/s.stderr))
    out["outside_regime_recency"] = pd.DataFrame(o)
    return out
