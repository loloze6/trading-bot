import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows=[]; drift={}
    for coin,ws in data["bars"].items():
        rs=[]
        for w,b in ws.items():
            c=b["close"].values
            idx=np.arange(0,len(c)-2,2)
            rs+=list(c[idx+2]/c[idx]-1)
        drift[coin]=np.mean(rs) if rs else np.nan
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"]; r=c.pct_change()
            sd=r.rolling(30).std()
            tc=b["trade_count"].astype(float)
            size=b["volume"]/tc.replace(0,np.nan)
            cnt_x=tc/tc.shift(1).rolling(30).mean()-1
            size_x=1-size/size.rolling(30).mean()
            zr=-r/sd
            f=b["forecast"].fillna(0); fp=f.shift(1).fillna(0)
            fwd=c.shift(-2)/c-1
            sig=(f>=2)&((f-fp)>=2)
            n=len(b)
            for i in np.where(sig.values)[0]:
                if i+2>=n: continue
                rows.append(dict(coin=coin,w=w,cell=i//2,i=i,day=str(b["timestamp"].iloc[i])[:10],
                    year=str(b["timestamp"].iloc[i])[:4],f=f.iloc[i],zr=zr.iloc[i],cx=cnt_x.iloc[i],sx=size_x.iloc[i],
                    ret=fwd.iloc[i],ret1=c.iloc[i+1]/c.iloc[i]-1,
                    ret5=(c.iloc[i+5]/c.iloc[i]-1) if i+5<n else np.nan,
                    trend=b["regime_trend"].iloc[i],ag=b["regime_agitation"].iloc[i]))
    d=pd.DataFrame(rows)
    d=d.sort_values("i").groupby(["coin","w","cell"]).first().reset_index()
    d["u"]=d["ret"]-d["coin"].map(drift)
    def summ(g):
        x=g.groupby("day")["u"].sum(); nd=len(x)
        m=g["u"].mean(); se=np.sqrt((x**2).sum())/len(g) if len(g)>1 else np.nan
        return pd.Series(dict(n=len(g),days=nd,mean=m,t=m/se if se else np.nan,hit=(g["u"]>0).mean()))
    out={}
    out["all"]=summ(d)
    out["by_coin"]=d.groupby("coin").apply(summ)
    out["by_year"]=d.groupby("year").apply(summ)
    out["by_regime"]=d.groupby(["trend","ag"]).apply(summ)
    for k in ["f","zr","cx","sx"]:
        q=pd.qcut(d[k].rank(method="first"),4,labels=False)
        out["q_"+k]=d.groupby(q).apply(summ).assign(med=d.groupby(q)[k].median())
    out["h1_mean"]=d["ret1"].mean(); out["h5_mean"]=d["ret5"].mean()
    out["spearman_f_u"]=stats.spearmanr(d["f"],d["u"]).correlation
    return out
