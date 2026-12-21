def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=[3,5,10,15,20]
    rows=[]
    for coin,ws in data["bars"].items():
        # holding mean per h
        hold={}
        for h in H:
            vals=[]
            for w,b in ws.items():
                c=b["close"].values
                for i in range(0,len(c)-h,h):
                    vals.append(c[i+h]/c[i]-1)
            hold[h]=np.mean(vals) if vals else np.nan
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"]
            r=c.pct_change()
            z=(c/c.shift(2)-1)/(r.rolling(30).std()*np.sqrt(2))
            reg=(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="agitated")
            fc=b["forecast"]
            n=len(b)
            for h in H:
                for i in range(0,n-h,h):
                    if pd.isna(z[i]): continue
                    fwd=c[i+h]/c[i]-1
                    rows.append(dict(coin=coin,w=w,h=h,z=z[i],reg=bool(reg[i]),fc=fc[i],
                                     ex=fwd-hold[h],fwd=fwd,yr=pd.to_datetime(b["timestamp"][i]).year))
    d=pd.DataFrame(rows)
    def summ(g):
        return pd.Series(dict(n=len(g),mean=g.ex.mean(),t=stats.ttest_1samp(g.ex,0).statistic if len(g)>2 else np.nan))
    out={}
    d["side"]=np.where(d.z<0,"fall","rise")
    # in regime, by horizon and side: excess in reversal direction
    dr=d[d.reg].copy()
    dr["rev"]=np.where(dr.z<0,dr.ex,-dr.ex)
    out["regime_by_h_side_rev"]=dr.groupby(["h","side"]).apply(lambda g: pd.Series(dict(n=len(g),mean=g.rev.mean(),t=stats.ttest_1samp(g.rev,0).statistic))).round(4)
    # slope of rev on |z| by h
    sl={}
    for h,g in dr.groupby("h"):
        for s,gg in g.groupby("side"):
            res=stats.linregress(gg.z.abs(),gg.rev); sl[(h,s)]=dict(slope=res.slope,t=res.slope/res.stderr if res.stderr>0 else np.nan,n=len(gg))
    out["regime_slope_rev_on_absz"]=pd.DataFrame(sl).T.round(4)
    # strength bins, h=10, falls
    g=dr[(dr.h==10)]
    g=g.assign(bin=pd.cut(g.z,[-99,-2,-1,-0.5,0,0.5,1,2,99]))
    out["h10_by_zbin"]=g.groupby("bin").apply(lambda x: pd.Series(dict(n=len(x),ex=x.ex.mean(),t=stats.ttest_1samp(x.ex,0).statistic if len(x)>2 else np.nan))).round(4)
    out["h10_fall_by_coin"]=g[g.z<0].groupby("coin").apply(lambda x: pd.Series(dict(n=len(x),ex=x.ex.mean()))).round(4)
    out["h10_fall_by_year"]=g[g.z<0].groupby("yr").apply(lambda x: pd.Series(dict(n=len(x),ex=x.ex.mean()))).round(4)
    # all regimes comparison, h=10
    da=d[d.h==10].copy(); da["rev"]=np.where(da.z<0,da.ex,-da.ex)
    out["h10_all_vs_regime"]=da.groupby(["reg","side"]).apply(lambda g: pd.Series(dict(n=len(g),rev=g.rev.mean(),t=stats.ttest_1samp(g.rev,0).statistic))).round(4)
    return out
