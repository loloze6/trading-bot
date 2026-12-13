def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float); v=b["volume"].astype(float)
            r1=c.pct_change()
            vol=r1.rolling(20,min_periods=10).std()
            fa=((b["regime_trend"]=="falling")&(b["regime_agitation"]=="agitated")).astype(int)
            grp=(fa!=fa.shift()).cumsum()
            age=fa.groupby(grp).cumsum()
            d=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b)),
                "r1":r1,"z1":r1/vol,"r3":c/c.shift(3)-1,"r10":c/c.shift(10)-1,
                "vz":np.log(v/v.rolling(20,min_periods=10).median()),
                "volr":vol/r1.rolling(60,min_periods=30).std(),
                "upwick":(b["high"]-np.maximum(b["open"],c))/c,
                "dnwick":(np.minimum(b["open"],c)-b["low"])/c,
                "age":age,
                "f1":c.shift(-1)/c-1,"f3":c.shift(-3)/c-1,
                "wd":pd.to_datetime(b["timestamp"]).dt.weekday,
                "fa":fa.astype(bool),"alloc":b["postRebalance_current_allocation"]})
            rows.append(d)
    D=pd.concat(rows)
    drift3=D[D.pos%3==0].groupby("coin")["f3"].mean()
    drift1=D.groupby("coin")["f1"].mean()
    D["u3"]=D["f3"]-D.coin.map(drift3); D["u1"]=D["f1"]-D.coin.map(drift1)
    F=D[D.fa]
    G=F[F.pos%3==0].dropna(subset=["u3"])
    out={}
    out["fa_mean_u1_u3"]=pd.Series({"u1":F.u1.mean(),"t1":stats.ttest_1samp(F.u1.dropna(),0)[1],
        "u3grid":G.u3.mean(),"n3":len(G),"t3":G.u3.mean()/(G.u3.std()/np.sqrt(len(G)))}).round(4)
    def tab(var,y,df,q=5):
        x=df.dropna(subset=[var,y]).copy()
        x["b"]=pd.qcut(x[var],q,duplicates="drop")
        g=x.groupby("b")[y].agg(["count","mean","std"])
        g["t"]=g["mean"]/(g["std"]/np.sqrt(g["count"]))
        return g.round(4)
    for v in ["vz","volr","upwick","dnwick","age","r3","r10"]:
        out["u3_by_"+v]=tab(v,"u3",G)
    for v in ["z1","upwick","vz"]:
        out["u1_by_"+v]=tab(v,"u1",F)
    out["u1_by_wd"]=F.groupby("wd")["u1"].agg(["count","mean"]).round(4)
    # u1 after up days only, by size
    up=F[F.r1>0]
    out["u1_after_up_days_by_z1"]=tab("z1","u1",up,4)
    out["u3_after_up_grid_by_z1"]=tab("z1","u3",G[G.r1>0],3)
    # book: position held vs next return
    F2=F.dropna(subset=["f1"])
    out["book_short_days_u1"]=F2[F2.alloc<0].u1.agg(["count","mean"]).round(4)
    out["book_flat_days_u1"]=F2[F2.alloc>=0].u1.agg(["count","mean"]).round(4)
    return out
