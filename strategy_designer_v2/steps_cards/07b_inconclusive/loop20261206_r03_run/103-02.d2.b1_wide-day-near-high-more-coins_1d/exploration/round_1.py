def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    def prep(df):
        df = df.copy()
        df["ret"] = df["close"].pct_change()
        sd = df["ret"].rolling(20).std()
        df["width"] = (df["high"]-df["low"])/df["close"]/sd
        mx = df["close"].rolling(20).max()
        depth = (mx-df["close"])/mx*100
        df["near"] = 1/(1+depth)
        df["upday"] = (df["close"] > df["open"]).astype(int)
        df["clv"] = (df["close"]-df["low"])/(df["high"]-df["low"])
        df["inreg"] = (df["regime_trend"]=="rising") & (df["regime_agitation"]=="agitated")
        df["year"] = pd.to_datetime(df["timestamp"]).dt.year
        return df
    P = {c:{w:prep(d) for w,d in ws.items()} for c,ws in bars.items()}
    def cases(h):
        rows=[]
        for c,ws in P.items():
            allr=[]
            for w,d in ws.items():
                cl=d["close"].values
                for i in range(0,len(d)-h,h): allr.append(cl[i+h]/cl[i]-1)
            drift=np.mean(allr) if allr else np.nan
            usual=np.std(allr,ddof=1) if len(allr)>1 else np.nan
            for w,d in ws.items():
                cl=d["close"].values
                for i in range(0,len(d)-h,h):
                    r=d.iloc[i]
                    if r["inreg"] and r["forecast"]>0:
                        rows.append(dict(coin=c,window=w,year=r["year"],day=str(r["timestamp"])[:10],
                          fc=r["forecast"],width=r["width"],near=r["near"],up=r["upday"],clv=r["clv"],
                          ex=cl[i+h]/cl[i]-1-drift, tot=cl[i+h]/cl[i]-1, usual=usual))
        return pd.DataFrame(rows).dropna()
    def slope_t(df,x):
        if len(df)<10: return (np.nan,np.nan,len(df))
        X=df[x].values; y=df["ex"].values
        Xc=X-X.mean(); b=(Xc*(y-y.mean())).sum()/(Xc**2).sum()
        e=y-y.mean()-b*Xc
        g=pd.Series(Xc*e).groupby(df["day"].values).sum()
        se=np.sqrt((g**2).sum())/(Xc**2).sum()
        return (b, b/se, len(df))
    out={}
    hz=[]
    for h in [1,2,3,5,7,10]:
        df=cases(h)
        for x in ["fc","width","near","clv"]:
            b,t,n=slope_t(df,x); hz.append(dict(h=h,x=x,slope=b,t=t,n=n))
        hz.append(dict(h=h,x="mean_ex",slope=df["ex"].mean(),t=stats.ttest_1samp(df["ex"],0).statistic,n=len(df)))
    out["by_horizon"]=pd.DataFrame(hz)
    df=cases(5)
    out["by_coin"]=pd.DataFrame([dict(coin=c,n=len(g),mean_ex=g.ex.mean(),t_fc=slope_t(g,"fc")[1],t_w=slope_t(g,"width")[1]) for c,g in df.groupby("coin")])
    out["by_year"]=pd.DataFrame([dict(year=y,n=len(g),mean_ex=g.ex.mean(),t_fc=slope_t(g,"fc")[1],t_w=slope_t(g,"width")[1]) for y,g in df.groupby("year")])
    out["by_updown"]=pd.DataFrame([dict(up=u,n=len(g),mean_ex=g.ex.mean(),t_fc=slope_t(g,"fc")[1],t_w=slope_t(g,"width")[1],t_near=slope_t(g,"near")[1]) for u,g in df.groupby("up")])
    df["fq"]=pd.qcut(df["fc"],5,labels=False)
    df["wq"]=pd.qcut(df["width"],5,labels=False)
    df["nq"]=pd.qcut(df["near"].rank(method="first"),3,labels=False)
    out["fc_quint"]=df.groupby("fq")["ex"].agg(["count","mean","median"])
    out["width_quint"]=df.groupby("wq")["ex"].agg(["count","mean","median"])
    out["near_terc"]=df.groupby("nq")["ex"].agg(["count","mean","median"])
    out["width_x_near"]=df.assign(w2=(df.wq>=3).astype(int)).groupby(["nq","w2"])["ex"].agg(["count","mean"])
    return out
