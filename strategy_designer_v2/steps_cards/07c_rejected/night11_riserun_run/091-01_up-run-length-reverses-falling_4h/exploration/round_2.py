def explore(data):
    import numpy as np, pandas as pd
    H=[12,18,36]
    rows=[]
    drift={}
    for coin,ws in data["bars"].items():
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
            # 60-day trend recomputed where possible
            tr=np.full(n,np.nan); tr[360:]=c[360:]/c[:-360]-1
            r6=np.full(n,np.nan); r6[6:]=c[6:]/c[:-6]-1   # 1-day gain
            r18=np.full(n,np.nan); r18[18:]=c[18:]/c[:-18]-1
            for i in range(1,n):
                if not fall[i]: continue
                if (not up[i]) and run[i-1]>=1: typ="end"; k=run[i-1]
                elif up[i]: typ="up"; k=run[i]
                else: typ="down"; k=0
                for h in H:
                    if i+h<n:
                        rows.append((coin,w,typ,k,r6[i],r18[i],tr[i],h,i//h,c[i+h]/c[i]-1-drift[(coin,h)],c[i+h]/c[i]-1))
    df=pd.DataFrame(rows,columns=["coin","w","typ","k","r6","r18","tr","h","cell","ex","raw"])
    def summ(d,by,col="ex"):
        d=d.drop_duplicates(["coin","w","h","cell"]+[x for x in by if x!="h"])
        g=d.groupby(by)[col]
        return pd.DataFrame({"n":g.size(),"mean%":g.mean()*100,"t":g.mean()/(g.std()/np.sqrt(g.size()))}).round(3)
    res={}
    df["kb"]=df["k"].clip(upper=5)
    # baseline: all falling bars, one per cell
    res["falling_all_bars_baseline"]=summ(df.assign(a=1),["h","a"])
    res["falling_by_type_h18"]=summ(df[df.h==18],["typ"])
    res["falling_raw_by_type_h18"]=summ(df[df.h==18],["typ"],"raw")
    # gain-matched: 1-day gain quintile, all bars vs run ends
    d18=df[(df.h==18)].dropna(subset=["r6"]).copy()
    d18["q"]=pd.qcut(d18["r6"],5,labels=False)
    d18["isend"]=d18.typ=="end"
    res["h18_by_1dgain_q_and_isend"]=summ(d18,["q","isend"])
    # run end k by depth of trend
    e=df[(df.typ=="end")&(df.h==18)].dropna(subset=["tr"]).copy()
    e["trq"]=pd.cut(e["tr"],[-1,-0.3,-0.2,-0.1],labels=["<-30","-30..-20","-20..-10"])
    e["k3"]=e["k"].clip(upper=4)
    res["end_h18_by_trend_k"]=summ(e,["trq","k3"])
    # k=1..3 vs 4+ by coin
    e2=df[(df.typ=="end")&(df.h==18)].copy()
    e2["long"]=e2.k>=4
    res["end_h18_coin_long"]=summ(e2,["coin","long"])
    return res
