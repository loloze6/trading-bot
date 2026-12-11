def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,wins in data["bars"].items():
        # drift over all windows on 2-grid
        allr=[]; allr5=[]
        for w,b in wins.items():
            c=b["close"].values
            allr += [c[i+2]/c[i]-1 for i in range(0,len(c)-2,2)]
            allr5 += [c[i+5]/c[i]-1 for i in range(0,len(c)-5,5)]
        d2=np.mean(allr); d5=np.mean(allr5)
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"]; h=b["high"]; l=b["low"]; o=b["open"]
            rng=(h-l)
            f=pd.DataFrame({
              "clv":(c-l)/rng.replace(0,np.nan),
              "r1":c.pct_change(),
              "r5":c.pct_change(5),
              "r20":c.pct_change(20),
              "rngvol":(rng/c)/(rng/c).rolling(20).mean(),
              "dist20h":c/h.rolling(20).max()-1,
              "dist60h":c/h.rolling(60).max()-1,
              "volr":b["volume"]/b["volume"].rolling(20).mean(),
              "body":(c-o)/rng.replace(0,np.nan),
              "uwick":(h-np.maximum(c,o))/rng.replace(0,np.nan),
              "ma20":c/c.rolling(20).mean()-1,
              "upstreak":(c.diff()>0).astype(int).groupby((c.diff()<=0).cumsum()).cumsum(),
            })
            f["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            f["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            f["f2"]=c.shift(-2)/c-1-d2
            f["inreg"]=(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")
            f["pos"]=np.arange(len(b)); f["coin"]=coin; f["win"]=w
            g=f[(f.pos%2==0)&f.inreg&f.f2.notna()]
            rows.append(g)
    D=pd.concat(rows)
    out={"n cases":len(D),"mean excess 2d":D.f2.mean(),"t":stats.ttest_1samp(D.f2,0).statistic}
    feats=["clv","r1","r5","r20","rngvol","dist20h","dist60h","volr","body","uwick","ma20","upstreak"]
    summ=[]
    for ft in feats:
        x=D[[ft,"f2","day"]].dropna()
        q=pd.qcut(x[ft].rank(method="first"),5,labels=False)
        m=x.groupby(q).f2.mean()
        # day-clustered slope t
        z=(x[ft]-x[ft].mean())/x[ft].std()
        beta=(z*x.f2).sum()/(z*z).sum()
        res=x.f2-x.f2.mean()-beta*z
        s=(z*res).groupby(x.day).sum()
        se=np.sqrt((s**2).sum())/(z*z).sum()
        top=x.f2[q==4]; bot=x.f2[q==0]
        summ.append([ft,len(x)]+list(m.values*100)+[beta*100,beta/se,stats.ttest_ind(top,bot,equal_var=False).statistic])
    out["quintiles %"]=pd.DataFrame(summ,columns=["feat","n","q1","q2","q3","q4","q5","slope%/sd","t_cl","t_q5-q1"]).round(3)
    wd=D.groupby("wd").f2.agg(["count","mean"]); wd["t"]=D.groupby("wd").f2.apply(lambda s: s.mean()/s.std()*np.sqrt(len(s)))
    out["weekday"]=wd
    D["year"]=pd.to_datetime(D.day).dt.year
    out["by year"]=D.groupby("year").f2.agg(["count","mean"])
    out["by coin"]=D.groupby("coin").f2.agg(["count","mean"])
    # book days
    dd=[]
    for coin,wins in data["days"].items():
        for w,t in wins.items():
            dd.append(t.assign(coin=coin,win=w))
    DD=pd.concat(dd)
    br=DD.book_return.dropna()
    out["book days"]=pd.Series({"n":len(br),"mean bps":br.mean()*1e4,"share>0":(br>0).mean()})
    return out
