def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            h=b.high; l=b.low; v=b.volume
            ph=h.shift(1).rolling(6).max()
            vr=v/v.shift(1).rolling(30).mean()
            df=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b)),
                "ts":pd.to_datetime(b.timestamp),"brk":b.close/ph-1,
                "vr":vr,"tr":b.regime_trend,"ag":b.regime_agitation,"yr":pd.to_datetime(b.timestamp).dt.year})
            for H in (3,6):
                df[f"f{H}"]=b.close.shift(-H)/b.close-1
            rows.append(df)
    D=pd.concat(rows,ignore_index=True)
    D["day"]=D.ts.dt.date
    DR={}
    for H in (3,6):
        g=D[D.pos%H==0].dropna(subset=[f"f{H}"])
        DR[H]=g.groupby("coin")[f"f{H}"].mean()
    def stat(sub,H,sign=1):
        s=sub.dropna(subset=[f"f{H}"]).copy()
        s["cell"]=s.pos//H
        s=s.drop_duplicates(["coin","w","cell"])
        if len(s)<30: return pd.Series({"n":len(s)})
        dev=sign*(s[f"f{H}"]-s.coin.map(DR[H]))
        m=dev.mean(); ds=(dev-m).groupby(s.day).sum(); Dn=len(ds)
        se=np.sqrt(Dn/(Dn-1)*(ds**2).sum())/len(dev)
        return pd.Series({"n":len(s),"days":Dn,"mean%":100*m,"t":m/se})
    out={}
    B=D[D.brk>0].dropna(subset=["vr"]).copy()
    B["vt"]=pd.qcut(B.vr,3,labels=["light","mid","heavy"])
    B["dt"]=pd.qcut(B.brk,3,labels=["near","mid","far"])
    out["vol x distance H3"]=B.groupby(["vt","dt"]).apply(lambda s:stat(s,3)).round(3)
    out["vol x distance H6"]=B.groupby(["vt","dt"]).apply(lambda s:stat(s,6)).round(3)
    out["vol tercile x trend H3"]=B.groupby(["vt","tr"]).apply(lambda s:stat(s,3)).round(3)
    out["vol tercile x agitation H3"]=B.groupby(["vt","ag"]).apply(lambda s:stat(s,3)).round(3)
    out["heavy breakouts by year H3"]=B[B.vt=="heavy"].groupby("yr").apply(lambda s:stat(s,3)).round(3)
    out["light breakouts by year H3 (short dir)"]=B[B.vt=="light"].groupby("yr").apply(lambda s:stat(s,3,-1)).round(3)
    out["corr vr distance"]=float(np.corrcoef(np.log(B.vr),B.brk)[0,1])
    return out
