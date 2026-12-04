def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,ws in data["bars"].items():
        allr=[]
        for w,b in ws.items():
            c=b["close"].values; allr.append(c[1:]/c[:-1]-1)
        mu=np.nanmean(np.concatenate(allr))
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            o,h,l,c=[b[k].astype(float).values for k in ["open","high","low","close"]]
            al=b["postRebalance_current_allocation"].astype(float).values
            n=len(b)
            for i in range(1,n-1):
                rng=h[i]-l[i]
                if rng<=0: continue
                if not (b["regime_trend"].iloc[i]=="choppy" and b["regime_agitation"].iloc[i]=="agitated"): continue
                if not c[i]>c[i-1]: continue
                rng_pct=rng/c[i]
                rows.append({"coin":coin,"win":w,"pos":i,"day":str(b["timestamp"].iloc[i])[:10],
                    "share":(o[i]-l[i])/rng,"cl":(c[i]-l[i])/rng,"alloc":al[i],
                    "dip":(o[i]-l[i])/c[i],"rngp":rng_pct,
                    "r1":c[i+1]/c[i]-1-mu,"t1":c[i+1]/c[i]-1,
                    "r2":(c[i+2]/c[i]-1-2*mu) if i+2<n else np.nan})
    U=pd.DataFrame(rows)
    out={}
    out["alloc_weighted_r1"]=float((U.r1*U.alloc).sum()/U.alloc.sum())
    w=(1-U.share)
    out["wt_1minus_share_r1"]=float((U.r1*w).sum()/w.sum())
    w2=(1-U.share)**3
    out["wt_cubed_r1"]=float((U.r1*w2).sum()/w2.sum())
    out["plain_mean_r1"]=float(U.r1.mean())
    U["aq"]=pd.qcut(U.alloc.rank(method="first"),4,labels=False)
    out["by_alloc_q"]=U.groupby("aq").agg(n=("r1","size"),alloc=("alloc","mean"),share=("share","mean"),r1=("r1","mean")).round(4)
    # per-window slope sign
    sl=[]
    for wn,g in U.groupby("win"):
        if len(g)>=8:
            b=np.polyfit(g.share,g.r1,1)[0]; sl.append((wn,len(g),b))
    S=pd.DataFrame(sl,columns=["win","n","slope"])
    out["window_slopes_neg_share"]=float((S.slope<0).mean()); out["n_windows"]=len(S)
    # day-clustered t of mean r1 in lowest-share quintile
    U["q"]=pd.qcut(U.share,5,labels=False)
    res=[]
    for q,g in U.groupby("q"):
        d=g.groupby("day").r1.sum(); m=g.r1.mean()
        se=np.sqrt((d-d.mean()*0).pow(2).sum()- 0)/len(g)
        dd=g.groupby("day").r1.apply(lambda x:(x-m).sum())
        se=np.sqrt((dd**2).sum())/len(g)
        res.append((q,len(g),m,m/se,g.r2.mean()))
    out["quint_t"]=pd.DataFrame(res,columns=["q","n","r1","t","r2"]).round(4)
    # dip in usual-range units
    U["dq"]=pd.qcut(U.dip.rank(method="first"),5,labels=False)
    out["dip_abs_quint"]=U.groupby("dq").agg(n=("r1","size"),dip=("dip","mean"),r1=("r1","mean")).round(4)
    return out
