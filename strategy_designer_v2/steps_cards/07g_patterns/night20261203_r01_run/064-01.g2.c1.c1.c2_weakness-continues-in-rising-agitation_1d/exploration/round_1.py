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
            f=pd.DataFrame({"coin":coin,"w":w,"ts":pd.to_datetime(b["timestamp"])})
            f["fwd"]=c.shift(-H)/c-1
            f["r1"]=r1; f["r3"]=c/c.shift(3)-1; f["r10"]=c/c.shift(10)-1; f["r20"]=c/c.shift(20)-1
            f["r60"]=c/c.shift(60)-1
            f["volratio"]=np.log(v.rolling(30).sum()/v.shift(30).rolling(30).sum())
            f["vol7_30"]=np.log(v.rolling(7).mean()/v.rolling(30).mean())
            hi=c.rolling(20).max(); lo=c.rolling(20).min()
            f["rangepos20"]=(c-lo)/(hi-lo)
            f["fromhi60"]=c/c.rolling(60).max()-1
            sd10=r1.rolling(10).std(); sd60=r1.rolling(60).std()
            f["volrat"]=np.log(sd10/sd60)
            f["r10z"]=f["r10"]/(sd60*np.sqrt(10))
            f["upday_z"]=r1/sd60
            f["closepos"]=(c-b["low"])/(b["high"]-b["low"])
            f["streak"]=np.sign(r1).groupby((np.sign(r1)!=np.sign(r1).shift()).cumsum()).cumsum()
            f["wd"]=f["ts"].dt.weekday
            f["reg"]=b["regime_trend"]+" "+b["regime_agitation"]
            f["grid"]=(np.arange(len(b))%H==0)
            rows.append(f)
    d=pd.concat(rows,ignore_index=True)
    g=d[d.grid & d.fwd.notna()].copy()
    drift=g.groupby("coin")["fwd"].mean()
    g["ex"]=g["fwd"]-g["coin"].map(drift)
    out={}
    out["regime counts/mean ex"]=g.groupby("reg")["ex"].agg(["count","mean"])
    ra=g[g.reg=="rising agitated"].copy()
    out["ra n"]=len(ra)
    out["ra by coin"]=ra.groupby("coin")["ex"].agg(["count","mean"])
    feats=["r1","r3","r10","r20","r60","volratio","vol7_30","rangepos20","fromhi60","volrat","r10z","upday_z","closepos","streak"]
    res=[]
    for ft in feats:
        x=ra[[ft,"ex","ts"]].dropna()
        if len(x)<30: continue
        rho,p=stats.spearmanr(x[ft],x["ex"])
        q=pd.qcut(x[ft].rank(method="first"),5,labels=False)
        m=x.groupby(q)["ex"].mean()
        lo_=x[q==0]["ex"]; hi_=x[q==4]["ex"]
        t=stats.ttest_ind(hi_,lo_,equal_var=False).statistic
        res.append([ft,len(x),rho,p,m.iloc[0],m.iloc[1],m.iloc[2],m.iloc[3],m.iloc[4],t])
    out["ra features (q1..q5 mean ex, t q5-q1)"]=pd.DataFrame(res,columns=["f","n","rho","p","q1","q2","q3","q4","q5","t"]).round(4)
    # same features in rising calm for contrast
    rc=g[g.reg=="rising calm"]
    res=[]
    for ft in feats:
        x=rc[[ft,"ex"]].dropna()
        if len(x)<30: continue
        rho,p=stats.spearmanr(x[ft],x["ex"]); res.append([ft,len(x),rho,p])
    out["rising calm rho"]=pd.DataFrame(res,columns=["f","n","rho","p"]).round(4)
    out["ra weekday"]=ra.groupby("wd")["ex"].agg(["count","mean"])
    out["ra year"]=ra.groupby(ra.ts.dt.year)["ex"].agg(["count","mean"])
    # book days
    dd=[]
    for coin,ws in data["days"].items():
        for w,x in ws.items():
            x=x.copy(); x["coin"]=coin; x["w"]=w; dd.append(x)
    dd=pd.concat(dd)
    out["book ret stats"]=dd["book_return"].describe()
    return out
