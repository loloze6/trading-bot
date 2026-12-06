def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    drift={}
    for coin,ws in data["bars"].items():
        for h in (1,3,5,10):
            rr=[]
            for w,b in ws.items():
                c=b["close"].values
                idx=np.arange(0,len(c)-h,h)
                rr+=list(c[idx+h]/c[idx]-1)
            drift[(coin,h)]=(np.mean(rr),np.std(rr))
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            rng=(b["high"]-b["low"])
            ratio=rng/rng.rolling(20).mean()
            ret1=b["close"].pct_change()
            for h in (1,3,5,10):
                fr=b["close"].shift(-h)/b["close"]-1
                grid=(np.arange(len(b))%h==0)
                d=pd.DataFrame({"coin":coin,"w":w,"h":h,"ratio":ratio,"ret1":ret1,"fr":fr,"grid":grid,
                    "tr":b["regime_trend"],"ag":b["regime_agitation"],"year":pd.to_datetime(b["timestamp"]).dt.year,
                    "pos":np.arange(len(b))})
                rows.append(d)
    df=pd.concat(rows)
    df=df.dropna(subset=["ratio","fr","ret1"])
    df["ex"]=df.apply(lambda r:r.fr-drift[(r.coin,r.h)][0],axis=1)
    df=df[df.grid]
    cc=df[(df.tr=="choppy")&(df.ag=="calm")].copy()
    cc["wbin"]=pd.qcut(cc.ratio,4,labels=["q1n","q2","q3","q4w"])
    cc["dir"]=np.where(cc.ret1<0,"down","up")
    def summ(g):
        return pd.Series({"n":len(g),"mean_ex%":100*g.ex.mean(),"t":g.ex.mean()/(g.ex.std()/np.sqrt(len(g))) if len(g)>2 else np.nan})
    out={}
    out["cc width x dir x h"]=cc.groupby(["h","dir","wbin"]).apply(summ)
    out["cc all by h"]=cc.groupby("h").apply(summ)
    cd=cc[(cc.dir=="down")&(cc.ratio>=1)]
    out["wide down by coin h3"]=cd[cd.h==3].groupby("coin").apply(summ)
    out["wide down by year h3"]=cd[cd.h==3].groupby("year").apply(summ)
    cs=cc.copy(); 
    out["corr ratio vs ex by h (spearman)"]=cc.groupby("h").apply(lambda g:pd.Series({"rho":stats.spearmanr(g.ratio,g.ex)[0],"n":len(g)}))
    out["corr ret1 vs ex by h"]=cc.groupby("h").apply(lambda g:pd.Series({"rho":stats.spearmanr(g.ret1,g.ex)[0],"n":len(g)}))
    # ret1 size bins
    cc["rbin"]=pd.qcut(cc.ret1,5,labels=["bigdown","down","flat","up","bigup"])
    out["cc ret1 bins x h"]=cc.groupby(["h","rbin"]).apply(summ)
    # all regimes, wide down h3
    alld=df[(df.ret1<0)&(df.ratio>=1)]
    out["wide down h3 by regime"]=alld[alld.h==3].groupby(["tr","ag"]).apply(summ)
    return out
