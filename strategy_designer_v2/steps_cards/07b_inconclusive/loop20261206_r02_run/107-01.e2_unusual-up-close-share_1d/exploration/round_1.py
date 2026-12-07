def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=10
    bars=data["bars"]
    # drift per coin over non-overlapping grids of all windows, for several horizons
    def drift(coin,h):
        rs=[]
        for w,df in bars[coin].items():
            c=df["close"].values
            for i in range(0,len(c)-h,h):
                rs.append(c[i+h]/c[i]-1)
        return np.mean(rs) if rs else np.nan, np.std(rs,ddof=1) if len(rs)>1 else np.nan
    rows=[]
    for coin in bars:
        d={h:drift(coin,h) for h in (5,10,20)}
        for w,df in bars[coin].items():
            df=df.reset_index(drop=True)
            c=df["close"]
            up=(c.diff()>0).astype(float)
            s20=up.rolling(20).mean(); s60=up.rolling(60).mean()
            raw=s20-s60
            r20=c/c.shift(20)-1
            fc=df["forecast"].fillna(0)
            inr=(df["regime_trend"]=="rising")&(df["regime_agitation"]=="calm")
            for h in (5,10,20):
                for i in range(0,len(df)-h,h):
                    if not inr.iloc[i]: continue
                    rows.append(dict(coin=coin,w=w,h=h,i=i,ts=df["timestamp"].iloc[i],
                        fc=fc.iloc[i],raw=raw.iloc[i],s20=s20.iloc[i],r20=r20.iloc[i],
                        ex=c.iloc[i+h]/c.iloc[i]-1-d[h][0],tot=c.iloc[i+h]/c.iloc[i]-1,
                        z=(c.iloc[i+h]/c.iloc[i]-1-d[h][0])/d[h][1]))
    R=pd.DataFrame(rows)
    R["date"]=pd.to_datetime(R["ts"]).dt.floor("D")
    out={}
    def slope(sub,x="fc",y="ex"):
        sub=sub.dropna(subset=[x,y])
        g=sub.groupby("date")[[x,y]].mean()
        if len(g)<5 or g[x].std()==0: return pd.Series(dict(n=len(sub),dates=len(g),slope=np.nan,t=np.nan))
        r=stats.linregress(g[x],g[y])
        return pd.Series(dict(n=len(sub),dates=len(g),slope=r.slope,t=r.slope/r.stderr))
    out["slope by horizon (fc)"]=pd.DataFrame({h:slope(R[R.h==h]) for h in (5,10,20)}).T
    out["slope by horizon (raw share diff)"]=pd.DataFrame({h:slope(R[R.h==h],"raw") for h in (5,10,20)}).T
    out["slope by horizon (abs s20)"]=pd.DataFrame({h:slope(R[R.h==h],"s20") for h in (5,10,20)}).T
    out["slope by horizon (r20 past rise)"]=pd.DataFrame({h:slope(R[R.h==h],"r20") for h in (5,10,20)}).T
    T=R[R.h==10].copy()
    out["h10 by coin"]=T.groupby("coin").apply(lambda s:slope(s))
    T["yr"]=pd.to_datetime(T["ts"]).dt.year
    out["h10 by year"]=T.groupby("yr").apply(lambda s:slope(s))
    T["q"]=pd.qcut(T["raw"].rank(method="first"),5,labels=False)
    out["h10 by raw quintile"]=T.groupby("q").agg(n=("ex","size"),raw=("raw","mean"),fc=("fc","mean"),ex=("ex","mean"),tot=("tot","mean"),r20=("r20","mean"))
    T["fcpos"]=T.fc>0
    out["h10 fc>0 vs 0"]=T.groupby("fcpos").agg(n=("ex","size"),ex=("ex","mean"),tot=("tot","mean"),r20=("r20","mean"))
    # multiple regression raw + r20, case level
    S=T.dropna(subset=["raw","r20","ex"])
    X=np.column_stack([np.ones(len(S)),S.raw,S.r20]); b,res,_,_=np.linalg.lstsq(X,S.ex,rcond=None)
    e=S.ex-X@b; s2=(e**2).sum()/(len(S)-3); cov=s2*np.linalg.inv(X.T@X)
    out["h10 ex ~ raw + r20 (case level)"]=pd.DataFrame({"b":b,"t":b/np.sqrt(np.diag(cov))},index=["const","raw","r20"])
    return out
