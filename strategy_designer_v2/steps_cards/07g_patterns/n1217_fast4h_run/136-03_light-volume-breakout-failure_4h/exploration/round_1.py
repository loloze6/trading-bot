def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b.close.values; h=b.high; l=b.low; v=b.volume
            ph=h.shift(1).rolling(6).max(); pl=l.shift(1).rolling(6).min()
            vr=v/v.shift(1).rolling(30).mean()
            r1=b.close.pct_change()
            sd=r1.shift(1).rolling(180).std()
            df=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b)),
                "ts":pd.to_datetime(b.timestamp),"brk":b.close/ph-1,"bdn":b.close/pl-1,
                "vr":vr,"z":r1/sd,"tr":b.regime_trend,"ag":b.regime_agitation,
                "rng":(h-l)/b.close,"clv":(b.close-l)/(h-l)})
            for H in (3,6,18):
                df[f"f{H}"]=b.close.shift(-H)/b.close-1
            rows.append(df)
    D=pd.concat(rows,ignore_index=True)
    D["day"]=D.ts.dt.date; D["hour"]=D.ts.dt.hour; D["wd"]=D.ts.dt.weekday
    def stat(sub,H,sign=1):
        # first event per grid cell
        s=sub.dropna(subset=[f"f{H}"]).copy()
        s["cell"]=s.pos//H
        s=s.drop_duplicates(["coin","w","cell"])
        if len(s)<30: return pd.Series({"n":len(s)})
        drift=s.coin.map(DR[H])
        dev=sign*(s[f"f{H}"]-drift)
        m=dev.mean(); ds=(dev-m).groupby(s.day).sum(); Dn=len(ds)
        se=np.sqrt(Dn/(Dn-1)*(ds**2).sum())/len(dev)
        return pd.Series({"n":len(s),"days":Dn,"mean%":100*m,"t":m/se})
    DR={}
    for H in (3,6,18):
        g=D[D.pos%H==0].dropna(subset=[f"f{H}"])
        DR[H]=g.groupby("coin")[f"f{H}"].mean()
    out={}
    B=D[D.brk>0].copy()
    B["vq"]=pd.qcut(B.vr,5,labels=False)
    for H in (3,6,18):
        out[f"breakout by vol quintile H{H}"]=B.groupby("vq").apply(lambda s:stat(s,H)).round(3)
    B["dq"]=pd.qcut(B.brk,5,labels=False)
    out["breakout by distance quintile H6"]=B.groupby("dq").apply(lambda s:stat(s,6)).round(3)
    out["breakout by regime H6"]=B.groupby(["tr","ag"]).apply(lambda s:stat(s,6)).round(3)
    Bd=D[D.bdn<0].copy(); Bd["vq"]=pd.qcut(Bd.vr,5,labels=False)
    out["breakdown by vol quintile H6 (long-dir)"]=Bd.groupby("vq").apply(lambda s:stat(s,6)).round(3)
    out["breakdown by regime H6 (long-dir)"]=Bd.groupby(["tr","ag"]).apply(lambda s:stat(s,6)).round(3)
    D["zq"]=pd.cut(D.z,[-99,-3,-2,-1,1,2,3,99])
    out["all bars by z of 4h return H6"]=D.groupby("zq").apply(lambda s:stat(s,6)).round(3)
    out["all bars by hour H6"]=D.groupby("hour").apply(lambda s:stat(s,6)).round(3)
    out["all bars by weekday H6"]=D.groupby("wd").apply(lambda s:stat(s,6)).round(3)
    return out
