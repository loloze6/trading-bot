import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H=[1,2,3,5,10]
    drift={}
    for coin,ws in data["bars"].items():
        for h in H:
            rs=[]
            for w,b in ws.items():
                c=b["close"].values
                idx=np.arange(0,len(c)-h,h)
                rs+=list(c[idx+h]/c[idx]-1)
            drift[(coin,h)]=np.mean(rs) if rs else np.nan
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"]; r=c.pct_change()
            sd=r.rolling(30).std()
            tc=b["trade_count"].astype(float)
            size=b["volume"]/tc.replace(0,np.nan)
            cx=tc/tc.shift(1).rolling(30).mean()-1
            sx=1-size/size.rolling(30).mean()
            zr=-r/sd
            raw=b.get("debug_info.components.small_trade_fall.last_history_value")
            f=b["forecast"].fillna(0); fp=f.shift(1).fillna(0)
            sig=(f>=2)&((f-fp)>=2)
            n=len(b)
            for i in np.where(sig.values)[0]:
                if i+2>=n: continue
                d=dict(coin=coin,w=w,cell=i//2,i=i,day=str(b["timestamp"].iloc[i])[:10],f=f.iloc[i],
                       zr=zr.iloc[i],cx=cx.iloc[i],sx=sx.iloc[i],
                       raw=(raw.iloc[i] if raw is not None else np.nan),
                       prod=zr.iloc[i]*cx.iloc[i]*sx.iloc[i],ag=b["regime_agitation"].iloc[i])
                for h in H:
                    d["u%d"%h]=(c.iloc[i+h]/c.iloc[i]-1-drift[(coin,h)]) if i+h<n else np.nan
                rows.append(d)
    d=pd.DataFrame(rows).sort_values("i").groupby(["coin","w","cell"]).first().reset_index()
    def tmean(g,col):
        g=g.dropna(subset=[col]); x=g.groupby("day")[col].sum()
        m=g[col].mean(); se=np.sqrt((x**2).sum())/len(g)
        return pd.Series(dict(n=len(g),mean=m,t=m/se))
    out={}
    out["by_h"]=pd.DataFrame({h:tmean(d,"u%d"%h) for h in H}).T
    out["by_h_ratio_to_sd"]=pd.Series({h:d["u%d"%h].mean()/d["u%d"%h].std() for h in H})
    sl={}
    for k in ["f","zr","cx","sx","prod","raw"]:
        g=d.dropna(subset=[k,"u2"])
        if len(g)<20: continue
        x=g[k].rank(pct=True)
        s=stats.linregress(x,g["u2"])
        sp=stats.spearmanr(g[k],g["u2"]).correlation
        sl[k]=dict(slope_rank=s.slope,t=s.slope/s.stderr,spearman=sp)
    out["slopes_u2"]=pd.DataFrame(sl).T
    out["f_at_20_share"]=(d["f"]>=19.99).mean()
    out["by_f_bucket"]=d.groupby(pd.cut(d["f"],[0,5,10,19.99,20.1])).apply(lambda g:tmean(g,"u2"))
    out["by_ag_h5"]=d.groupby("ag").apply(lambda g:tmean(g,"u5"))
    out["by_ag_h2"]=d.groupby("ag").apply(lambda g:tmean(g,"u2"))
    return out
