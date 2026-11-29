import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    rows=[]
    H=[1,2,3,5,10]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            r=c.pct_change()
            sd=r.rolling(30,min_periods=20).std()
            z=r/sd
            fall=(b["regime"]!="chop")
            yr=pd.to_datetime(b["timestamp"]).dt.year
            for h in H:
                fwd=c.shift(-h)/c-1
                fwd_late=c.shift(-h-1)/c.shift(-1)-1  # skipping first day
                idx=np.arange(0,len(b),h)
                for t in idx:
                    if t+h>=len(b): continue
                    rows.append(dict(coin=coin,w=w,h=h,z=z.iat[t],zy=z.iat[t-1] if t>0 else np.nan,
                        fall=fall.iat[t],fwd=fwd.iat[t],late=fwd_late.iat[t] if t+h+1<len(b) else np.nan,yr=yr.iat[t],day=t))
    d=pd.DataFrame(rows)
    d["drift"]=d.groupby(["coin","h"])["fwd"].transform("mean")
    d["ex"]=d["fwd"]-d["drift"]
    d["zb"]=pd.cut(d["z"],[-99,-1,0,1,2,3,99])
    out={}
    g=d[d.fall].groupby(["h","zb"])["ex"].agg(["count","mean",lambda x: x.mean()/x.std()*np.sqrt(len(x))])
    g.columns=["n","mean_ex","t"]; out["falling: excess fwd ret from rise-day close by z bin"]=g
    g2=d[~d.fall].groupby(["h","zb"])["ex"].agg(["count","mean",lambda x: x.mean()/x.std()*np.sqrt(len(x))])
    g2.columns=["n","mean_ex","t"]; out["not falling: same"]=g2
    f=d[d.fall&(d.h==3)&(d.z>0)]
    out["falling h3 z>0: corr z vs ex (spearman)"]=str(stats.spearmanr(f.z,f.ex,nan_policy='omit'))
    f1=d[d.fall&(d.h==1)&(d.z>0)]
    out["falling h1 z>0: spearman"]=str(stats.spearmanr(f1.z,f1.ex,nan_policy='omit'))
    pc=d[d.fall&(d.h==3)&(d.z>1.5)].groupby("coin")["ex"].agg(["count","mean"])
    out["falling h3 z>1.5 by coin"]=pc
    py=d[d.fall&(d.h==3)&(d.z>1.5)].groupby("yr")["ex"].agg(["count","mean"])
    out["falling h3 z>1.5 by year"]=py
    out["falling share of grid bars h1"]=float(d[d.h==1].fall.mean())
    return out
