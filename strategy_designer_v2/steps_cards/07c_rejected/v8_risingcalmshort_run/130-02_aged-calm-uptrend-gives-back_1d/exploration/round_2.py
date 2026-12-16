import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows=[]
    usual={}
    for coin,ws in data["bars"].items():
        allret={h:[] for h in (5,10,20)}
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].values; n=len(b)
            for h in allret:
                for i in range(0,n-h,h):
                    allret[h].append(c[i+h]/c[i]-1)
            rc=((b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")).values
            cl=b["close"]
            lr=np.log(cl).diff()
            feats=dict(
                stretch=(cl/cl.rolling(200,min_periods=100).mean()-1).values,
                past5=(cl/cl.shift(5)-1).values,
                past20=(cl/cl.shift(20)-1).values,
                volratio=(lr.rolling(10).std()/lr.rolling(60).std()).values,
                vol20=lr.rolling(20).std().values,
                dd20=(cl/cl.rolling(20).max()-1).values,
                volz=((b["volume"]-b["volume"].rolling(30).mean())/b["volume"].rolling(30).std()).values,
            )
            for h in (5,10,20):
                for i in range(0,n-h,h):
                    if rc[i]:
                        r=dict(coin=coin,w=w,h=h,ret=c[i+h]/c[i]-1,year=b["timestamp"].iloc[i].year)
                        for k,v in feats.items(): r[k]=v[i]
                        rows.append(r)
        usual[coin]={h:np.mean(v) for h,v in allret.items()}
    d=pd.DataFrame(rows)
    d["ex"]=d.ret-[usual[c][h] for c,h in zip(d.coin,d.h)]
    out={}
    res=[]
    for h in (5,10,20):
        g=d[d.h==h]
        for k in ["stretch","past5","past20","volratio","vol20","dd20","volz"]:
            gg=g[[k,"ex"]].dropna()
            if len(gg)<8: continue
            sl=stats.linregress(gg[k],gg.ex)
            q=pd.qcut(gg[k].rank(method="first"),3,labels=False)
            res.append(dict(h=h,feat=k,n=len(gg),r=sl.rvalue,t=sl.rvalue*np.sqrt((len(gg)-2)/(1-sl.rvalue**2)),
                lowT=gg.ex[q==0].mean(),midT=gg.ex[q==1].mean(),highT=gg.ex[q==2].mean()))
    out["feat_vs_ex"]=pd.DataFrame(res)
    g=d[d.h==5]
    out["h5_year"]=g.groupby("year").agg(n=("ex","size"),ex=("ex","mean"),ret=("ret","mean"))
    out["h5_coin"]=g.groupby("coin").agg(n=("ex","size"),ex=("ex","mean"),ret=("ret","mean"))
    out["h5_window"]=g.groupby("w").agg(n=("ex","size"),ex=("ex","mean"),ret=("ret","mean"))
    out["h20_drift_by_coin"]=pd.Series({c:u[20] for c,u in usual.items()})
    return out
