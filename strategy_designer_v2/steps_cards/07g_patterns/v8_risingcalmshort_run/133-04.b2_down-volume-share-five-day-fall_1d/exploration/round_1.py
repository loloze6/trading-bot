def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=5
    rows=[]
    coin_mean={}
    for coin,ws in data["bars"].items():
        allr=[]
        for w,b in ws.items():
            c=b["close"].values
            for i in range(0,len(c)-H,H):
                allr.append(c[i+H]/c[i]-1)
        coin_mean[coin]=np.mean(allr) if allr else np.nan
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]; v=b["volume"]
            r1=c.pct_change()
            dv=(v*(r1<0)).rolling(10).sum(); tv=v.rolling(10).sum()
            f=pd.DataFrame({
                "coin":coin,"win":w,
                "ret1":r1,"ret3":c/c.shift(3)-1,"ret10":c/c.shift(10)-1,"ret20":c/c.shift(20)-1,
                "dshare":dv/tv,
                "volrat":v/v.rolling(20).mean(),
                "clpos":(c-b["low"])/(b["high"]-b["low"]).replace(0,np.nan),
                "rng":(b["high"]-b["low"])/c,
                "vol20":r1.rolling(20).std(),
                "dist_hi":c/c.rolling(20).max()-1,
                "wd":pd.to_datetime(b["timestamp"]).dt.weekday,
                "rc":(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm"),
                "fc":b["forecast"],"pos":b["postRebalance_current_allocation"],
            })
            f["fwd"]=c.shift(-H)/c-1
            f["ex"]=f["fwd"]-coin_mean[coin]
            f["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            f["grid"]=(np.arange(len(b))%H==0)
            f["rv"]=f["vol20"]/f["vol20"].rolling(60,min_periods=20).median()
            rows.append(f)
    d=pd.concat(rows)
    g=d[d.grid&d.rc&d.fwd.notna()].copy()
    out={"n rising calm grid cases":len(g),"days":g.day.nunique(),
         "mean ex fwd5 rising calm":g.ex.mean(),"t":stats.ttest_1samp(g.ex,0).statistic}
    res=[]
    for col in ["ret1","ret3","ret10","ret20","dshare","volrat","clpos","rng","vol20","dist_hi","rv"]:
        x=g[[col,"ex"]].dropna()
        x["q"]=pd.qcut(x[col].rank(method="first"),5,labels=False)
        m=x.groupby("q").ex.agg(["mean","count"])
        rho,p=stats.spearmanr(x[col],x.ex)
        top=x[x.q==4].ex; bot=x[x.q==0].ex
        res.append({"feat":col,"rho":rho,"p":p,"q0":m["mean"].iloc[0],"q1":m["mean"].iloc[1],"q2":m["mean"].iloc[2],"q3":m["mean"].iloc[3],"q4":m["mean"].iloc[4],
                    "t q4-q0":stats.ttest_ind(top,bot,equal_var=False).statistic,"n":len(x)})
    out["features vs ex fwd5 (rising calm)"]=pd.DataFrame(res).set_index("feat").round(4)
    out["by weekday"]=g.groupby("wd").ex.agg(["mean","count",lambda s: s.mean()/s.std()*np.sqrt(len(s))]).round(4)
    out["by coin"]=g.groupby("coin").ex.agg(["mean","count"]).round(4)
    out["by window"]=g.groupby("win").ex.agg(["mean","count"]).round(4)
    # all bars, 1-day ahead in rising calm, by features: ret1 extremes
    g1=d[d.rc].copy(); g1["n1"]=g1.groupby(["coin","win"]).ret1.shift(-1)
    g1=g1.dropna(subset=["n1","ret1"])
    g1["q"]=pd.qcut(g1.ret1.rank(method="first"),5,labels=False)
    out["next-day ret by today's ret1 quintile (overlap-free daily)"]=g1.groupby("q").n1.agg(["mean","count"]).round(4)
    # book positions
    pz=d[d.rc]
    out["book: short days share"]=float((pz.pos<0).mean())
    return out
