def explore(data):
    import numpy as np, pandas as pd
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
                rec=dict(coin=coin,w=w,wn=int(str(w)[1:]),pos=t,tr=b["regime_trend"].iloc[t],ag=b["regime_agitation"].iloc[t],
                         hcn=np.nan,hpx=np.nan,lcn=np.nan,lpx=np.nan)
                if len(idx):
                    hs=hi[idx][ph[idx]]; ab=hs[hs>=c[t]]
                    if len(ab):
                        L=ab.min(); rec["hcn"]=((hs>=L*0.98)&(hs<=L*1.02)).sum(); rec["hpx"]=c[t]/L
                    ls=lo[idx][pl[idx]]; be=ls[ls<=c[t]]
                    if len(be):
                        L2=be.max(); rec["lcn"]=((ls>=L2*0.98)&(ls<=L2*1.02)).sum(); rec["lpx"]=c[t]/L2
                for h in [2,3,5,10]:
                    rec[f"r{h}"]=c[t+h]/c[t]-1 if t+h<n else np.nan
                rows.append(rec)
    df=pd.DataFrame(rows)
    out={}
    def cases(mask,sign,h):
        g=df[df.pos%h==0]
        drift=g.groupby("coin")[f"r{h}"].mean()
        e=g[mask.loc[g.index]].dropna(subset=[f"r{h}"]).copy()
        e["ex"]=sign*(e[f"r{h}"]-e["coin"].map(drift))
        return e
    def st(e):
        d=e.groupby(["wn","pos"]).ex.sum() if False else e.ex
        m=e.ex.mean(); return pd.Series(dict(n=len(e),mean=m,t=m/(e.ex.std()/np.sqrt(len(e))) if len(e)>2 else np.nan))
    lowsit=(df.lcn>=3)&(df.lpx<=1.02)
    highsit=(df.hcn>=3)&(df.hpx>=0.98)
    res={}
    for h in [2,3,5,10]:
        for tr in ["falling","choppy","rising"]:
            res[(f"low_short_h{h}",tr)]=st(cases(lowsit&(df.tr==tr),-1,h))
            res[(f"high_long_h{h}",tr)]=st(cases(highsit&(df.tr==tr),1,h))
    out["by_trend_h"]=pd.DataFrame(res).T
    e=cases(lowsit&(df.tr=="falling"),-1,3)
    e["half"]=np.where(e.wn<=9,"w1-9","w10-18")
    out["low_fall_h3_by_half"]=e.groupby("half").ex.agg(["count","mean"])
    out["low_fall_h3_by_coin"]=e.groupby("coin").ex.agg(["count","mean"])
    out["low_fall_h3_by_count"]=e.groupby(e.lcn.clip(upper=5)).ex.agg(["count","mean"])
    out["low_fall_h3_by_ag"]=e.groupby("ag").ex.agg(["count","mean"])
    e2=cases((df.lpx<=1.02)&(df.tr=="falling"),-1,3)
    out["lownear_fall_h3_by_count_all"]=e2.groupby(e2.lcn.clip(upper=5)).ex.agg(["count","mean","std"])
    return out
