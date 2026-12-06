def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=[1,3,5,10]
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            hi=b["high"].rolling(20).max(); lo=b["low"].rolling(20).min()
            pos=(b["close"]-lo)/(hi-lo)*2-1
            r20=b["close"]/b["close"].shift(20)-1
            cc=(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="calm")
            yr=pd.to_datetime(b["timestamp"]).dt.year
            for h in H:
                fwd=b["close"].shift(-h)/b["close"]-1
                idx=np.arange(0,len(b),h)
                for i in idx:
                    if pd.isna(fwd.iloc[i]): continue
                    rows.append(dict(coin=coin,w=w,h=h,pos=pos.iloc[i],r20=r20.iloc[i],cc=bool(cc.iloc[i]),
                        trend=b["regime_trend"].iloc[i],agi=b["regime_agitation"].iloc[i],yr=yr.iloc[i],fwd=fwd.iloc[i]))
    d=pd.DataFrame(rows)
    d["ex"]=d["fwd"]-d.groupby(["coin","h"])["fwd"].transform("mean")
    out={}
    c=d[d.cc&d.pos.notna()].copy()
    c["pb"]=pd.cut(c.pos,[-1.01,-0.6,-0.2,0.2,0.6,1.01])
    def agg(g):
        return pd.Series(dict(n=len(g),mean=g.ex.mean(),t=g.ex.mean()/(g.ex.std()/np.sqrt(len(g))) if len(g)>2 else np.nan))
    out["cc_by_pos_h"]=c.groupby(["h","pb"]).apply(agg).round(4)
    c5=c[c.h==5]
    out["cc_h5_corr_pos"]=pd.Series({h:stats.spearmanr(c[c.h==h].pos,c[c.h==h].ex)[0] for h in H})
    out["cc_h5_top_by_coin"]=c5[c5.pos>0].groupby("coin").apply(lambda g: pd.Series(dict(n=len(g),corr=stats.spearmanr(g.pos,g.ex)[0] if len(g)>3 else np.nan,mean=g.ex.mean()))).round(4)
    out["cc_h5_by_year_pos>0.5"]=c5[c5.pos>0.5].groupby("yr").apply(agg).round(4)
    out["cc_h5_by_year_pos<-0.5"]=c5[c5.pos<-0.5].groupby("yr").apply(agg).round(4)
    a=d[(d.trend=="choppy")&d.pos.notna()].copy()
    a["pb"]=pd.cut(a.pos,[-1.01,-0.6,-0.2,0.2,0.6,1.01])
    out["choppy_by_agi_pos_h5"]=a[a.h==5].groupby(["agi","pb"]).apply(agg).round(4)
    c["rb"]=pd.qcut(c.r20,4)
    out["cc_h5_by_r20"]=c[c.h==5].groupby("rb").apply(agg).round(4)
    return out
