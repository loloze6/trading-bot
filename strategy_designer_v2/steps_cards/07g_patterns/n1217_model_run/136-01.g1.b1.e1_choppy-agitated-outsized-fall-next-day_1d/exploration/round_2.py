def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"]; r=c.pct_change()
            sd=r.rolling(20,min_periods=15).std()
            ts=pd.to_datetime(b["timestamp"])
            d=pd.DataFrame({"coin":coin,"w":w,"r":r,"z":r/sd,
                "n1":c.shift(-1)/c-1,"n2":c.shift(-2)/c-1,
                "r5":c/c.shift(5)-1,
                "reg":b["regime_trend"].astype(str)+" "+b["regime_agitation"].astype(str),
                "tr":b["regime_trend"].astype(str),
                "wd":ts.dt.weekday,"yr":ts.dt.year,"dkey":ts.dt.floor("D"),
                "pos":np.arange(len(b))})
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    for k in ["n1","n2"]:
        D["u"+k[1]]=D[k]-D["coin"].map(D.groupby("coin")[k].mean())
    def cl(g,col):
        x=g[[col,"dkey"]].dropna()
        if len(x)<5: return pd.Series({"n":len(x),"days":0,"mean%":np.nan,"t":np.nan})
        m=x[col].mean(); s=(x[col]-m).groupby(x["dkey"]).sum(); G=len(s)
        se=np.sqrt((s**2).sum()*G/(G-1))/len(x)
        return pd.Series({"n":len(x),"days":G,"mean%":m*100,"t":m/se})
    out={}
    ca=D[D.reg=="choppy agitated"]
    out["CA z<-1 by window"]=ca[ca.z<-1].groupby("w").apply(lambda g:cl(g,"u1")).round(2)
    out["CA z<-1 by coin"]=ca[ca.z<-1].groupby("coin").apply(lambda g:cl(g,"u1")).round(2)
    out["CA z<-1 by year"]=ca[ca.z<-1].groupby("yr").apply(lambda g:cl(g,"u1")).round(2)
    f=ca[ca.z<0].dropna(subset=["z","u1"])
    sl=stats.linregress(-f.z,f.u1); out["CA falls slope u1 on -z"]=f"slope {sl.slope*100:.3f}%/sd t {sl.slope/sl.stderr:.2f} n {len(f)}"
    f2=f[f.z<-1]; sl2=stats.linregress(-f2.z,f2.u1); out["CA z<-1 slope"]=f"slope {sl2.slope*100:.3f}%/sd t {sl2.slope/sl2.stderr:.2f} n {len(f2)}"
    out["choppy z<-1 calm vs agit, clustered, 1d"]=D[(D.tr=="choppy")&(D.z<-1)].groupby("reg").apply(lambda g:cl(g,"u1")).round(2)
    g2=D[D.pos%2==0]
    out["z<-1 2d grid by regime"]=g2[g2.z<-1].groupby("reg").apply(lambda g:cl(g,"u2")).round(2)
    # up-day fade in falling
    fa=D[(D.tr=="falling")&(D.z>1.5)]
    out["falling z>1.5 by regime clustered"]=fa.groupby("reg").apply(lambda g:cl(g,"u1")).round(2)
    out["falling z>1.5 by year"]=fa.groupby("yr").apply(lambda g:cl(g,"u1")).round(2)
    fz=D[(D.tr=="falling")&(D.z>0)].dropna(subset=["z","u1"]); s3=stats.linregress(fz.z,fz.u1)
    out["falling up-days slope"]=f"slope {s3.slope*100:.3f}%/sd t {s3.slope/s3.stderr:.2f} n {len(fz)}"
    out["friday by year"]=D[D.wd==4].groupby("yr").apply(lambda g:cl(g,"u1")).round(2)
    out["friday clustered all"]=cl(D[D.wd==4],"u1").round(3)
    # book: largest gains/losses days by regime
    dd=[]
    for coin,ws in data["days"].items():
        for w,t in ws.items():
            t=t.copy(); t["coin"]=coin; dd.append(t)
    DD=pd.concat(dd); br=DD["book_return"].dropna()
    out["book return quantiles%"]=(br.quantile([0.01,0.05,0.5,0.95,0.99])*100).round(3)
    tr=[]
    for coin,ws in data["trades"].items():
        for w,t in ws.items():
            if len(t): tt=t.copy(); tt["coin"]=coin; tr.append(tt)
    T=pd.concat(tr)
    out["trades"]=pd.Series({"n":len(T),"mean net%":T.net_profit_loss_percent.mean(),"med net%":T.net_profit_loss_percent.median(),
        "win":(T.net_profit_loss_percent>0).mean(),"mean days":T.duration_minutes.mean()/1440}).round(3)
    T["fb"]=pd.qcut(T.entry_forecast,4,duplicates="drop")
    out["trades by entry forecast"]=T.groupby("fb")["net_profit_loss_percent"].agg(["count","mean","median"]).round(3)
    return out
