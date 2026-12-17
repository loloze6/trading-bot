def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    H=[3,5,10,20]
    for coin,ws in data["bars"].items():
        # drift per horizon over all windows
        drift={}
        for h in H:
            r=[]
            for w,b in ws.items():
                c=b["close"].values
                for i in range(0,len(c)-h,h): r.append(c[i+h]/c[i]-1)
            drift[h]=np.mean(r) if r else np.nan
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            lo=b["low"].values; hi=b["high"].values; c=b["close"].values; n=len(b)
            pl=np.zeros(n,bool); ph=np.zeros(n,bool)
            for j in range(2,n-2):
                if lo[j]<min(lo[j-2],lo[j-1],lo[j+1],lo[j+2]): pl[j]=True
                if hi[j]>max(hi[j-2],hi[j-1],hi[j+1],hi[j+2]): ph[j]=True
            low20=pd.Series(lo).rolling(20,min_periods=20).min().values
            high20=pd.Series(hi).rolling(20,min_periods=20).max().values
            for t in range(90,n):
                js=np.arange(t-90,t-2)
                L=lo[js][pl[js]]; Hh=hi[js][ph[js]]
                cl=0; ch=0
                a=L[L>=c[t]]
                if len(a): lv=a.min(); cl=int(np.sum(np.abs(L/lv-1)<=0.02))
                a=Hh[Hh<=c[t]]
                if len(a): lv=a.max(); ch=int(np.sum(np.abs(Hh/lv-1)<=0.02))
                d={"coin":coin,"w":w,"t":t,"cl":cl,"ch":ch,
                   "hgt":c[t]/low20[t]-1 if low20[t]==low20[t] else np.nan,
                   "dep":1-c[t]/high20[t] if high20[t]==high20[t] else np.nan,
                   "ag":b["regime_agitation"].iat[t],"tr":b["regime_trend"].iat[t],
                   "fc":b["forecast"].iat[t]}
                for h in H:
                    d[f"g{h}"]=(t%h==0)
                    d[f"x{h}"]=(c[t+h]/c[t]-1-drift[h]) if t+h<n else np.nan
                rows.append(d)
    df=pd.DataFrame(rows)
    df["ts"]=df["coin"]+df["w"]
    out={}
    def summ(sub,col):
        s=sub[col].dropna()
        if len(s)<5: return pd.Series({"n":len(s),"mean%":np.nan,"t":np.nan})
        return pd.Series({"n":len(s),"mean%":100*s.mean(),"t":s.mean()/(s.std()/np.sqrt(len(s)))})
    low=df[df.cl>=3]; high=df[df.ch>=3]
    for h in H:
        g=low[low[f"g{h}"]]
        out[f"belowTestedLow excess h{h} by agit"]=g.groupby("ag").apply(lambda s:summ(s,f"x{h}"))
        g2=high[high[f"g{h}"]]
        out[f"aboveTestedHigh excess h{h} by agit"]=g2.groupby("ag").apply(lambda s:summ(s,f"x{h}"))
    g=df[df["g10"]].copy()
    g["clb"]=pd.cut(g.cl,[-1,0,2,4,100],labels=["0","1-2","3-4","5+"])
    out["h10 excess by low-count bucket and agit"]=g.groupby(["ag","clb"]).apply(lambda s:summ(s,"x10")).unstack(0) if False else g.groupby(["ag","clb"]).apply(lambda s:summ(s,"x10"))
    c3=g[(g.cl>=3)]
    out["calm cl>=3 h10 by trend"]=c3[c3.ag=="calm"].groupby("tr").apply(lambda s:summ(s,"x10"))
    cc=c3[c3.ag=="calm"].copy()
    cc["hq"]=pd.qcut(cc.hgt,3,labels=["lowH","midH","highH"])
    out["calm cl>=3 h10 by height tercile"]=cc.groupby("hq").apply(lambda s:summ(s,"x10"))
    out["calm cl>=3 h10 by coin"]=cc.groupby("coin").apply(lambda s:summ(s,"x10"))
    return out
