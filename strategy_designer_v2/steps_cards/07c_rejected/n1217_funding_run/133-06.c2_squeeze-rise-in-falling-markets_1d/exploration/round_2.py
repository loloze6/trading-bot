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
            gap=(prior-f)
            z=gap/sd
            r1=c/c.shift(1)-1
            n=len(b)
            for h in (1,3,5,10):
                fr=c.shift(-h)/c-1
                for i in range(0,n,h):
                    rows.append(dict(coin=coin,w=w,h=h,day=str(b["timestamp"].iloc[i])[:10],
                        fwd=fr.iloc[i],gapz=z.iloc[i],gap=gap.iloc[i],fund=f.iloc[i],r1=r1.iloc[i],
                        trend=b["regime_trend"].iloc[i],agit=b["regime_agitation"].iloc[i]))
    d=pd.DataFrame(rows).dropna(subset=["fwd"])
    d["drift"]=d.groupby(["coin","h"])["fwd"].transform("mean")
    d["ex"]=d["fwd"]-d["drift"]
    out={}
    def summ(g):
        g=g.dropna(subset=["ex"]); n=len(g)
        res=dict(n=n,days=np.nan,mean_pct=np.nan,t=np.nan)
        if n<5: return pd.Series(res)
        m=g["ex"].mean()
        dd=g.groupby("day")["ex"].sum(); cnt=g.groupby("day").size()
        G=len(dd)
        se=np.sqrt(G/(G-1)*((dd-cnt*m)**2).sum())/n if G>1 else np.nan
        res.update(days=G,mean_pct=100*m,t=m/se if se and se>0 else np.nan)
        return pd.Series(res)
    def safe(name,fn):
        try: out[name]=fn()
        except Exception as e: out[name]=f"err {type(e).__name__}: {e}"[:200]
    dz=d.dropna(subset=["gapz"]).copy()
    dz["zq"]=dz.groupby("h")["gapz"].transform(lambda x: pd.qcut(x,5,labels=False,duplicates="drop"))
    dz["up1"]=dz["r1"]>0
    tr=dz[dz.trend.isin(["falling","rising","choppy"])]
    safe("h3 by trend,zq (zq4 = funding most below avg)", lambda: tr[tr.h==3].groupby(["trend","zq"]).apply(summ).round(3))
    safe("h10 by trend,zq", lambda: tr[tr.h==10].groupby(["trend","zq"]).apply(summ).round(3))
    safe("all regimes by h,zq", lambda: dz.groupby(["h","zq"]).apply(summ).round(3))
    def corr(g):
        g=g.dropna(subset=["ex","gapz"])
        if len(g)<20: return pd.Series(dict(n=len(g),rho=np.nan,p=np.nan))
        r,p=stats.spearmanr(g["gapz"],g["ex"]); return pd.Series(dict(n=len(g),rho=r,p=p))
    safe("spearman gapz-ex by h,trend", lambda: tr.groupby(["h","trend"]).apply(corr).round(3))
    safe("spearman by h,up1 (all)", lambda: dz.groupby(["h","up1"]).apply(corr).round(3))
    safe("spearman by coin h3", lambda: dz[dz.h==3].groupby("coin").apply(corr).round(3))
    safe("spearman by window h3", lambda: dz[dz.h==3].groupby("w").apply(corr).round(3))
    f_=dz[dz.trend=="falling"]
    safe("falling: up1 x funding below(gap>0) by h", lambda: f_.groupby(["h","up1",f_.gap>0]).apply(summ).round(3))
    safe("falling: plan situation by agit, h3", lambda: f_[(f_.h==3)&f_.up1&(f_.gap>0)].groupby("agit").apply(summ).round(3))
    safe("falling: plan situation by year h3", lambda: f_[(f_.h==3)&f_.up1&(f_.gap>0)].assign(y=lambda x:x.day.str[:4]).groupby("y").apply(summ).round(3))
    safe("falling: funding above avg (gap<0) by zq h3,h10", lambda: f_[f_.h.isin([3,10])].groupby(["h","zq"]).apply(summ).round(3))
    return out
