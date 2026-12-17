def explore(data):
    import numpy as np, pandas as pd
    H=[1,3,5,10,20]
    rows=[]
    for coin,ws in data["bars"].items():
        drift={}
        for h in H:
            r=[]
            for w,b in ws.items():
                c=b["close"].values
                for i in range(0,len(c)-h,h): r.append(c[i+h]/c[i]-1)
            drift[h]=np.mean(r) if r else np.nan
        for w,b in ws.items():
            b=b.reset_index(drop=True); c=b["close"].values; n=len(b)
            lo=b["low"].values; hi=b["high"].values
            fc=b["forecast"].values
            low20=pd.Series(lo).rolling(20,min_periods=20).min().values
            high20=pd.Series(hi).rolling(20,min_periods=20).max().values
            r5=pd.Series(c).pct_change(5).values
            r20=pd.Series(c).pct_change(20).values
            for t in range(n):
                d={"coin":coin,"w":w,"t":t,"fc":fc[t],"act":fc[t]<0,
                   "fresh":(fc[t]<0) and (t>0 and fc[t-1]>=0),
                   "hgt":c[t]/low20[t]-1 if low20[t]==low20[t] else np.nan,
                   "dep":1-c[t]/high20[t] if high20[t]==high20[t] else np.nan,
                   "r5":r5[t],"r20":r20[t],
                   "tr":b["regime_trend"].iat[t],"ag":b["regime_agitation"].iat[t]}
                for h in H:
                    d[f"g{h}"]=(t%h==0)
                    d[f"x{h}"]=-(c[t+h]/c[t]-1-drift[h]) if t+h<n else np.nan  # short-side excess
                rows.append(d)
    df=pd.DataFrame(rows); df["wn"]=df.w.str[1:].astype(int)
    def summ(s,col):
        s=s[col].dropna()
        if len(s)<5: return pd.Series({"n":len(s),"mean%":np.nan,"t":np.nan})
        return pd.Series({"n":len(s),"mean%":100*s.mean(),"t":s.mean()/(s.std(ddof=1)/np.sqrt(len(s)))})
    out={}
    act=df[df.act]
    out["active short-side excess by horizon"]=pd.DataFrame({h:summ(act[act[f"g{h}"]],f"x{h}") for h in H}).T
    calmall=df[(df.ag=="calm")]
    out["ALL calm bars (not only situation) short-side excess by horizon"]=pd.DataFrame({h:summ(calmall[calmall[f"g{h}"]],f"x{h}") for h in H}).T
    g=act[act.g10]
    out["active h10 by trend"]=g.groupby("tr").apply(lambda s:summ(s,"x10"))
    out["active h10 by coin"]=g.groupby("coin").apply(lambda s:summ(s,"x10"))
    gg=g.copy(); gg["yb"]=pd.cut(gg.wn,[0,6,12,18])
    out["active h10 by window block"]=gg.groupby("yb").apply(lambda s:summ(s,"x10"))
    gg["hq"]=pd.qcut(gg.hgt,4,labels=False,duplicates="drop")
    out["active h10 by height-over-low20 quartile"]=gg.groupby("hq").apply(lambda s:pd.concat([summ(s,"x10"),pd.Series({"hgt%":100*s.hgt.mean()})]))
    gg["r20q"]=pd.qcut(gg.r20,4,labels=False,duplicates="drop")
    out["active h10 by 20d return quartile"]=gg.groupby("r20q").apply(lambda s:pd.concat([summ(s,"x10"),pd.Series({"r20%":100*s.r20.mean()})]))
    gg["r5q"]=pd.qcut(gg.r5,4,labels=False,duplicates="drop")
    out["active h10 by 5d return quartile"]=gg.groupby("r5q").apply(lambda s:pd.concat([summ(s,"x10"),pd.Series({"r5%":100*s.r5.mean()})]))
    fr=df[df.fresh]
    out["fresh entries short-side excess by horizon"]=pd.DataFrame({h:summ(fr,f"x{h}") for h in H}).T
    out["spearman hgt vs x10 (active grid)"]=float(gg[["hgt","x10"]].dropna().corr("spearman").iloc[0,1])
    out["spearman r20 vs x10 (active grid)"]=float(gg[["r20","x10"]].dropna().corr("spearman").iloc[0,1])
    return out
