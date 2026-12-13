def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            r1=c.pct_change()
            vol=r1.rolling(20,min_periods=10).std()
            d=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b)),
                "r1":r1,"z1":r1/vol,"r5":c/c.shift(5)-1,"r20":c/c.shift(20)-1,
                "hi20":c/c.rolling(20,min_periods=10).max()-1,
                "lo20":c/c.rolling(20,min_periods=10).min()-1,
                "rng":(b["high"]-b["low"])/c,
                "clv":(c-b["low"])/(b["high"]-b["low"]).replace(0,np.nan),
                "f1":c.shift(-1)/c-1,"f3":c.shift(-3)/c-1,"f5":c.shift(-5)/c-1,
                "wd":pd.to_datetime(b["timestamp"]).dt.weekday,
                "yr":pd.to_datetime(b["timestamp"]).dt.year,
                "fa":(b["regime_trend"]=="falling")&(b["regime_agitation"]=="agitated"),
                "alloc":b["postRebalance_current_allocation"]})
            rows.append(d)
    D=pd.concat(rows)
    drift3=D[D.pos%3==0].groupby("coin")["f3"].mean()
    drift1=D.groupby("coin")["f1"].mean()
    D["u3"]=D["f3"]-D.coin.map(drift3); D["u1"]=D["f1"]-D.coin.map(drift1)
    F=D[D.fa]
    G=F[F.pos%3==0].dropna(subset=["u3"])
    out={}
    out["n_fa_days"]=len(F); out["fa_by_coin"]=F.groupby("coin").size()
    def tab(var,q=5,df=G,y="u3"):
        x=df.dropna(subset=[var,y]).copy()
        x["b"]=pd.qcut(x[var],q,duplicates="drop")
        g=x.groupby("b")[y].agg(["count","mean","std"])
        g["t"]=g["mean"]/(g["std"]/np.sqrt(g["count"]))
        return g.round(4)
    for v in ["z1","r5","r20","hi20","lo20","rng","clv"]:
        out["u3_by_"+v]=tab(v)
    out["u1_by_z1_all_fa_days"]=tab("z1",df=F.dropna(subset=["u1"]),y="u1")
    sp={}
    for v in ["z1","r5","r20","hi20","lo20","rng","clv"]:
        x=G.dropna(subset=[v,"u3"]); r,p=stats.spearmanr(x[v],x["u3"]); sp[v]=(round(r,3),round(p,4),len(x))
    out["spearman_u3"]=pd.DataFrame(sp,index=["rho","p","n"]).T
    out["u3_by_weekday"]=G.groupby("wd")["u3"].agg(["count","mean"]).round(4)
    out["u3_by_year"]=G.groupby("yr")["u3"].agg(["count","mean"]).round(4)
    out["u3_by_coin"]=G.groupby("coin")["u3"].agg(["count","mean"]).round(4)
    out["u3_by_w"]=G.groupby("w")["u3"].agg(["count","mean"]).round(4)
    return out
