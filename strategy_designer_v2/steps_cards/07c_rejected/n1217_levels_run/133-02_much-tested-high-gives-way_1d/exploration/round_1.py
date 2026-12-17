def explore(data):
    import numpy as np, pandas as pd
    H=[1,3,5,10,20]
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            hi=b["high"].values; lo=b["low"].values; c=b["close"].values; n=len(b)
            ph=np.full(n,False); pl=np.full(n,False)
            for i in range(2,n-2):
                if hi[i]>=hi[i-2:i+3].max(): ph[i]=True
                if lo[i]<=lo[i-2:i+3].min(): pl[i]=True
            for t in range(n):
                idx=np.arange(max(0,t-89),t-1)
                # highs
                hs=hi[idx][ph[idx]] if len(idx) else np.array([])
                ab=hs[hs>=c[t]]
                hcnt=np.nan;hprox=np.nan
                if len(ab):
                    L=ab.min(); hcnt=((hs>=L*0.98)&(hs<=L*1.02)).sum(); hprox=c[t]/L
                ls=lo[idx][pl[idx]] if len(idx) else np.array([])
                be=ls[ls<=c[t]]
                lcnt=np.nan;lprox=np.nan
                if len(be):
                    L2=be.max(); lcnt=((ls>=L2*0.98)&(ls<=L2*1.02)).sum(); lprox=c[t]/L2
                # breakout of tested high: yesterday's level crossed today
                rec=dict(coin=coin,w=w,pos=t,year=pd.Timestamp(b["timestamp"].iloc[t]).year,
                         reg=b["regime"].iloc[t],tr=b["regime_trend"].iloc[t],ag=b["regime_agitation"].iloc[t],
                         hcnt=hcnt,hprox=hprox,lcnt=lcnt,lprox=lprox)
                for h in H:
                    rec[f"r{h}"]=c[t+h]/c[t]-1 if t+h<n else np.nan
                rows.append(rec)
    df=pd.DataFrame(rows)
    # breakout: close above all swing highs that yesterday were above close
    out={}
    def summ(mask,label,sign=1):
        res={}
        for h in H:
            g=df[(df.pos%h==0)]
            drift=g.groupby("coin")[f"r{h}"].mean()
            s=g[mask.loc[g.index]].dropna(subset=[f"r{h}"])
            ex=sign*(s[f"r{h}"]-s["coin"].map(drift))
            res[h]=dict(n=len(ex),mean=ex.mean(),t=ex.mean()/(ex.std()/np.sqrt(len(ex))) if len(ex)>2 else np.nan,
                        total=(sign*s[f"r{h}"]).mean())
        return pd.DataFrame(res).T
    hs=(df.hcnt>=3)&(df.hprox>=0.98)
    out["high_sit_long_by_h"]=summ(hs,"")
    out["detector_match_share"]=float(((df.reg=="trending")==hs).mean())
    ls=(df.lcnt>=3)&(df.lprox<=1.02)
    out["low_sit_short_by_h"]=summ(ls,"",-1)
    # by count buckets, 5d and 10d
    for h in [5,10,20]:
        g=df[df.pos%h==0].copy()
        drift=g.groupby("coin")[f"r{h}"].mean()
        g["ex"]=g[f"r{h}"]-g["coin"].map(drift)
        a=g[hs.loc[g.index]].dropna(subset=["ex"])
        a["cb"]=a.hcnt.clip(upper=6)
        out[f"high_ex{h}_by_count"]=a.groupby("cb")["ex"].agg(["count","mean"])
        a2=g[ls.loc[g.index]].dropna(subset=["ex"]); a2["cb"]=a2.lcnt.clip(upper=6)
        out[f"low_ex{h}_by_count"]=a2.groupby("cb")["ex"].agg(["count","mean"])
        if h==5:
            out["high_ex5_by_trend_ag"]=a.groupby(["tr","ag"])["ex"].agg(["count","mean","std"])
            out["high_ex5_by_coin"]=a.groupby("coin")["ex"].agg(["count","mean"])
            out["high_ex5_by_year"]=a.groupby("year")["ex"].agg(["count","mean"])
            out["low_ex5_by_trend"]=a2.groupby(["tr","ag"])["ex"].agg(["count","mean","std"])
    return out
