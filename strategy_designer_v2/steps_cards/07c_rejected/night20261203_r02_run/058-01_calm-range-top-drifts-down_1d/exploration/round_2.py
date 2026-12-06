def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=[3,5,7,10]
    rows=[]
    allr={h:[] for h in H}
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            hi=b["high"].rolling(20).max(); lo=b["low"].rolling(20).min()
            pos=(b["close"]-lo)/(hi-lo)*2-1
            cc=(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="calm")
            ts=pd.to_datetime(b["timestamp"])
            for h in H:
                fwd=b["close"].shift(-h)/b["close"]-1
                for i in range(0,len(b),h):
                    if pd.isna(fwd.iloc[i]): continue
                    allr[h].append((coin,fwd.iloc[i]))
                    rows.append(dict(coin=coin,w=w,h=h,pos=pos.iloc[i],cc=bool(cc.iloc[i]),
                        trend=b["regime_trend"].iloc[i],agi=b["regime_agitation"].iloc[i],
                        yr=ts.iloc[i].year,day=ts.iloc[i].normalize(),fwd=fwd.iloc[i]))
    d=pd.DataFrame(rows)
    drift={}; usual={}
    for h in H:
        a=pd.DataFrame(allr[h],columns=["coin","f"])
        drift[h]=a.groupby("coin").f.mean(); usual[h]=a.groupby("coin").f.std()
    d["ex"]=[r.fwd-drift[r.h][r.coin] for r in d.itertuples()]
    d["str"]=[r.ex/usual[r.h][r.coin] for r in d.itertuples()]
    out={}
    def agg(g):
        n=len(g)
        dd=g.groupby("day").ex.sum()
        t=dd.mean()/(dd.std()/np.sqrt(len(dd))) if len(dd)>2 else np.nan
        return pd.Series(dict(n=n,days=len(dd),mean_ex=g.ex.mean(),t_day=t,total=g.fwd.mean(),strength=g.str.mean()))
    c=d[d.cc&d.pos.notna()]
    lowc=c[c.pos<0]
    out["cc_pos<0_by_h"]=lowc.groupby("h").apply(agg).round(4)
    # graded: short weight = -pos on pos<0 ; per case value -pos*ex
    g=[]
    for h in H:
        x=lowc[lowc.h==h]; v=(-x.pos)*(-x.ex)
        g.append(dict(h=h,n=len(x),mean=v.mean(),t=v.mean()/(v.std()/np.sqrt(len(x))),spear=stats.spearmanr(x.pos,x.ex)[0]))
    out["cc_graded_short_low"]=pd.DataFrame(g).set_index("h").round(4)
    l5=lowc[lowc.h==5]
    out["cc_low_h5_by_coin"]=l5.groupby("coin").apply(agg).round(4)
    out["cc_low_h5_by_year"]=l5.groupby("yr").apply(agg).round(4)
    out["cc_low_h5_by_window"]=l5.groupby("w").apply(lambda g: pd.Series(dict(n=len(g),mean=g.ex.mean()))).round(4)
    ch=d[(d.trend=="choppy")&d.pos.notna()&(d.pos<0)&(d.h==5)]
    out["choppy_low_h5_by_agi"]=ch.groupby("agi").apply(agg).round(4)
    al=d[d.pos.notna()&(d.pos<-0.5)&(d.h==5)]
    out["all_regimes_pos<-0.5_h5"]=al.groupby(["trend","agi"]).apply(agg).round(4)
    return out
