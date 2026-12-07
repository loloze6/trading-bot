def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars=data["bars"]
    def drift(coin,h):
        rs=[]
        for w,df in bars[coin].items():
            c=df["close"].values
            for i in range(0,len(c)-h,h):
                rs.append(c[i+h]/c[i]-1)
        return np.mean(rs)
    rows=[]
    for coin in bars:
        for h in (5,10):
            d=drift(coin,h)
            for w,df in bars[coin].items():
                df=df.reset_index(drop=True)
                c=df["close"]
                lr=np.log(c).diff()
                up=(c.diff()>0).astype(float).where(c.diff().notna())
                s20=up.rolling(20).mean(); s60=up.rolling(60).mean()
                r20=c/c.shift(20)-1
                vol20=lr.rolling(20).std()
                eff=np.log(c/c.shift(20))/(vol20*np.sqrt(20))
                fc=df["forecast"].fillna(0)
                inr=(df["regime_trend"]=="rising")&(df["regime_agitation"]=="calm")
                for i in range(0,len(df)-h,h):
                    if not inr.iloc[i]: continue
                    rows.append(dict(coin=coin,w=w,h=h,ts=df["timestamp"].iloc[i],fc=fc.iloc[i],
                        raw=s20.iloc[i]-s60.iloc[i],s20=s20.iloc[i],r20=r20.iloc[i],eff=eff.iloc[i],
                        vol=vol20.iloc[i],ex=c.iloc[i+h]/c.iloc[i]-1-d))
    R=pd.DataFrame(rows)
    R["date"]=pd.to_datetime(R["ts"]).dt.floor("D"); R["yr"]=R["date"].dt.year
    out={}
    def multi(sub,xs,y="ex"):
        sub=sub.dropna(subset=xs+[y])
        g=sub.groupby("date")[xs+[y]].mean()
        X=np.column_stack([np.ones(len(g))]+[g[x] for x in xs]); yy=g[y].values
        b=np.linalg.lstsq(X,yy,rcond=None)[0]; e=yy-X@b
        cov=(e**2).sum()/(len(g)-X.shape[1])*np.linalg.inv(X.T@X)
        return pd.DataFrame({"b":b,"t":b/np.sqrt(np.diag(cov)),"dates":len(g),"cases":len(sub)},index=["const"]+xs)
    for h in (5,10):
        S=R[R.h==h].copy()
        lo,hi=S.ex.quantile([0.02,0.98])
        S["exw"]=S.ex.clip(lo,hi)
        out[f"h{h} ex~eff+r20"]=multi(S,["eff","r20"])
        out[f"h{h} ex~eff+r20 winsorised"]=multi(S,["eff","r20"],"exw")
        out[f"h{h} ex~fc winsorised"]=multi(S,["fc"],"exw")
        out[f"h{h} ex~eff winsorised"]=multi(S,["eff"],"exw")
        out[f"h{h} ex~eff no XRP"]=multi(S[S.coin!="XRPUSD"],["eff"])
        out[f"h{h} ex~fc no XRP"]=multi(S[S.coin!="XRPUSD"],["fc"])
        S=S.dropna(subset=["eff"])
        S["q"]=pd.qcut(S.eff.rank(method="first"),4,labels=False)
        out[f"h{h} by eff quartile"]=S.groupby("q").agg(n=("ex","size"),eff=("eff","mean"),r20=("r20","mean"),s20=("s20","mean"),ex=("ex","mean"),exmed=("ex","median"),exw=("exw","mean"))
    T=R[R.h==5].dropna(subset=["eff"])
    out["h5 eff slope by coin"]=T.groupby("coin").apply(lambda s: pd.Series(dict(n=len(s),t=(lambda r:r.slope/r.stderr)(stats.linregress(s.eff,s.ex)) if len(s)>4 else np.nan)))
    out["h5 eff slope by year"]=T.groupby("yr").apply(lambda s: pd.Series(dict(n=len(s),t=(lambda r:r.slope/r.stderr)(stats.linregress(s.eff,s.ex)) if len(s)>4 else np.nan)))
    out["corr eff s20 r20 raw"]=T[["eff","s20","r20","raw"]].corr()
    return out
