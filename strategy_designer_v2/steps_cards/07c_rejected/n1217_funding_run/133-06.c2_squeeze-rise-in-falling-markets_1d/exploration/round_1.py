def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].astype(float); f=b["funding_rate"].astype(float)
            prior=f.shift(1).rolling(90,min_periods=30).mean()
            sd=f.shift(1).rolling(90,min_periods=30).std()
            gap=(prior-f)            # positive = funding below its average
            z=gap/sd
            r1=c/c.shift(1)-1
            r5=c/c.shift(5)-1
            n=len(b)
            for h in (1,3,5,10):
                fr=c.shift(-h)/c-1
                for i in range(0,n,h):
                    rows.append(dict(coin=coin,w=w,h=h,i=i,day=str(b["timestamp"].iloc[i])[:10],
                        fwd=fr.iloc[i],gapz=z.iloc[i],gap=gap.iloc[i],fund=f.iloc[i],r1=r1.iloc[i],r5=r5.iloc[i],
                        trend=b["regime_trend"].iloc[i],agit=b["regime_agitation"].iloc[i]))
    d=pd.DataFrame(rows).dropna(subset=["fwd"])
    d["drift"]=d.groupby(["coin","h"])["fwd"].transform("mean")
    d["ex"]=d["fwd"]-d["drift"]
    out={}
    def summ(g):
        g=g.dropna(subset=["ex"])
        n=len(g)
        if n<5: return pd.Series(dict(n=n))
        dd=g.groupby("day")["ex"].sum(); m=g["ex"].mean()
        se=np.sqrt(len(dd)/(len(dd)-1)*((dd-g.groupby("day").size()*m)**2).sum())/n
        return pd.Series(dict(n=n,days=len(dd),mean_pct=100*m,t=m/se if se>0 else np.nan))
    dz=d.dropna(subset=["gapz"]).copy()
    dz["zq"]=pd.qcut(dz["gapz"],5,labels=False,duplicates="drop")
    out["by_h_trend_zquint (z>0 = funding below avg)"]=dz.groupby(["h","trend","zq"]).apply(summ).reset_index().query("trend in ['falling','rising','choppy']").pivot_table(index=["h","zq"],columns="trend",values="t")
    out["mean_pct by h,trend,zq"]=dz.groupby(["h","trend","zq"]).apply(summ).reset_index().query("trend in ['falling','rising','choppy']").pivot_table(index=["h","zq"],columns="trend",values="mean_pct")
    # correlation of ex with gapz by h, trend, r1 sign
    def corr(g):
        g=g.dropna(subset=["ex","gapz"])
        if len(g)<20: return pd.Series(dict(n=len(g)))
        r,p=stats.spearmanr(g["gapz"],g["ex"]); return pd.Series(dict(n=len(g),rho=r,p=p))
    dz["up1"]=dz["r1"]>0
    out["spearman gapz-ex by h,trend,up1"]=dz.groupby(["h","trend","up1"]).apply(corr)
    out["spearman by coin h3"]=dz[dz.h==3].groupby("coin").apply(corr)
    out["spearman by window h3"]=dz[dz.h==3].groupby("w").apply(corr)
    # the plan's situation in falling: up1 & gap>0, by h and side
    s=dz[(dz.trend=="falling")&(dz.r1>0)&(dz.gap>0)]
    out["plan situation falling by h"]=s.groupby("h").apply(summ)
    s2=dz[(dz.trend=="falling")&(dz.r1<=0)&(dz.gap>0)]
    out["falling, down day, funding below by h"]=s2.groupby("h").apply(summ)
    s3=dz[(dz.trend=="falling")&(dz.gap<0)]
    out["falling, funding above avg by h"]=s3.groupby(["h","up1"]).apply(summ)
    return out
