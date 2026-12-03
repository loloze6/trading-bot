def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H=3
    rows=[]
    drift={}
    for coin,wins in data["bars"].items():
        allr=[]
        for w,b in wins.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"];h=b["high"];l=b["low"];o=b["open"];v=b["volume"]
            rng=(h-l)
            r20=rng.rolling(20).mean().shift(1)
            fwd=c.shift(-H)/c-1
            g=pd.Series(np.arange(len(b))%H==0)
            allr+=list(fwd[g&fwd.notna()])
            d=pd.DataFrame({
              "coin":coin,"win":w,"fwd":fwd,"grid":g,
              "ra":(b["regime_trend"]=="rising")&(b["regime_agitation"]=="agitated"),
              "ret1":(c/c.shift(1)-1)/(r20/c),
              "ret5":(c/c.shift(5)-1)/(r20/c),
              "ret10":(c/c.shift(10)-1)/(r20/c),
              "clv":(c-l)/rng.replace(0,np.nan),
              "ushadow":(h-np.maximum(o,c))/r20,
              "lshadow":(np.minimum(o,c)-l)/r20,
              "width":rng/r20,
              "vol":v/v.rolling(20).mean().shift(1),
              "dist_hi":(h.rolling(20).max()-c)/r20,
              "newhi":h>h.shift(1).rolling(20).max(),
              "fc":b["forecast"],
              "pos":b["postRebalance_current_allocation"],
              "wd":pd.to_datetime(b["timestamp"]).dt.weekday,
              "day":pd.to_datetime(b["timestamp"]).dt.floor("D")})
            rows.append(d)
        drift[coin]=np.mean(allr)
    D=pd.concat(rows,ignore_index=True)
    D["adj"]=D["fwd"]-D["coin"].map(drift)
    S=D[D.ra&D.grid&D.adj.notna()].copy()
    out={"n_ra_grid":len(S),"mean_adj_ra":S.adj.mean(),"t_ra":stats.ttest_1samp(S.adj,0).statistic,
         "n_by_coin":S.groupby("coin").adj.agg(["count","mean"]),
         "by_win":S.groupby("win").adj.agg(["count","mean"])}
    def q(col,k=5):
        s=S.dropna(subset=[col]).copy()
        s["q"]=pd.qcut(s[col].rank(method="first"),k,labels=False)
        t=s.groupby("q").agg(n=("adj","size"),lo=(col,"min"),hi=(col,"max"),m=("adj","mean"),sd=("adj","std"))
        t["t"]=t.m/(t.sd/np.sqrt(t.n))
        rho=stats.spearmanr(s[col],s.adj)
        t.loc["rho","m"]=rho.correlation;t.loc["rho","t"]=rho.pvalue
        return t
    for col in ["ret1","ret5","ret10","clv","ushadow","lshadow","width","vol","dist_hi"]:
        out["q_"+col]=q(col)
    out["newhi"]=S.groupby("newhi").adj.agg(["count","mean","std"])
    out["newhi_clv"]=S[S.newhi].assign(c3=lambda x:pd.qcut(x.clv.rank(method="first"),3,labels=False)).groupby("c3").adj.agg(["count","mean","std"])
    out["wd"]=S.groupby("wd").adj.agg(["count","mean","std"])
    out["short_pos"]=S.groupby(S.pos<0).adj.agg(["count","mean","std"])
    return out
