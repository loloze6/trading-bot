def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=[6,12,18,36]
    rows=[]
    drift={}
    for coin,ws in data["bars"].items():
        # drift per h
        for h in H:
            rr=[]
            for w,b in ws.items():
                c=b["close"].values
                idx=np.arange(0,len(c)-h,h)
                rr+=list(c[idx+h]/c[idx]-1)
            drift[(coin,h)]=np.mean(rr) if rr else np.nan
        for w,b in ws.items():
            c=b["close"].values; n=len(c)
            up=np.r_[False,c[1:]>c[:-1]]
            run=np.zeros(n,int)
            for i in range(1,n):
                run[i]=run[i-1]+1 if up[i] else 0
            fall=b["regime"].isin(["mean_reversion","unknown"]).values
            yr=pd.to_datetime(b["timestamp"]).dt.year.values
            for i in range(1,n):
                # event type: run end (down bar after k ups) or ongoing run at length k
                if (not up[i]) and run[i-1]>=1:
                    k=run[i-1]; typ="end"; g=c[i-1]/c[i-1-k]-1
                elif up[i]:
                    k=run[i]; typ="ongoing"; g=c[i]/c[i-k]-1
                else: continue
                for h in H:
                    if i+h<n:
                        rows.append((coin,w,yr[i],typ,k,g,fall[i],h,i//h,c[i+h]/c[i]-1-drift[(coin,h)],b["timestamp"].iloc[i]))
    df=pd.DataFrame(rows,columns=["coin","w","yr","typ","k","g","fall","h","cell","ex","ts"])
    # non-overlap: first event per (coin,w,typ,fall,h,cell) -- for k-grouping keep per k bucket
    df["kb"]=df["k"].clip(upper=5)
    def summ(d,by):
        d=d.drop_duplicates(["coin","w","typ","h","cell"]+by)
        g=d.groupby(by)["ex"]
        out=pd.DataFrame({"n":g.size(),"mean%":g.mean()*100,"t":g.mean()/(g.std()/np.sqrt(g.size()))})
        return out.round(3)
    res={}
    e=df[(df.typ=="end")]
    res["end_fall_by_h_k"]=summ(e[e.fall],["h","kb"])
    res["end_notfall_by_h_k"]=summ(e[~e.fall],["h","kb"])
    o=df[df.typ=="ongoing"]
    res["ongoing_fall_by_h_k"]=summ(o[o.fall],["h","kb"])
    ef=e[e.fall&(e.h==18)].copy()
    ef["gq"]=pd.qcut(ef["g"],5,labels=False,duplicates="drop")
    res["end_fall_h18_gainquint"]=summ(ef,["gq"])
    res["end_fall_h18_coin"]=summ(ef,["coin"])
    res["end_fall_h18_year"]=summ(ef,["yr"])
    return res
