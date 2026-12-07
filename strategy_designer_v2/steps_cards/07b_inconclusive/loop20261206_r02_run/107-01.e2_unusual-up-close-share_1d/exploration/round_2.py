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
                # steadiness given rise: share of the 20-day log rise made by up days vs. r20; and rise per unit of daily swing
                vol20=lr.rolling(20).std()
                eff=np.log(c/c.shift(20))/(vol20*np.sqrt(20))
                fc=df["forecast"].fillna(0)
                inr=(df["regime_trend"]=="rising")&(df["regime_agitation"]=="calm")
                for i in range(0,len(df)-h,h):
                    if not inr.iloc[i]: continue
                    rows.append(dict(coin=coin,w=w,h=h,ts=df["timestamp"].iloc[i],fc=fc.iloc[i],
                        raw=s20.iloc[i]-s60.iloc[i],s20=s20.iloc[i],r20=r20.iloc[i],eff=eff.iloc[i],
                        ex=c.iloc[i+h]/c.iloc[i]-1-d))
    R=pd.DataFrame(rows)
    R["date"]=pd.to_datetime(R["ts"]).dt.floor("D"); R["yr"]=R["date"].dt.year
    out={}
    def multi(sub,xs):
        sub=sub.dropna(subset=xs+["ex"])
        g=sub.groupby("date")[xs+["ex"]].mean()
        X=np.column_stack([np.ones(len(g))]+[g[x] for x in xs]); y=g.ex.values
        b=np.linalg.lstsq(X,y,rcond=None)[0]; e=y-X@b
        cov=(e**2).sum()/(len(g)-X.shape[1])*np.linalg.inv(X.T@X)
        return pd.DataFrame({"b":b,"t":b/np.sqrt(np.diag(cov)),"dates":len(g),"cases":len(sub)},index=["const"]+xs)
    for h in (5,10):
        S=R[R.h==h]
        out[f"h{h} pooled ex~s20+r20"]=multi(S,["s20","r20"])
        out[f"h{h} pooled ex~fc+r20"]=multi(S,["fc","r20"])
        out[f"h{h} pooled ex~eff"]=multi(S,["eff"])
        S=S.dropna(subset=["s20","r20"]).copy()
        S["r20t"]=pd.qcut(S.r20.rank(method="first"),3,labels=False)
        out[f"h{h} s20 slope within r20 tercile"]=S.groupby("r20t").apply(lambda s: pd.Series(dict(n=len(s),r20=s.r20.mean(),
            slope=stats.linregress(s.s20,s.ex).slope, t=stats.linregress(s.s20,s.ex).slope/stats.linregress(s.s20,s.ex).stderr)))
        S["s20h"]=S.groupby("r20t")["s20"].transform(lambda x:(x>x.median()).astype(int))
        out[f"h{h} ex by r20 tercile x s20 high"]=S.groupby(["r20t","s20h"]).agg(n=("ex","size"),s20=("s20","mean"),r20=("r20","mean"),ex=("ex","mean"))
    T=R[R.h==10].dropna(subset=["r20"]).copy()
    top=T[T.r20>=T.r20.quantile(0.8)]
    out["h10 top r20 quintile by coin"]=top.groupby("coin").agg(n=("ex","size"),ex=("ex","mean"))
    out["h10 top r20 quintile by year"]=top.groupby("yr").agg(n=("ex","size"),ex=("ex","mean"),dates=("date","nunique"))
    return out
