def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.copy()
            b["ts"]=pd.to_datetime(b["timestamp"])
            c=b["close"].astype(float)
            b["r"]=c.pct_change()
            b["sd20"]=b["r"].rolling(20).std()
            b["z"]=(-b["r"]/b["sd20"]).clip(lower=0)
            for h in (1,2,3,5):
                b[f"f{h}"]=c.shift(-h)/c-1
            b["pos"]=np.arange(len(b))
            b["coin"]=coin; b["win"]=w
            b["dom"]=b["ts"].dt.day
            b["dim"]=b["ts"].dt.days_in_month
            b["year"]=b["ts"].dt.year
            b["vol_rel"]=b["volume"]/b["volume"].rolling(20).median()
            rows.append(b[["ts","coin","win","r","z","forecast","f1","f2","f3","f5","pos","dom","dim","year","regime_trend","regime_agitation","vol_rel"]])
    d=pd.concat(rows,ignore_index=True)
    for h in (1,2,3,5):
        d[f"x{h}"]=d[f"f{h}"]-d.groupby("coin")["f1"].transform("mean")*h
    out={}
    act=d[(d.regime_trend=="rising")&(d.forecast>0)&d.f1.notna()].copy()
    def ct(s,days):
        g=s.groupby(days).sum(); n=s.groupby(days).size()
        m=s.mean(); dev=(s-m).groupby(days).sum()
        se=np.sqrt((dev**2).sum())/len(s)
        return m, m/se if se>0 else np.nan, len(s), days.nunique()
    def summ(df,col="x1"):
        df=df[df[col].notna()]
        if len(df)<10: return pd.Series({"mean%":np.nan,"t":np.nan,"n":len(df),"days":0})
        m,t,n,nd=ct(df[col],df.ts.dt.normalize())
        return pd.Series({"mean%":m*100,"t":t,"n":n,"days":nd})
    out["by agitation"]=act.groupby("regime_agitation").apply(summ)
    act["zq"]=pd.qcut(act.z.rank(method="first"),5,labels=False)
    out["by z quintile"]=act.groupby("zq").apply(lambda g: pd.concat([summ(g),pd.Series({"zmean":g.z.mean()})]))
    out["by coin"]=act.groupby("coin").apply(summ)
    out["by window"]=act.groupby("win").apply(summ)
    out["by year"]=act.groupby("year").apply(summ)
    hs={}
    for h in (1,2,3,5):
        g=d[(d.regime_trend=="rising")&(d.forecast>0)&(d.pos%h==0)]
        hs[f"h{h}"]=summ(g,f"x{h}")
    out["horizons gridded"]=pd.DataFrame(hs).T
    act["tom"]=np.where((act.dom>=act.dim)|(act.dom<=3),"turn","other")
    out["by turn of month"]=act.groupby("tom").apply(summ)
    allr=d[(d.regime_trend=="rising")&d.f1.notna()].copy()
    allr["tom"]=np.where((allr.dom>=allr.dim)|(allr.dom<=3),"turn","other")
    out["all rising bars by tom"]=allr.groupby("tom").apply(summ)
    allr["zq"]=np.where(allr.forecast>0,"down","up/flat")
    out["all rising: down vs up day"]=allr.groupby("zq").apply(summ)
    act["volhi"]=np.where(act.vol_rel>1.5,"heavy","normal")
    out["by volume"]=act.groupby("volhi").apply(summ)
    return out
