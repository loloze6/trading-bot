import pandas as pd, numpy as np
from scipy import stats

def tt(x):
    x=pd.Series(x).dropna()
    return (len(x), x.mean(), x.mean()/x.std()*np.sqrt(len(x)) if len(x)>2 else np.nan)

def explore(data):
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            r=c.pct_change()
            z=r/r.rolling(30,min_periods=20).std()
            r30=c/c.shift(30)-1
            fall=(b["regime"]!="chop")
            n=len(b)
            for h in [1,3]:
                for t in range(0,n,h):
                    if t+h+1>=n: continue
                    rows.append(dict(coin=coin,w=w,h=h,z=z.iat[t],r30=r30.iat[t],fall=fall.iat[t],
                        f0=c.iat[t+h]/c.iat[t]-1, f1=c.iat[t+h+1]/c.iat[t+1]-1,
                        d1=c.iat[t+1]/c.iat[t]-1))
    d=pd.DataFrame(rows)
    for col in ["f0","f1","d1"]:
        d[col+"x"]=d[col]-d.groupby(["coin","h"])[col].transform("mean")
    out={}
    res=[]
    for h in [1,3]:
        for side,cond in [("fall",d.fall),("notfall",~d.fall)]:
            s=d[(d.h==h)&cond&(d.z>0)].dropna(subset=["z"])
            for col in ["f0x","f1x"]:
                sl=stats.linregress(s.z,s[col])
                big=s[s.z>=s.z.quantile(0.8)][col]; small=s[s.z<s.z.quantile(0.5)][col]
                wt=stats.ttest_ind(big,small,equal_var=False)
                res.append(dict(h=h,prof=side,meas=col,n=len(s),slope=sl.slope,slope_t=sl.slope/sl.stderr,
                    top20_mean=big.mean(),bot50_mean=small.mean(),welch_t=wt.statistic))
    out["rise days z>0: excess fwd vs z (f0 from rise close, f1 from day after)"]=pd.DataFrame(res)
    # falling, by 30d return depth, z>1
    s=d[(d.h==3)&d.fall&(d.z>1)].copy()
    s["depth"]=pd.qcut(s.r30,3,labels=["deep","mid","mild"])
    out["fall h3 z>1 by 30d depth"]=s.groupby("depth")[["f0x","f1x","d1x"]].agg(["count","mean"])
    # up days vs ordinary in falling, h3 from rise close, z bins finer
    s=d[(d.h==3)&d.fall].copy()
    s["zb"]=pd.cut(s.z,[-99,0,0.5,1,1.5,2,99])
    out["fall h3 by z: f0x f1x d1x"]=s.groupby("zb")[["f0x","f1x","d1x"]].mean().join(s.groupby("zb").size().rename("n"))
    # first day after rise: is there a give-back on day1 then continuation?
    s=d[(d.h==1)&d.fall&(d.z>1.5)]
    out["fall h1 z>1.5 next-day d1x n,mean,t"]=str(tt(s.d1x))
    s=d[(d.h==1)&d.fall&(d.z<-1.5)]
    out["fall h1 z<-1.5 next-day d1x n,mean,t"]=str(tt(s.d1x))
    s=d[(d.h==1)&d.fall&(d.z<0)].dropna(subset=["z"])
    sl=stats.linregress(s.z,s.d1x); out["fall h1 down days: slope of next-day ex on z, t"]=str((len(s),sl.slope,sl.slope/sl.stderr))
    s=d[(d.h==3)&d.fall&(d.z<0)].dropna(subset=["z"])
    sl=stats.linregress(s.z,s.f0x); out["fall h3 down days: slope f0x on z, t"]=str((len(s),sl.slope,sl.slope/sl.stderr))
    return out
