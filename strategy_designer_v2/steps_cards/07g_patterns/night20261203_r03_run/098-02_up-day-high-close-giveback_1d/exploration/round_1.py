def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"]; h=b["high"]; l=b["low"]; o=b["open"]
            r1=c.pct_change()
            sd=r1.rolling(20,min_periods=10).std()
            d=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b))})
            d["rc"]=((b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")).values
            d["r1z"]=(r1/sd).values
            d["cl"]=((c-l)/(h-l).replace(0,np.nan)).values
            d["r5z"]=(c.pct_change(5)/(sd*np.sqrt(5))).values
            d["r20z"]=(c.pct_change(20)/(sd*np.sqrt(20))).values
            d["hi20"]=(c/h.rolling(20,min_periods=10).max()-1).values/sd.values
            d["rng"]=((h-l)/c/sd).values
            d["volr"]=(b["volume"]/b["volume"].rolling(20,min_periods=10).mean()).values
            d["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday.values
            d["year"]=pd.to_datetime(b["timestamp"]).dt.year.values
            up=(r1>0).astype(int)
            run=up.groupby((up!=up.shift()).cumsum()).cumcount()+1
            d["uprun"]=(run*up).values
            for H in (1,2,5):
                d[f"f{H}"]=(c.shift(-H)/c-1).values
                d[f"g{H}"]=(d["pos"]%H==0)
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    out={}
    for H in (2,5):
        g=D[D[f"g{H}"]&D[f"f{H}"].notna()]
        drift=g.groupby("coin")[f"f{H}"].mean()
        D[f"a{H}"]=D[f"f{H}"]-D["coin"].map(drift)
    out["n rising calm bars by coin"]=D[D.rc].groupby("coin").size()
    res=[]
    for H in (2,5):
        s=D[D.rc&D[f"g{H}"]&D[f"a{H}"].notna()]
        out[f"rc mean adj ret H{H}"]=pd.Series({"mean":s[f"a{H}"].mean(),"t":stats.ttest_1samp(s[f"a{H}"],0).statistic,"n":len(s),"raw":s[f"f{H}"].mean()})
        for f in ["r1z","cl","r5z","r20z","hi20","rng","volr","uprun"]:
            x=s[[f,f"a{H}"]].dropna()
            if len(x)<30: continue
            rho,p=stats.spearmanr(x[f],x[f"a{H}"])
            q=pd.qcut(x[f].rank(method="first"),5,labels=False)
            m=x.groupby(q)[f"a{H}"].mean()
            tt=stats.ttest_ind(x[q==4][f"a{H}"],x[q==0][f"a{H}"],equal_var=False).statistic
            res.append({"H":H,"feat":f,"n":len(x),"rho":rho,"p":p,"q1":m.iloc[0],"q3":m.iloc[2],"q5":m.iloc[4],"t5m1":tt})
    out["feature quintiles (rising calm, adj ret)"]=pd.DataFrame(res).round(4)
    s=D[D.rc&D["g2"]&D["a2"].notna()]
    out["weekday H2"]=s.groupby("wd")["a2"].agg(["mean","count",lambda v: v.mean()/v.std()*np.sqrt(len(v))]).round(4)
    out["year H2"]=s.groupby("year")["a2"].agg(["mean","count"]).round(4)
    s1=D[D.rc&D["a2"].notna()]
    out["coin H2 (all bars)"]=s1.groupby("coin")["a2"].agg(["mean","count"]).round(4)
    # book days
    bd=[]
    for coin,ws in data["days"].items():
        for w,dd in ws.items():
            bd.append(dd.assign(coin=coin,w=w))
    B=pd.concat(bd)
    out["book ret by window"]=B.groupby("w")["book_return"].agg(["mean","count"]).round(5)
    tr=[]
    for coin,ws in data["trades"].items():
        for w,t in ws.items():
            tr.append(t.assign(coin=coin))
    T=pd.concat(tr)
    out["trades"]=T.groupby("coin")["net_profit_loss_percent"].agg(["mean","count"]).round(3)
    return out
