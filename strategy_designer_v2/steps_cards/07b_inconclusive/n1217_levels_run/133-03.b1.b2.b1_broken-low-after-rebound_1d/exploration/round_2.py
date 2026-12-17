def explore(data):
    import pandas as pd, numpy as np
    out={}
    def build(H):
        rows=[]
        for coin,wins in data["bars"].items():
            for w,b in wins.items():
                b=b.reset_index(drop=True)
                c=b["close"].values
                low20=b["low"].rolling(20,min_periods=20).min().values
                n=len(b)
                for i in range(0,n-H,H):
                    rows.append(dict(coin=coin,win=w,ts=b["timestamp"].iloc[i],r=c[i+H]/c[i]-1,
                                     fc=b["forecast"].iloc[i],ag=b["regime_agitation"].iloc[i],
                                     tr=b["regime_trend"].iloc[i],
                                     h=c[i]/low20[i]-1 if not np.isnan(low20[i]) else np.nan))
        d=pd.DataFrame(rows)
        drift=d.groupby("coin")["r"].mean()
        d["ex"]=-(d["r"]-d["coin"].map(drift)); d["tot"]=-d["r"]
        d["day"]=pd.to_datetime(d["ts"]).dt.floor("D")
        return d
    def tstat(g):
        s=g.groupby("day")["ex"].sum(); n=len(s)
        t=g["ex"].sum()/n/(s.std(ddof=1)/np.sqrt(n)) if n>2 else np.nan
        return pd.Series(dict(n=len(g),days=n,mean=g["ex"].mean(),tot=g["tot"].mean(),t=t))
    res={}
    for H in [5,10,20]:
        d=build(H); c=d[d.fc<0].copy()
        res[f"{H}d all"]=tstat(c)
        res[f"{H}d calm"]=tstat(c[c.ag=="calm"])
        res[f"{H}d not calm"]=tstat(c[c.ag!="calm"])
        med=c["h"].median()
        res[f"{H}d raw h upper half"]=tstat(c[c.h>med])
        res[f"{H}d raw h lower half"]=tstat(c[c.h<=med])
        cc=c[c.ag=="calm"]; m2=cc["h"].median()
        res[f"{H}d calm upper h"]=tstat(cc[cc.h>m2])
        res[f"{H}d calm lower h"]=tstat(cc[cc.h<=m2])
    out["by horizon and split"]=pd.DataFrame(res).T
    d=build(10); c=d[d.fc<0].copy()
    out["spearman |fc| vs raw h"]=float(c["fc"].abs().corr(c["h"],method="spearman"))
    out["spearman raw h vs ex"]=float(c["h"].corr(c["ex"],method="spearman"))
    out["spearman |fc| vs ex"]=float(c["fc"].abs().corr(c["ex"],method="spearman"))
    cc=c[c.ag=="calm"]
    out["calm: spearman raw h vs ex"]=float(cc["h"].corr(cc["ex"],method="spearman"))
    out["calm by coin"]=cc.groupby("coin").apply(tstat)
    out["calm by year"]=cc.groupby(pd.to_datetime(cc["ts"]).dt.year).apply(tstat)
    return out
