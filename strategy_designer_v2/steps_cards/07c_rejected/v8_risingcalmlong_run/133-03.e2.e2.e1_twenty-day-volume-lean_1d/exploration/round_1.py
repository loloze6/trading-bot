def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].values; v=b["volume"].values
            up=(b["close"]>b["close"].shift(1)); dn=(b["close"]<b["close"].shift(1))
            vu=(b["volume"].where(up)).rolling(20,min_periods=5).mean()
            vd=(b["volume"].where(dn)).rolling(20,min_periods=5).mean()
            lean=np.log(vu/vd)
            dev=lean-lean.shift(1).rolling(60,min_periods=30).mean()
            r20=b["close"]/b["close"].shift(20)-1
            rc=(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")
            yr=pd.to_datetime(b["timestamp"]).dt.year
            for h in (1,5,10,20):
                for i in range(0,len(b)-h,h):
                    rows.append(dict(coin=coin,w=w,h=h,yr=yr[i],rc=rc[i],fc=b["forecast"][i],
                        lean=lean[i],dev=dev[i],r20=r20[i],ret=c[i+h]/c[i]-1,
                        day=str(b["timestamp"][i])[:10]))
    d=pd.DataFrame(rows)
    d["drift"]=d.groupby(["coin","h"])["ret"].transform("mean")
    d["ex"]=d["ret"]-d["drift"]
    r=d[d.rc]
    def summ(g):
        x=g["ex"].dropna()
        return pd.Series(dict(n=len(x),mean_ex=x.mean(),t=x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>2 else np.nan,mean_tot=g["ret"].mean()))
    out={}
    out["fc>0 vs 0 by h"]=r.groupby(["h",r.fc>0]).apply(summ)
    r5=r[r.h==5].copy()
    for col in ["lean","dev","r20"]:
        x=r5.dropna(subset=[col]).copy()
        x["q"]=pd.qcut(x[col],5,labels=False)
        out[f"h5 quintile {col}"]=x.groupby("q").apply(summ)
    for h in (1,10,20):
        x=r[r.h==h].dropna(subset=["dev"]).copy(); x["q"]=pd.qcut(x["dev"],5,labels=False)
        out[f"h{h} quintile dev"]=x.groupby("q").apply(summ)
        x=r[r.h==h].dropna(subset=["lean"]).copy(); x["q"]=pd.qcut(x["lean"],5,labels=False)
        out[f"h{h} quintile lean"]=x.groupby("q").apply(summ)
    out["h5 by coin fc>0"]=r5[r5.fc>0].groupby("coin").apply(summ)
    out["h5 by year fc>0"]=r5[r5.fc>0].groupby("yr").apply(summ)
    out["h5 by year all rc"]=r5.groupby("yr").apply(summ)
    x=r5[r5.fc>0].dropna(subset=["fc","ex"])
    out["h5 corr fc ex (fc>0)"]=float(stats.spearmanr(x.fc,x.ex)[0])
    x=r5.dropna(subset=["dev","ex"])
    out["h5 corr dev ex all rc"]=float(stats.spearmanr(x.dev,x.ex)[0])
    return out
