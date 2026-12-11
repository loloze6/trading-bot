def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=[1,3,5,10]
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            r=c.pct_change()
            sd=r.rolling(30).std()
            z=r/sd
            rc=(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")
            for h in H:
                fr=c.shift(-h)/c-1
                for i in range(0,len(b),h):
                    if pd.notna(fr.iloc[i]) and pd.notna(z.iloc[i]):
                        rows.append(dict(coin=coin,w=w,h=h,z=z.iloc[i],fr=fr.iloc[i],rc=bool(rc.iloc[i]),
                                         year=pd.Timestamp(b["timestamp"].iloc[i]).year,day=str(b["timestamp"].iloc[i])[:10]))
    d=pd.DataFrame(rows)
    drift=d.groupby(["coin","h"])["fr"].mean().rename("drift")
    d=d.join(drift,on=["coin","h"]); d["ex"]=d["fr"]-d["drift"]
    out={}
    def summ(g):
        return pd.Series(dict(n=len(g),mean_ex=g.ex.mean(),t=g.ex.mean()/(g.ex.std()/np.sqrt(len(g))) if len(g)>2 else np.nan,mean_tot=g.fr.mean()))
    d["zb"]=pd.cut(d.z,[-99,-2,-1,-0.5,0,0.5,1,2,99])
    out["rc_by_zbin_h"]=d[d.rc].groupby(["h","zb"]).apply(summ).reset_index()
    out["notrc_by_zbin_h5"]=d[(~d.rc)&(d.h==5)].groupby("zb").apply(summ)
    dn=d[d.rc&(d.z<0)]
    out["rc_down_slope_by_h"]=dn.groupby("h").apply(lambda g: pd.Series(dict(n=len(g),slope=stats.linregress(-g.z,-g.ex).slope,t=stats.linregress(-g.z,-g.ex).slope/stats.linregress(-g.z,-g.ex).stderr)))
    d5=dn[dn.h==5]
    out["rc_down_h5_by_coin"]=d5.groupby("coin").apply(lambda g: pd.Series(dict(n=len(g),short_ex=-g.ex.mean(),short_ex_bigfall=-g[g.z<-1].ex.mean(),nbig=(g.z<-1).sum())))
    out["rc_down_h5_by_year"]=d5.groupby("year").apply(lambda g: pd.Series(dict(n=len(g),short_ex=-g.ex.mean(),short_ex_bigfall=-g[g.z<-1].ex.mean(),nbig=(g.z<-1).sum())))
    up=d[d.rc&(d.z>0)&(d.h==5)]
    out["rc_up_h5_slope"]=pd.Series(dict(n=len(up),slope=stats.linregress(up.z,up.ex).slope,t=stats.linregress(up.z,up.ex).slope/stats.linregress(up.z,up.ex).stderr))
    return out
