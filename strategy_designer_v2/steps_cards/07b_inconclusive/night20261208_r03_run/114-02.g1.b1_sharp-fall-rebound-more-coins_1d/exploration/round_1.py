def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for coin, wins in data["bars"].items():
        allr=[]
        for w,b in wins.items():
            c=b["close"].astype(float).values
            allr.append(pd.Series(c).pct_change().dropna())
        mu1=pd.concat(allr).mean() if allr else 0
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            r=c.pct_change()
            sd=r.rolling(20).std()
            z=r/sd
            ts=pd.to_datetime(b["timestamp"])
            df=pd.DataFrame({"coin":coin,"win":w,"z":z,"r":r,"fc":b["forecast"].astype(float),
                "trend":b["regime_trend"],"agit":b["regime_agitation"],
                "n1":c.shift(-1)/c-1,"n2":c.shift(-2)/c-1,"n3":c.shift(-3)/c-1,"n5":c.shift(-5)/c-1,
                "dom":ts.dt.day,"dim":ts.dt.days_in_month,"year":ts.dt.year,"day":ts.dt.floor("D"),
                "vol":b["volume"].astype(float)})
            df["mu1"]=mu1
            df["volrel"]=df["vol"]/df["vol"].rolling(20).mean()
            rows.append(df)
    d=pd.concat(ignore_index=True,objs=rows)
    d["ex1"]=d["n1"]-d["mu1"]
    ra=d[(d.trend=="rising")&(d.agit=="agitated")].dropna(subset=["ex1","z"])
    out={}
    def tstat(g,col="ex1"):
        x=g.groupby("day")[col].sum(); n=g.groupby("day")[col].size()
        m=g[col].mean(); se=np.sqrt((x-n*m).pow(2).sum())/len(g)
        return pd.Series({"n":len(g),"days":g.day.nunique(),"mean_bp":m*1e4,"t":m/se if se>0 else np.nan})
    ra=ra.copy()
    ra["zq"]=pd.cut(ra["z"],[-99,-2,-1.5,-1,-0.5,0,0.5,1,2,99])
    out["by_z_bucket"]=ra.groupby("zq",observed=True).apply(tstat)
    fall=ra[ra.z<0].copy()
    out["falls_by_coin"]=fall.groupby("coin").apply(tstat)
    out["falls_by_year"]=fall.groupby("year").apply(tstat)
    for h in ["n2","n3","n5"]:
        hh=int(h[1:])
        fall["e"]=fall[h]-fall["mu1"]*hh
        s=fall.dropna(subset=["e"])
        out[f"falls_h{hh}"]=tstat(s,"e")
    fall["tom"]=np.where((fall.dom>=fall.dim)|(fall.dom<=3),"turn","other")
    out["falls_by_tom"]=fall.groupby("tom").apply(tstat)
    fall["vq"]=pd.qcut(fall["volrel"],3,labels=["lowvol","mid","highvol"])
    out["falls_by_volrel"]=fall.groupby("vq",observed=True).apply(tstat)
    ra["tom"]=np.where((ra.dom>=ra.dim)|(ra.dom<=3),"turn","other")
    out["all_ra_tom"]=ra.groupby("tom").apply(tstat)
    allb=d.dropna(subset=["ex1","z"]).copy()
    allb["tom"]=np.where((allb.dom>=allb.dim)|(allb.dom<=3),"turn","other")
    out["allregimes_tom"]=allb.groupby("tom").apply(tstat)
    allf=allb[allb.z<-1]
    out["allregimes_bigfall_by_regime"]=allf.groupby(["trend","agit"]).apply(tstat)
    return out
