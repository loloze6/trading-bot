def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            lo = b["low"].astype(float); cl = b["close"].astype(float)
            n = len(b)
            ds = np.full(n, np.nan); dist = np.full(n, np.nan)
            for i in range(29, n):
                seg = lo.iloc[i-29:i+1].values
                j = int(np.argmin(seg[::-1]))  # days since lowest (most recent if tie)
                ds[i] = j
                dist[i] = cl.iloc[i] / seg.min() - 1
            r1 = cl.pct_change().values
            ret5d = cl.pct_change(5).values
            for h in (1, 3, 5, 10, 20):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, i=i,
                        year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                        tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                        ds=ds[i], dist=dist[i], past5=ret5d[i], r1=r1[i],
                        fwd=cl.iloc[i+h]/cl.iloc[i]-1))
    df = pd.DataFrame(rows)
    # coin mean over all windows per horizon
    df["ex"] = df["fwd"] - df.groupby(["coin","h"])["fwd"].transform("mean")
    fa = df[(df.tr=="falling")&(df.ag=="agitated")].dropna(subset=["ds"])
    out = {}
    # by horizon: slope t of excess on ds, and on dist, and both
    res = []
    for h, g in fa.groupby("h"):
        s1 = stats.linregress(g.ds, g.ex); s2 = stats.linregress(g.dist, g.ex)
        X = np.column_stack([np.ones(len(g)), g.ds, g.dist])
        beta, *_ = np.linalg.lstsq(X, g.ex.values, rcond=None)
        resid = g.ex.values - X@beta
        s2r = resid.var(ddof=3); cov = s2r*np.linalg.inv(X.T@X)
        res.append(dict(h=h, n=len(g), t_ds=s1.slope/s1.stderr, t_dist=s2.slope/s2.stderr,
                        t_ds_joint=beta[1]/np.sqrt(cov[1,1]), t_dist_joint=beta[2]/np.sqrt(cov[2,2]),
                        mean_ex=g.ex.mean(), mean_fwd=g.fwd.mean()))
    out["by_horizon"] = pd.DataFrame(res)
    g5 = fa[fa.h==5].copy()
    g5["dsb"] = pd.cut(g5.ds, [-1,0,2,5,10,19,29])
    out["h5_by_days_since"] = g5.groupby("dsb").agg(n=("ex","size"), ex=("ex","mean"), fwd=("fwd","mean"), dist=("dist","mean"), hit=("fwd", lambda x:(x>0).mean()))
    g20 = fa[fa.h==20].copy(); g20["dsb"] = pd.cut(g20.ds, [-1,0,2,5,10,19,29])
    out["h20_by_days_since"] = g20.groupby("dsb").agg(n=("ex","size"), ex=("ex","mean"), fwd=("fwd","mean"))
    g5["distq"] = pd.qcut(g5.dist, 5, duplicates="drop")
    out["h5_by_dist"] = g5.groupby("distq").agg(n=("ex","size"), ex=("ex","mean"), ds=("ds","mean"))
    def tt(g, col="ds"):
        if len(g) < 8: return pd.Series(dict(n=len(g), t=np.nan, ex=g.ex.mean()))
        s = stats.linregress(g[col], g.ex); return pd.Series(dict(n=len(g), t=s.slope/s.stderr, ex=g.ex.mean()))
    out["h5_t_by_coin"] = g5.groupby("coin").apply(tt)
    out["h5_t_by_year"] = g5.groupby("year").apply(tt)
    g1 = fa[fa.h==1].copy(); g1["dsb"] = pd.cut(g1.ds, [-1,0,1,2,5,10,19,29])
    out["h1_by_days_since"] = g1.groupby("dsb").agg(n=("ex","size"), ex=("ex","mean"), t=("ex", lambda x: x.mean()/(x.std()/np.sqrt(len(x)))))
    # fresh low (ds==0) day by its last-day size
    g5["fresh"] = g5.ds==0
    out["h5_fresh_by_past5"] = g5.groupby([g5.fresh, pd.qcut(g5.past5,3,duplicates="drop")]).agg(n=("ex","size"), ex=("ex","mean"))
    return out
