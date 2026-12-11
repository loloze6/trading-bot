def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin, ws in data["bars"].items():
        for w, df in ws.items():
            d=df.reset_index(drop=True).copy()
            c=d["close"].astype(float)
            r=c.pct_change()
            vol=r.rolling(30,min_periods=20).std()
            hi=c.rolling(90,min_periods=20).max()
            age=c.rolling(90,min_periods=20).apply(lambda x: len(x)-1-np.argmax(x),raw=True)
            depth=-(c/hi-1)/vol
            speed=depth/age.replace(0,np.nan)
            r10=-(c/c.shift(10)-1)/(vol*np.sqrt(10))
            r20=-(c/c.shift(20)-1)/(vol*np.sqrt(20))
            fa=(d["regime_trend"]=="falling")&(d["regime_agitation"]=="agitated")
            for h in (3,5,10):
                fwd=c.shift(-h)/c-1
                for i in range(0,len(d),h):
                    if np.isnan(fwd.iloc[i]): continue
                    rows.append(dict(coin=coin,w=w,h=h,year=pd.Timestamp(d["timestamp"].iloc[i]).year,
                        ts=d["timestamp"].iloc[i],fa=bool(fa.iloc[i]),fwd=fwd.iloc[i],
                        depth=depth.iloc[i],age=age.iloc[i],speed=speed.iloc[i],
                        r10=r10.iloc[i],r20=r20.iloc[i],fc=d["forecast"].iloc[i]))
    X=pd.DataFrame(rows)
    X["mu"]=X.groupby(["coin","h"])["fwd"].transform("mean")
    X["ex"]=X["fwd"]-X["mu"]
    F=X[X.fa].copy()
    def slope(g,v):
        g=g.dropna(subset=[v,"ex"])
        if len(g)<8: return pd.Series(dict(n=len(g),days=np.nan,slope=np.nan,t=np.nan))
        x=g[v].values-g[v].mean(); y=g["ex"].values-g["ex"].mean()
        b=(x*y).sum()/(x*x).sum()
        e=y-b*x
        s=pd.Series(x*e).groupby(g["ts"].values).sum()
        G=len(s)
        se=np.sqrt((s**2).sum()*G/(G-1))/(x*x).sum()
        return pd.Series(dict(n=len(g),days=G,slope=b,t=b/se))
    out={}
    res=[]
    for h in (3,5,10):
        for v in ["depth","speed","age","fc","r10","r20"]:
            s=slope(F[F.h==h],v); s["h"]=h; s["var"]=v; res.append(s)
    out["FA_slopes"]=pd.DataFrame(res).set_index(["h","var"])
    res=[]
    for h in (3,5,10):
        for v in ["depth","r10","r20"]:
            s=slope(X[(X.h==h)&(~X.fa)],v); s["h"]=h; s["var"]=v; res.append(s)
    out["notFA_slopes"]=pd.DataFrame(res).set_index(["h","var"])
    G=F.dropna(subset=["age","depth"]).copy()
    G["old"]=G["age"]>G.groupby("h")["age"].transform("median")
    res=[]
    for (h,o),g in G.groupby(["h","old"]):
        s=slope(g,"depth"); s["h"]=h; s["old"]=o; s["mean_age"]=g["age"].mean(); s["mean_ex"]=g["ex"].mean(); res.append(s)
    out["FA_depth_slope_young_vs_old"]=pd.DataFrame(res).set_index(["h","old"])
    res=[]
    for (h,cn),g in F.groupby(["h","coin"]):
        s=slope(g,"depth"); s["h"]=h; s["coin"]=cn; res.append(s)
    out["FA_depth_slope_by_coin"]=pd.DataFrame(res).set_index(["h","coin"])
    res=[]
    for (h,y),g in F.groupby(["h","year"]):
        s=slope(g,"depth"); s["h"]=h; s["year"]=y; res.append(s)
    out["FA_depth_slope_by_year"]=pd.DataFrame(res).set_index(["h","year"])
    out["FA_desc"]=F[F.h==5][["depth","age","speed","fc","r10","r20"]].describe().T
    out["FA_corr"]=F[F.h==5][["depth","age","speed","fc","r10","r20"]].corr()
    return out
