def explore(data):
    import numpy as np, pandas as pd
    H=[1,3,6,12]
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
            depth=(plo-lo)/plo; margin=(c-plo)/plo
            udepth=(hi-phi)/phi; umargin=(phi-c)/phi
            for h in H:
                idx=np.arange(0,len(b)-h,h)
                r=(c.shift(-h)/c-1).iloc[idx]
                d=pd.DataFrame({"coin":coin,"w":w,"h":h,"r":r.values,"typ":typ.iloc[idx].values,
                    "depth":depth.iloc[idx].values,"margin":margin.iloc[idx].values,
                    "udepth":udepth.iloc[idx].values,"umargin":umargin.iloc[idx].values,
                    "vr":vr.iloc[idx].values,"trend":b["regime_trend"].iloc[idx].values,
                    "ag":b["regime_agitation"].iloc[idx].values,
                    "day":pd.to_datetime(b["timestamp"].iloc[idx]).dt.floor("D").values,
                    "year":pd.to_datetime(b["timestamp"].iloc[idx]).dt.year.values})
                rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    D["mu"]=D.groupby(["coin","h"])["r"].transform("mean")
    D["x"]=D["r"]-D["mu"]
    def tstat(g):
        x=g["x"]; n=len(x)
        if n<5: return pd.Series({"n":n,"mean%":np.nan,"t":np.nan})
        m=x.mean(); s=(x-m).groupby(g["day"]).sum(); Dn=len(s)
        se=np.sqrt(Dn/(Dn-1)*(s**2).sum())/n
        return pd.Series({"n":n,"days":Dn,"mean%":100*m,"t":m/se})
    out={}
    out["type_by_h"]=D.groupby(["typ","h"]).apply(tstat)
    L=D[(D.typ=="L_reclaim")]
    for h in [3,6]:
        Lh=L[L.h==h].copy()
        Lh["depth_q"]=pd.qcut(Lh.depth,3,labels=["lo","mid","hi"])
        Lh["margin_q"]=pd.qcut(Lh.margin,3,labels=["lo","mid","hi"])
        Lh["vr_q"]=pd.qcut(Lh.vr,3,labels=["lo","mid","hi"])
        out[f"L h{h} depth"]=Lh.groupby("depth_q").apply(tstat)
        out[f"L h{h} margin"]=Lh.groupby("margin_q").apply(tstat)
        out[f"L h{h} vol"]=Lh.groupby("vr_q").apply(tstat)
        out[f"L h{h} regime"]=Lh.groupby(["trend","ag"]).apply(tstat)
    L3=L[L.h==3]
    out["L h3 coin"]=L3.groupby("coin").apply(tstat)
    out["L h3 year"]=L3.groupby("year").apply(tstat)
    U=D[(D.typ=="U_reclaim")&(D.h==3)].copy()
    U["depth_q"]=pd.qcut(U.udepth,3,labels=["lo","mid","hi"])
    U["vr_q"]=pd.qcut(U.vr,3,labels=["lo","mid","hi"])
    out["U h3 depth"]=U.groupby("depth_q").apply(tstat)
    out["U h3 vol"]=U.groupby("vr_q").apply(tstat)
    out["U h3 regime"]=U.groupby(["trend","ag"]).apply(tstat)
    return out
