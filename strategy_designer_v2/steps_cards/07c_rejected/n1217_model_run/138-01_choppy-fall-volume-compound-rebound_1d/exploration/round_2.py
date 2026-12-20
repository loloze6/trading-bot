def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].astype(float); v=b["volume"].astype(float)
            r=c.pct_change(); sd=r.rolling(20).std(); vr=v/v.rolling(20).mean()
            day=pd.to_datetime(b["timestamp"]).dt.floor("D")
            for h in (1,2,3):
                fr=c.shift(-h)/c-1; idx=np.arange(0,len(b),h)
                rows.append(pd.DataFrame({"coin":coin,"h":h,"day":day.values[idx],"ret":r.values[idx],
                    "fall":(-r/sd).values[idx],"vr":vr.values[idx],"fr":fr.values[idx],
                    "trend":b["regime_trend"].values[idx],"agit":b["regime_agitation"].values[idx]}))
    D=pd.concat(rows).dropna(subset=["fr"])
    D["ex"]=D["fr"]-D.groupby(["coin","h"])["fr"].transform("mean")
    D=D[D["fall"].notna()&D["vr"].notna()]
    def tday(x):
        g=x.groupby("day")["ex"].sum(); n=len(x); m=x["ex"].mean()
        se=g.std(ddof=1)*np.sqrt(len(g))/n
        return pd.Series({"n":n,"days":len(g),"mean_ex%":100*m,"t":m/se if se>0 else np.nan})
    def clreg(x,cols):
        X=np.column_stack([np.ones(len(x))]+[x[c].values for c in cols]); y=x["ex"].values
        XtX=np.linalg.inv(X.T@X); bta=XtX@X.T@y; e=y-X@bta
        S=np.zeros((X.shape[1],X.shape[1]))
        for _,ix in x.reset_index(drop=True).groupby("day").indices.items():
            s=X[ix].T@e[ix]; S+=np.outer(s,s)
        V=XtX@S@XtX; G=x["day"].nunique(); V*=G/(G-1)
        return pd.DataFrame({"coef":bta,"t_cl":bta/np.sqrt(np.diag(V))},index=["c"]+cols).assign(n=len(x))
    out={}
    dn=D[D.ret<0].copy(); dn["prod"]=dn.fall*dn.vr; dn["lvr"]=np.log(dn.vr)
    for h in (1,2,3):
        x=dn[(dn.trend=="choppy")&(dn.h==h)]
        out[f"choppy_h{h}_add"]=clreg(x,["fall","vr"])
        out[f"choppy_h{h}_full"]=clreg(x,["fall","vr","prod"])
        out[f"choppy_h{h}_fall_x_logvr"]=clreg(x,["fall","lvr"])
    # big falls by trend, h=2, by vol tercile (terciles from choppy pooled)
    x2=dn[dn.h==2].copy()
    fcut=x2.loc[x2.trend=="choppy","fall"].quantile([1/3,2/3]).values
    vcut=x2.loc[x2.trend=="choppy","vr"].quantile([1/3,2/3]).values
    x2["fq"]=np.digitize(x2.fall,fcut); x2["vq"]=np.digitize(x2.vr,vcut)
    out["h2_bigfall_by_trend_vq"]=x2[x2.fq==2].groupby(["trend","vq"]).apply(tday)
    out["h2_choppy_bigfall_by_agit"]=x2[(x2.fq==2)&(x2.trend=="choppy")].groupby("agit").apply(tday)
    # choppy, fall terciles alone, h1 and h3
    for h in (1,3):
        x=dn[(dn.h==h)&(dn.trend=="choppy")].copy()
        x["fq"]=pd.qcut(x.fall,3,labels=False); x["vq"]=pd.qcut(x.vr,3,labels=False)
        out[f"choppy_h{h}_fq_vq"]=x.groupby(["fq","vq"]).apply(tday)
    # choppy big fall, heavy vol: by coin count positive
    y=x2[(x2.fq==2)&(x2.vq>=1)&(x2.trend=="choppy")]
    out["h2_choppy_bigfall_midhighV_by_coin"]=y.groupby("coin").apply(tday)
    return out
