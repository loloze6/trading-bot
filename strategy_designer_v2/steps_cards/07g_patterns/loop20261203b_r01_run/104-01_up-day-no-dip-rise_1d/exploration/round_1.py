def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    h=3
    rows=[]
    drift={}
    for coin,ws in data["bars"].items():
        allr=[]
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].values
            n=len(b)
            for i in range(0,n-h,h):
                allr.append(c[i+h]/c[i]-1)
        drift[coin]=np.mean(allr) if allr else np.nan
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            o,hi,lo,c,v=[b[k].astype(float) for k in ["open","high","low","close","volume"]]
            rng=hi-lo
            mr=rng.rolling(20,min_periods=10).mean()
            b["rngr"]=rng/mr
            b["cl"]=(c-lo)/rng.replace(0,np.nan)
            b["r1"]=c.pct_change()
            b["r1n"]=b["r1"]/(mr/c)
            b["r5"]=c/c.shift(5)-1
            b["r5n"]=b["r5"]/(mr/c)
            b["r10n"]=(c/c.shift(10)-1)/(mr/c)
            b["pos20"]=(c-lo.rolling(20,min_periods=10).min())/(hi.rolling(20,min_periods=10).max()-lo.rolling(20,min_periods=10).min())
            b["volr"]=v/v.rolling(20,min_periods=10).mean()
            b["lw"]=(np.minimum(o,c)-lo)/mr
            b["uw"]=(hi-np.maximum(o,c))/mr
            b["body"]=(c-o)/mr
            b["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            b["yr"]=pd.to_datetime(b["timestamp"]).dt.year
            b["fwd"]=c.shift(-h)/c-1
            b["pos"]=b["postRebalance_current_allocation"]
            ca=(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="agitated")
            g=b.iloc[list(range(0,len(b),h))]
            g=g[ca.iloc[g.index].values & g["fwd"].notna()]
            g=g.assign(coin=coin,win=w,ex=g["fwd"]-drift[coin])
            rows.append(g)
    d=pd.concat(rows)
    out={"n_cases":len(d),"mean_ex":d["ex"].mean(),"t_ex":stats.ttest_1samp(d["ex"],0).statistic,"mean_tot":d["fwd"].mean()}
    res=[]
    for f in ["rngr","cl","r1n","r5n","r10n","pos20","volr","lw","uw","body","pos"]:
        x=d[[f,"ex"]].dropna()
        q=x[f].rank(pct=True)
        lo_=x["ex"][q<=1/3];hi_=x["ex"][q>2/3];mid=x["ex"][(q>1/3)&(q<=2/3)]
        t=stats.ttest_ind(hi_,lo_,equal_var=False).statistic
        rho=stats.spearmanr(x[f],x["ex"]).correlation
        res.append([f,len(x),lo_.mean(),mid.mean(),hi_.mean(),t,rho])
    out["terciles"]=pd.DataFrame(res,columns=["feat","n","low","mid","high","t_hi_lo","rho"])
    out["weekday"]=d.groupby("wd")["ex"].agg(["count","mean",lambda s:s.mean()/s.std()*np.sqrt(len(s))])
    out["year"]=d.groupby("yr")["ex"].agg(["count","mean"])
    out["coin"]=d.groupby("coin")["ex"].agg(["count","mean"])
    # up vs down day
    d["up"]=d["r1"]>0
    out["updown"]=d.groupby("up")["ex"].agg(["count","mean","std"])
    return out
