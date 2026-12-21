def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].astype(float); v=b["volume"].astype(float)
            r=c.pct_change()
            sd=r.rolling(20).std()
            vr=v/v.rolling(20).mean()
            day=pd.to_datetime(b["timestamp"]).dt.floor("D")
            for h in (1,2,3,5):
                fr=c.shift(-h)/c-1
                idx=np.arange(0,len(b),h)
                d=pd.DataFrame({"coin":coin,"win":w,"h":h,"day":day.values[idx],"ret":r.values[idx],
                    "fall":(-r/sd).values[idx],"vr":vr.values[idx],"fr":fr.values[idx],
                    "trend":b["regime_trend"].values[idx],"agit":b["regime_agitation"].values[idx],
                    "year":day.dt.year.values[idx]})
                rows.append(d)
    D=pd.concat(rows).dropna(subset=["fr"])
    D["ex"]=D["fr"]-D.groupby(["coin","h"])["fr"].transform("mean")
    out={}
    def tday(x):
        g=x.groupby("day")["ex"].sum(); n=len(x)
        m=x["ex"].mean(); se=g.std(ddof=1)*np.sqrt(len(g))/n
        return pd.Series({"n":n,"days":len(g),"mean_ex%":100*m,"t":m/se if se>0 else np.nan})
    dn=D[(D["ret"]<0)&D["fall"].notna()&D["vr"].notna()].copy()
    ch=dn[dn.trend=="choppy"].copy()
    out["down_by_trend_h"]=dn.groupby(["h","trend"]).apply(tday)
    c2=ch[ch.h==2].copy()
    c2["fq"]=pd.qcut(c2["fall"],3,labels=["smallF","midF","bigF"])
    c2["vq"]=pd.qcut(c2["vr"],3,labels=["lowV","midV","highV"])
    out["choppy_h2_fall_x_vol"]=c2.groupby(["fq","vq"]).apply(tday)
    out["choppy_h2_by_agit"]=c2.groupby("agit").apply(tday)
    out["choppy_h2_by_coin"]=c2.groupby("coin").apply(tday)
    out["choppy_h2_by_year"]=c2.groupby("year").apply(tday)
    # all choppy days incl up, by fall terciles of signed return h=2
    a2=D[(D.h==2)&(D.trend=="choppy")&D["fall"].notna()].copy()
    a2["rq"]=pd.qcut(-a2["fall"],5,labels=False)
    out["choppy_h2_by_ret_quintile(0=biggest fall)"]=a2.groupby("rq").apply(tday)
    a2["vq"]=pd.qcut(a2["vr"],3,labels=["lowV","midV","highV"])
    out["choppy_h2_up_days_by_vol"]=a2[a2.ret>0].groupby("vq").apply(tday)
    # correlations per h
    res=[]
    for h in (1,2,3,5):
        x=ch[ch.h==h]
        for col in ("fall","vr"):
            s,i,rr,p,se=stats.linregress(x[col],x["ex"]); res.append((h,col,s,s/se,len(x)))
        x2=x.assign(p=x.fall*x.vr)
        s,i,rr,p,se=stats.linregress(x2["p"],x2["ex"]); res.append((h,"prod",s,s/se,len(x)))
    out["choppy_slopes"]=pd.DataFrame(res,columns=["h","x","slope","t_iid","n"])
    return out
