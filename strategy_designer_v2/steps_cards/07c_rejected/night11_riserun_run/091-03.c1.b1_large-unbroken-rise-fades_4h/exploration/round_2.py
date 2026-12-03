def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float).values
            n=len(c)
            r=np.r_[np.nan,c[1:]/c[:-1]-1]
            up=r>0
            streak=np.zeros(n,int)
            for i in range(1,n):
                if up[i]: streak[i]=streak[i-1]+1
            gain=np.array([c[i]/c[i-streak[i]]-1 if streak[i]>0 else 0.0 for i in range(n)])
            mabs=pd.Series(np.abs(r)).rolling(180,min_periods=45).mean().values
            sd=pd.Series(r).rolling(180,min_periods=45).std().values
            vol30=pd.Series(r).rolling(180,min_periods=90).std()
            volrank=vol30.expanding(min_periods=180).rank(pct=True).values
            ret6p=np.r_[np.full(6,np.nan),c[6:]/c[:-6]-1]
            ret18p=np.r_[np.full(18,np.nan),c[18:]/c[:-18]-1]
            ts=pd.to_datetime(b["timestamp"])
            for h in (6,12,18):
                for i in range(0,n-h,h):
                    rows.append(dict(coin=coin,w=w,h=h,fwd=c[i+h]/c[i]-1,streak=streak[i],gain=gain[i],
                        gz=gain[i]/mabs[i] if mabs[i]>0 else np.nan,fall=(b["regime"].iloc[i]=="unknown"),
                        r6z=ret6p[i]/(sd[i]*np.sqrt(6)) if sd[i]>0 else np.nan,
                        r18z=ret18p[i]/(sd[i]*np.sqrt(18)) if sd[i]>0 else np.nan,
                        r1z=r[i]/sd[i] if sd[i]>0 else np.nan,
                        vr=volrank[i],year=ts.iloc[i].year,day=ts.iloc[i].floor("D")))
    d=pd.DataFrame(rows)
    d["drift"]=d.groupby(["coin","h"])["fwd"].transform("mean")
    d["uns"]=-(d["fwd"]-d["drift"])
    def slope(g,x):
        g=g.dropna(subset=[x,"uns"])
        if len(g)<30: return pd.Series(dict(n=len(g),slope_bp=np.nan,t=np.nan))
        X=g[x].values; y=g["uns"].values
        Xc=X-X.mean(); b=(Xc*(y-y.mean())).sum()/(Xc**2).sum()
        e=y-y.mean()-b*Xc
        s=pd.Series(Xc*e).groupby(g["day"].values).sum()
        se=np.sqrt((s**2).sum())/(Xc**2).sum()
        return pd.Series(dict(n=len(g),days=g.day.nunique(),slope_bp=1e4*b,t=b/se))
    def st(g):
        s=g.groupby("day")["uns"].apply(lambda x:(x-g["uns"].mean()).sum())
        se=np.sqrt((s**2).sum())/len(g)
        return pd.Series(dict(n=len(g),days=len(s),mean_pct=100*g.uns.mean(),t=g.uns.mean()/se))
    out={}
    f=d[d.fall]
    res=[]
    for h in (6,12,18):
        for x in ("gz","r1z","r6z","r18z"):
            sub=f[f.h==h]
            if x=="gz": sub=sub[sub.streak>0]
            s=slope(sub,x); s["h"]=h; s["x"]=x; res.append(s)
    out["fall_slopes"]=pd.DataFrame(res).set_index(["h","x"]).round(3)
    nf=d[~d.fall]; res=[]
    for h in (6,18):
        for x in ("gz","r6z","r18z"):
            sub=nf[nf.h==h]
            if x=="gz": sub=sub[sub.streak>0]
            s=slope(sub,x); s["h"]=h; s["x"]=x; res.append(s)
    out["notfall_slopes"]=pd.DataFrame(res).set_index(["h","x"]).round(3)
    g6=f[f.h==6].copy()
    g6["q"]=pd.qcut(g6.r6z.rank(method="first"),5,labels=False)
    out["fall_h6_r6z_quint"]=g6.groupby("q").apply(st).round(3)
    g6["agit"]=np.where(g6.vr>0.5,"agit","calm")
    out["fall_h6_r6z_slope_by_agit"]=g6.groupby("agit").apply(lambda g:slope(g,"r6z")).round(3)
    out["fall_h6_r6z_slope_by_year"]=g6.groupby("year").apply(lambda g:slope(g,"r6z")).round(3)
    out["fall_h6_r6z_slope_by_coin"]=g6.groupby("coin").apply(lambda g:slope(g,"r6z")).round(3)
    pos=g6[g6.r6z>0]
    out["fall_h6_rises_only_slope"]=slope(pos,"r6z").round(3).to_frame("v")
    return out
