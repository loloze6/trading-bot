def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H=14
    rows=[]; daily=[]
    for coin, ws in data["bars"].items():
        grid_means=[]
        cs={}
        for w, b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            r1=c.pct_change()
            r28=c/c.shift(28)-1
            er=(c-c.shift(28)).abs()/c.diff().abs().rolling(28).sum()
            vol28=r1.rolling(28).std()
            fwd=c.shift(-H)/c-1
            fwd1=c.shift(-1)/c-1
            d=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b)),"r28":r28,"er":er,"vol":vol28,
                            "fwd":fwd,"r1":r1,"fwd1":fwd1,"trend":b["regime_trend"],"agit":b["regime_agitation"],
                            "alloc":b["postRebalance_current_allocation"],"ts":pd.to_datetime(b["timestamp"])})
            g=d[d.pos%H==0]
            grid_means.append(g["fwd"].dropna())
            cs[w]=d
        m=pd.concat(grid_means).mean()
        for w,d in cs.items():
            d["ex"]=d["fwd"]-m
            daily.append(d)
    D=pd.concat(daily,ignore_index=True)
    G=D[(D.pos%H==0)].dropna(subset=["fwd","r28","er"]).copy()
    G["sig"]=G.r28*G.er
    G["reg"]=G.trend.astype(str)+" "+G.agit.astype(str)
    out={}
    def summ(df,by):
        a=df.groupby(by)["ex"].agg(["count","mean","std"])
        a["t"]=a["mean"]/(a["std"]/np.sqrt(a["count"]))
        return a.round(4)
    # sign of 28d move x regime
    G["dir"]=np.where(G.r28>0,"up","down")
    out["ex by trend,dir"]=summ(G,["trend","dir"])
    # slope of ex on signed signal (r28*er) per trend
    res={}
    for tr,df in G.groupby("trend"):
        if len(df)<30: continue
        for col in ["sig","r28","er"]:
            s=stats.linregress(df[col],df["ex"])
            res[(tr,col)]={"n":len(df),"slope":s.slope,"t":s.slope/s.stderr}
    out["slopes by trend"]=pd.DataFrame(res).T.round(4)
    # within ups: ER tercile by trend
    U=G[G.r28>0].copy()
    U["erq"]=U.groupby("trend")["er"].transform(lambda x: pd.qcut(x,3,labels=False,duplicates="drop"))
    out["up: ER tercile by trend"]=summ(U,["trend","erq"])
    Dn=G[G.r28<=0].copy()
    Dn["erq"]=Dn.groupby("trend")["er"].transform(lambda x: pd.qcut(x,3,labels=False,duplicates="drop"))
    out["down: ER tercile by trend"]=summ(Dn,["trend","erq"])
    # up in rising by agitation & r28 tercile
    R=U[U.trend=="rising"].copy()
    R["rq"]=pd.qcut(R.r28,3,labels=False)
    out["rising up: agit x r28 terc"]=summ(R,["agit","rq"])
    # daily: next-day after large 1d move, by trend
    DD=D.dropna(subset=["r1","fwd1","vol"]).copy()
    DD["z"]=DD.r1/DD.vol
    DD["zb"]=pd.cut(DD.z,[-99,-2,-1,1,2,99])
    a=DD.groupby(["trend","zb"])["fwd1"].agg(["count","mean","std"]); a["t"]=a["mean"]/(a["std"]/np.sqrt(a["count"]))
    out["next day after z move by trend"]=a.round(4)
    DD["wd"]=DD.ts.dt.weekday
    a=DD.groupby("wd")["fwd1"].agg(["count","mean","std"]); a["t"]=a["mean"]/(a["std"]/np.sqrt(a["count"]))
    out["next day by weekday"]=a.round(4)
    return out
