def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    H=[1,3,5,10,20]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            sma=c.rolling(20).mean()
            d=(c/sma-1)*100
            sd=d.rolling(60,min_periods=20).std()
            z=d/sd
            r20=c/c.shift(20)-1
            for i in range(len(b)):
                rec={"coin":coin,"w":w,"pos":i,"year":pd.Timestamp(b["timestamp"].iloc[i]).year,
                     "d":d.iloc[i],"z":z.iloc[i],"r20":r20.iloc[i],
                     "tr":b["regime_trend"].iloc[i],"ag":b["regime_agitation"].iloc[i],
                     "fc":b["forecast"].iloc[i]}
                for h in H:
                    rec[f"f{h}"]=c.iloc[i+h]/c.iloc[i]-1 if i+h<len(b) else np.nan
                rows.append(rec)
    df=pd.DataFrame(rows)
    out={}
    # drift per coin per h on grid
    for h in H:
        g=df[df.pos%h==0]
        dr=g.groupby("coin")[f"f{h}"].mean()
        df[f"x{h}"]=df[f"f{h}"]-df.coin.map(dr)
    rc=df[(df.tr=="rising")&(df.ag=="calm")&df.z.notna()].copy()
    out["n_rc_bars"]=len(rc)
    def tab(sub,key):
        res=[]
        for h in H:
            g=sub[sub.pos%h==0].dropna(subset=[f"x{h}"])
            for k,gg in g.groupby(key):
                x=gg[f"x{h}"]
                res.append({"h":h,key:k,"n":len(x),"mean%":x.mean()*100,"t":x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>2 else np.nan})
        return pd.DataFrame(res)
    rc["zq"]=pd.qcut(rc.z,5,labels=False)
    out["zq_edges"]=pd.Series(rc.groupby("zq").z.agg(["min","max"]).values.tolist()).astype(str)
    out["by_zq"]=tab(rc,"zq")
    # above vs below average
    rc["above"]=(rc.d>0).astype(int)
    out["by_above"]=tab(rc,"above")
    # all-regime comparison for 5d by zq
    al=df[df.z.notna()&df.tr.isin(["rising","falling","choppy"])].copy()
    al["zq"]=pd.qcut(al.z,5,labels=False)
    al["reg"]=al.tr+"_"+al.ag
    r=[]
    for (rg,q),gg in al[al.pos%5==0].dropna(subset=["x5"]).groupby(["reg","zq"]):
        x=gg.x5; r.append({"reg":rg,"zq":q,"n":len(x),"mean%":x.mean()*100,"t":x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>2 else np.nan})
    out["regime_zq_5d"]=pd.DataFrame(r)
    # correlation z vs x5/x10 in rc by coin
    r=[]
    for k,gg in rc.groupby("coin"):
        for h in [5,10]:
            g=gg[gg.pos%h==0].dropna(subset=[f"x{h}"])
            if len(g)>5:
                rho,p=stats.spearmanr(g.z,g[f"x{h}"]); r.append({"coin":k,"h":h,"n":len(g),"rho":rho,"p":p})
    out["coin_rho"]=pd.DataFrame(r)
    return out
