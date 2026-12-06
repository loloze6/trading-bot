def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H=5
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].astype(float); v=b["volume"].astype(float)
            r1=c.pct_change()
            sd60=r1.rolling(60,min_periods=20).std()
            f=pd.DataFrame({"coin":coin,"w":w,"ts":pd.to_datetime(b["timestamp"])})
            f["fwd"]=c.shift(-H)/c-1
            f["r3"]=c/c.shift(3)-1
            f["r3z"]=f["r3"]/(sd60*np.sqrt(3))
            f["r10"]=c/c.shift(10)-1
            hi=c.rolling(20).max(); lo=c.rolling(20).min()
            f["rangepos20"]=(c-lo)/(hi-lo)
            f["fromhi20z"]=(c/hi-1)/(sd60*np.sqrt(20))
            f["volratio"]=np.log(v.rolling(30).sum()/v.shift(30).rolling(30).sum())
            f["v3_30"]=np.log(v.rolling(3).mean()/v.rolling(30).mean())
            f["reg"]=b["regime_trend"]+" "+b["regime_agitation"]
            f["pos"]=np.arange(len(b))
            f["usd"]=sd60*np.sqrt(H)
            rows.append(f)
    d=pd.concat(rows,ignore_index=True)
    d=d[d.fwd.notna()]
    out={}
    def prep(off):
        g=d[(d.pos%H)==off].copy()
        drift=g.groupby("coin")["fwd"].mean()
        g["ex"]=g["fwd"]-g["coin"].map(drift)
        return g
    feats=["r3","r3z","r10","rangepos20","fromhi20z","volratio","v3_30"]
    # robustness across grid offsets, RA only
    res=[]
    for off in range(H):
        g=prep(off); ra=g[g.reg=="rising agitated"]
        for ft in feats:
            x=ra[[ft,"ex"]].dropna()
            rho,p=stats.spearmanr(x[ft],x["ex"]); res.append([off,ft,len(x),round(rho,3)])
    r=pd.DataFrame(res,columns=["off","f","n","rho"])
    out["RA rho by grid offset"]=r.pivot(index="f",columns="off",values="rho")
    g=prep(0); ra=g[g.reg=="rising agitated"].copy()
    # short side: cases where feature on weak side; graded: deeper weakness -> lower ex?
    res=[]
    for ft,weak in [("r3",lambda s:s<0),("r3z",lambda s:s<0),("r10",lambda s:s<0),("rangepos20",lambda s:s<0.5),("fromhi20z",lambda s:s<s.median())]:
        x=ra[[ft,"ex","ts","usd"]].dropna(); x=x[weak(x[ft])]
        # short excess = -ex ; per-day clustered t
        x["sx"]=-x["ex"]
        dsum=x.groupby(x.ts.dt.floor("D"))["sx"].sum()
        nd=len(dsum); m=x["sx"].mean()
        dev=x.groupby(x.ts.dt.floor("D"))["sx"].apply(lambda s:(s-m).sum())
        se=np.sqrt((dev**2).sum())/len(x)
        rho,p=stats.spearmanr(x[ft],x["sx"])
        strength=(x["sx"]/x["usd"]).mean()
        res.append([ft,len(x),nd,m,m/se,strength,rho,p])
    out["RA weak side short excess"]=pd.DataFrame(res,columns=["f","n","days","mean_short_ex","t_day","strength","rho_feat_vs_shortex","p"]).round(4)
    # per coin and per year rho for r3 and rangepos20
    for ft in ["r3","rangepos20"]:
        x=ra[[ft,"ex","coin","ts"]].dropna()
        out[ft+" rho by coin"]=x.groupby("coin").apply(lambda s:pd.Series({"n":len(s),"rho":stats.spearmanr(s[ft],s["ex"])[0]})).round(3)
        out[ft+" rho by year"]=x.groupby(x.ts.dt.year).apply(lambda s:pd.Series({"n":len(s),"rho":stats.spearmanr(s[ft],s["ex"])[0] if len(s)>5 else np.nan})).round(3)
    # volume growth among weak-side cases (brief's theme on short side)
    x=ra[["r3","volratio","v3_30","ex"]].dropna()
    xw=x[x.r3<0]
    out["weak r3: volratio rho/n"]=pd.Series({"n":len(xw),"rho_volratio":stats.spearmanr(xw.volratio,xw.ex)[0],"p":stats.spearmanr(xw.volratio,xw.ex)[1],
        "rho_v3_30":stats.spearmanr(xw.v3_30,xw.ex)[0],"p2":stats.spearmanr(xw.v3_30,xw.ex)[1]}).round(4)
    # tested forecast: by forecast size bins in RA bars, fwd ex
    fc=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].astype(float)
            t=pd.DataFrame({"coin":coin,"fc":b["forecast"],"fwd":c.shift(-H)/c-1,"pos":np.arange(len(b)),"reg":b["regime_trend"]+" "+b["regime_agitation"]})
            fc.append(t)
    fc=pd.concat(fc); fc=fc[(fc.pos%H==0)&fc.fwd.notna()&(fc.reg=="rising agitated")]
    fc["ex"]=fc["fwd"]-fc["coin"].map(g.groupby("coin")["fwd"].mean())
    fc["bin"]=pd.cut(fc["fc"],[-21,-10,-5,-0.01,0.01,21])
    out["RA forecast bins ex"]=fc.groupby("bin")["ex"].agg(["count","mean"])
    return out
