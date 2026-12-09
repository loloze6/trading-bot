def explore(data):
    import pandas as pd, numpy as np
    out={}
    frames=[]
    for coin, ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            r1=c.pct_change()
            vol=r1.rolling(28).std()
            d=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b)),
                "z":r1/vol,"vol":vol,
                "trend":b["regime_trend"].astype(str),"agit":b["regime_agitation"].astype(str),
                "day":pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "wn":int(w[1:])})
            for H in [1,2,3]:
                d[f"f{H}"]=c.shift(-H)/c-1
            frames.append(d)
    D=pd.concat(frames,ignore_index=True)
    for H in [1,2,3]:
        g=D[D.pos%H==0]
        m=g.groupby("coin")[f"f{H}"].mean(); sd=g.groupby("coin")[f"f{H}"].std()
        D[f"x{H}"]=(D[f"f{H}"]-D.coin.map(m))/D.coin.map(sd)
    D["reg"]=D.trend+" "+D.agit
    D["drop"]=np.where(D.z<0,-D.z,np.nan)  # size of the fall in units of its own daily swing
    def clt(df,y,x):
        df=df.dropna(subset=[y,x])
        if len(df)<20: return {"n":len(df)}
        X=df[x]-df[x].mean(); b=(X*df[y]).sum()/(X**2).sum(); e=df[y]-df[y].mean()-b*X
        g=(X*e).groupby(df.day).sum(); se=np.sqrt((g**2).sum())/(X**2).sum()
        gm=df[y].groupby(df.day).sum()-df.groupby("day").size()*df[y].mean()
        sem=np.sqrt((gm**2).sum())/len(df)
        return {"n":len(df),"days":df.day.nunique(),"slope":b,"t_slope":b/se,"mean":df[y].mean(),"t_mean":df[y].mean()/sem}
    res={}
    for H in [1,2,3]:
        for rg in ["choppy calm","choppy agitated","falling calm","falling agitated","rising calm","rising agitated"]:
            G=D[(D.pos%H==0)&(D.reg==rg)&(D.z<0)]
            res[(rg,H)]=clt(G,f"x{H}","drop")
    out["after a down day: graded slope of excess on fall size, by regime"]=pd.DataFrame(res).T.round(4)
    res={}
    for rg in ["choppy","falling calm"]:
        for half,cond in [("w1-9",D.wn<=9),("w10-18",D.wn>9)]:
            sel=(D.trend==rg) if rg=="choppy" else (D.reg==rg)
            G=D[sel&cond&(D.z<0)&(D.pos%2==0)]
            res[(rg,half)]=clt(G,"x2","drop")
        for off in [0,1]:
            sel=(D.trend==rg) if rg=="choppy" else (D.reg==rg)
            G=D[sel&(D.z<0)&((D.pos-off)%2==0)]
            res[(rg,"off%d"%off)]=clt(G,"x2","drop")
    out["robustness H2"]=pd.DataFrame(res).T.round(4)
    G=D[(D.trend.isin(["choppy","falling"]))&(D.z<0)&(D.pos%2==0)]
    out["choppy+falling down H2 by coin"]=G.dropna(subset=["x2"]).groupby("coin")["x2"].agg(["count","mean"]).round(3)
    return out
