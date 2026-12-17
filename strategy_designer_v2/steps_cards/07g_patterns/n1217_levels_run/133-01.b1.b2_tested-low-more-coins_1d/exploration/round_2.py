def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    H=5
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"].values.astype(float); lo=b["low"].values.astype(float); hi=b["high"].values.astype(float)
            n=len(c)
            if n<30: continue
            pl=np.zeros(n,bool)
            for i in range(2,n-2):
                if lo[i]<=lo[i-2:i+3].min(): pl[i]=True
            for t in range(0,n-H,H):
                if t<5: continue
                fwd=c[t+H]/c[t]-1
                past5=c[t]/c[t-5]-1
                past20=c[t]/c[max(0,t-20)]-1
                idx=[i for i in range(max(0,t-90),t-1) if pl[i]]
                pls=lo[idx] if idx else np.array([])
                brk=0; brkclu=0; dist=np.nan
                if len(pls):
                    m=(pls>c[t])&(pls<=c[t]*1.06)&(c[t-5]>pls)
                    brk=int(m.sum())
                    if brk:
                        top=pls[m].max()
                        # tests of the broken level: pivot lows within 2% of the highest broken low
                        brkclu=int(((pls>=top*0.98)&(pls<=top*1.02)).sum())
                        dist=c[t]/pls[m].mean()-1
                # also broken lows within 6% but with older pivot lows any age in window
                rows.append(dict(coin=coin,w=w,wn=int(w[1:]),day=str(b["timestamp"].iat[t])[:10],
                    tr=b["regime_trend"].iat[t],ag=b["regime_agitation"].iat[t],
                    fwd=fwd,past5=past5,past20=past20,brk=brk,brkclu=brkclu,dist=dist))
    d=pd.DataFrame(rows)
    drift=d["fwd"].mean(); d["ex"]=d["fwd"]-drift
    def g(col,df):
        x=df.groupby(col)["ex"].agg(["count","mean","std"])
        x["t"]=x["mean"]/(x["std"]/np.sqrt(x["count"]))
        return x.round(4)
    def tday(df):
        s=df.groupby("day")["ex"].sum(); n=df.groupby("day").size()
        m=s.sum()/n.sum()
        dev=(df["ex"]-m).groupby(df["day"]).sum()
        G=len(dev); se=np.sqrt(G/(G-1)*(dev**2).sum())/n.sum()
        return pd.Series(dict(cases=len(df),days=G,mean=round(m,4),t=round(m/se,2)))
    out={}
    d["brkc"]=d["brk"].clip(upper=3)
    d["p5q"]=pd.qcut(d["past5"],5,labels=False)
    out["brk_within_past5_quint"]=d.groupby(["p5q","brkc"])["ex"].agg(["count","mean"]).round(4)
    # regression ex on brk and past5
    import numpy.linalg as la
    X=np.c_[np.ones(len(d)),d["brk"].clip(upper=4),d["past5"],d["past20"].fillna(0)]
    y=d["ex"].values
    beta,_,_,_=la.lstsq(X,y,rcond=None)
    res=y-X@beta; s2=(res@res)/(len(y)-4); cov=s2*la.inv(X.T@X)
    out["ols_ex_on_brk_past5_past20"]=pd.DataFrame({"beta":beta,"t":beta/np.sqrt(np.diag(cov))},index=["const","brk","past5","past20"]).round(4)
    out["brk_ge1_dayclustered"]=tday(d[d.brk>=1])
    out["brk_ge2_dayclustered"]=tday(d[d.brk>=2])
    out["brk0_dayclustered"]=tday(d[d.brk==0])
    d["half"]=np.where(d.wn<=9,"w1-9","w10-18")
    out["brk_by_half"]=d.groupby(["half","brkc"])["ex"].agg(["count","mean"]).round(4)
    out["brk_by_trend"]=d.groupby(["tr","brkc"])["ex"].agg(["count","mean"]).round(4)
    out["brk_by_agit"]=d.groupby(["ag","brkc"])["ex"].agg(["count","mean"]).round(4)
    out["brk_by_coin_ge1"]=d[d.brk>=1].groupby("coin")["ex"].agg(["count","mean"]).round(4)
    out["brk_by_year"]=d.assign(yr=d.day.str[:4]).query("brk>=1").groupby("yr")["ex"].agg(["count","mean"]).round(4)
    dd=d[d.brk>=1].copy(); dd["cl"]=dd["brkclu"].clip(upper=4)
    out["tests_of_broken_level"]=g("cl",dd)
    out["spearman_brk_ex"]=round(stats.spearmanr(d["brk"],d["ex"])[0],4)
    return out
