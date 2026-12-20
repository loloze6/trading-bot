def explore(data):
    import numpy as np, pandas as pd
    H=[1,2,3]
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            lo=b["low"]; hi=b["high"]; c=b["close"]; v=b["volume"]
            plo=lo.shift(1).rolling(6).min(); phi=hi.shift(1).rolling(6).max()
            vr=v/v.shift(1).rolling(20).mean()
            typ=pd.Series("none",index=b.index)
            typ[(lo<plo)&(c>=plo)]="L_reclaim"
            typ[(lo<plo)&(c<plo)]="L_beyond"
            typ[(hi>phi)&(c<=phi)&(typ=="none")]="U_reclaim"
            typ[(hi>phi)&(c>phi)&(typ=="none")]="U_beyond"
            depth=np.where(lo<plo,(plo-lo)/plo,(hi-phi)/phi)
            margin=np.where(lo<plo,(c-plo)/plo,(phi-c)/phi)
            rng=(hi-lo)/c
            pos=(c-lo)/(hi-lo)
            for h in H:
                idx=np.arange(0,len(b)-h,h)
                r=(c.shift(-h)/c-1).iloc[idx]
                ts=pd.to_datetime(b["timestamp"].iloc[idx])
                d=pd.DataFrame({"coin":coin,"w":w,"h":h,"r":r.values,"typ":typ.iloc[idx].values,
                    "depth":depth[idx],"margin":margin[idx],"vr":vr.iloc[idx].values,
                    "rng":rng.iloc[idx].values,"pos":pos.iloc[idx].values,
                    "trend":b["regime_trend"].iloc[idx].values,"ag":b["regime_agitation"].iloc[idx].values,
                    "day":ts.dt.floor("D").values,"year":ts.dt.year.values,"hour":ts.dt.hour.values})
                rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    D["mu"]=D.groupby(["coin","h"])["r"].transform("mean")
    D["x"]=D["r"]-D["mu"]
    # sign: in sweep direction (down sweep -> short)
    D["sx"]=np.where(D.typ.str.startswith("L"),-D.x,D.x)
    def ts_(g,col="sx"):
        x=g[col]; n=len(x)
        if n<5: return pd.Series({"n":n,"mean%":np.nan,"t":np.nan})
        m=x.mean(); s=(x-m).groupby(g["day"]).sum(); Dn=len(s)
        se=np.sqrt(Dn/(Dn-1)*(s**2).sum())/n
        return pd.Series({"n":n,"days":Dn,"mean%":100*m,"t":m/se})
    out={}
    R=D[D.typ.isin(["L_reclaim","U_reclaim"])].copy()
    out["reclaim sweepdir by h,typ"]=R.groupby(["h","typ"]).apply(ts_)
    out["reclaim sweepdir by h"]=R.groupby("h").apply(ts_)
    R1=R[R.h==1].copy()
    for col in ["depth","margin","vr","rng"]:
        R1[col+"_q"]=R1.groupby("typ")[col].transform(lambda s: pd.qcut(s.rank(method="first"),3,labels=False))
        out[f"h1 sweepdir by {col} tercile"]=R1.groupby(["typ",col+"_q"]).apply(ts_)
    out["h1 sweepdir by regime"]=R1.groupby(["trend","ag"]).apply(ts_)
    out["h1 sweepdir by year"]=R1.groupby("year").apply(ts_)
    out["h1 sweepdir by hour"]=R1.groupby("hour").apply(ts_)
    out["h1 sweepdir by coin"]=R1.groupby("coin").apply(ts_)
    R1["w_odd"]=R1.w.str[1:].astype(int)%2
    out["h1 sweepdir odd/even windows"]=R1.groupby(["w_odd","typ"]).apply(ts_)
    return out
