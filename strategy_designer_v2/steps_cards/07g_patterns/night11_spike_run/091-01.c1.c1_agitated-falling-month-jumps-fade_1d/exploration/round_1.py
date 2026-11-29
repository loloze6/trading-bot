def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].astype(float)
            r=c.pct_change()
            vol=r.rolling(30,min_periods=20).std()
            z=r/vol
            r30=c/c.shift(30)-1
            f3=c.shift(-3)/c-1
            f1=c.shift(-1)/c-1
            rng=(b["high"]-b["low"]).replace(0,np.nan)
            cl=(b["close"]-b["low"])/rng
            vz=np.log(b["volume"].replace(0,np.nan))
            vz=(vz-vz.rolling(30,min_periods=20).mean())/vz.rolling(30,min_periods=20).std()
            d=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b)),"r":r,"z":z,"r30":r30,
                "f3":f3,"f1":f1,"cl":cl,"vz":vz,"regime":b["regime"],
                "fc":b["forecast"],"alloc":b["postRebalance_current_allocation"],
                "wd":pd.to_datetime(b["timestamp"]).dt.weekday,
                "yr":pd.to_datetime(b["timestamp"]).dt.year})
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    drift=D[D.pos%3==0].groupby("coin")["f3"].mean()
    D["x3"]=D["f3"]-D["coin"].map(drift)
    G=D[(D.pos%3==0)].dropna(subset=["x3","z"])
    def summ(g):
        x=g["x3"]; n=len(x)
        return pd.Series({"n":n,"mean":x.mean(),"t":x.mean()/(x.std()/np.sqrt(n)) if n>2 else np.nan})
    out={}
    G["zb"]=pd.cut(G["z"],[-99,-2,-1,-0.3,0.3,1,2,99])
    out["x3 by regime x zbucket"]=G.groupby(["regime","zb"],observed=True).apply(summ)
    F=G[G.r30<0]
    out["r30<0: x3 by zbucket"]=F.groupby("zb",observed=True).apply(summ)
    U=G[(G.r>0)&(G.r30<0)].copy()
    U["clb"]=pd.cut(U["cl"],[-0.01,0.33,0.66,1.01])
    out["falling up days: x3 by close location"]=U.groupby("clb",observed=True).apply(summ)
    U["vb"]=pd.cut(U["vz"],[-99,-0.5,0.5,99])
    out["falling up days: x3 by volume z"]=U.groupby("vb",observed=True).apply(summ)
    Dn=G[(G.r<0)&(G.r30<0)].copy()
    Dn["clb"]=pd.cut(Dn["cl"],[-0.01,0.33,0.66,1.01])
    out["falling down days: x3 by close location"]=Dn.groupby("clb",observed=True).apply(summ)
    G["r30b"]=pd.cut(G["r30"],[-9,-0.3,-0.15,0,0.15,0.3,9])
    out["x3 by r30 bucket"]=G.groupby("r30b",observed=True).apply(summ)
    D1=D.dropna(subset=["f1"])
    out["f1 by weekday"]=D1.groupby("wd")["f1"].agg(["count","mean",lambda x:x.mean()/(x.std()/np.sqrt(len(x)))])
    out["x3 by year"]=G.groupby("yr").apply(summ)
    # correlation z with x3 in falling months
    ff=F.dropna(subset=["z","x3"])
    out["falling: spearman z vs x3"]=str(stats.spearmanr(ff.z,ff.x3))
    T=pd.concat([t.assign(coin=c) for c,ws in data["trades"].items() for t in ws.values()],ignore_index=True)
    T["fb"]=pd.qcut(T["entry_forecast"].abs(),3,duplicates="drop")
    out["trades by |entry forecast|"]=T.groupby("fb",observed=True)["net_profit_loss_percent"].agg(["count","mean","median"])
    out["trades by coin"]=T.groupby("coin")["net_profit_loss_percent"].agg(["count","mean"])
    return out
