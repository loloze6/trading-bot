def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H=10
    grid=[];ev=[]
    def piv(x,k,kind):
        s=pd.Series(x)
        r=s.rolling(2*k+1,center=True)
        m=r.min() if kind=="low" else r.max()
        return (s==m).values
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].values;lo=b["low"].values;hi=b["high"].values;n=len(b)
            yr=pd.Timestamp(b["timestamp"].iat[0]).year
            hi90=b["high"].rolling(90,min_periods=60).max().shift(1).values
            for i in range(0,n-H,H):
                grid.append(dict(coin=coin,w=w,yr=yr,day=i,ts=str(b["timestamp"].iat[i])[:10],ag=b["regime_agitation"].iat[i],tr=b["regime_trend"].iat[i],
                    fwd=c[i+H]/c[i]-1,dhi=c[i]/hi90[i]-1 if hi90[i]==hi90[i] else np.nan))
            pl=piv(lo,2,"low");ph=piv(hi,2,"high")
            last=-99
            for i in range(30,n-H):
                if i-last<H: continue
                for side,P,px in (("low",pl,lo),("high",ph,hi)):
                    js=[j for j in range(max(0,i-90),i-2) if P[j]]
                    if not js: continue
                    lv=px[js]
                    best=None
                    for L in lv:
                        if side=="low":
                            if c[i]<L<=c[i-1]:
                                t=((lv>=L)&(lv<=L*1.02)).sum()
                                best=max(best or 0,t)
                        else:
                            if c[i]>L>=c[i-1]:
                                t=((lv<=L)&(lv>=L*0.98)).sum()
                                best=max(best or 0,t)
                    if best:
                        ev.append(dict(coin=coin,side=side,touch=min(best,4),ag=b["regime_agitation"].iat[i],tr=b["regime_trend"].iat[i],
                            ts=str(b["timestamp"].iat[i])[:10],fwd=c[i+H]/c[i]-1));last=i
    g=pd.DataFrame(grid);E=pd.DataFrame(ev)
    drift=g.groupby("coin")["fwd"].mean()
    g["ex"]=g["fwd"]-g.coin.map(drift);E["ex"]=E["fwd"]-E.coin.map(drift)
    def ct(x):
        s=x.groupby("ts")["ex"].sum();k=x.groupby("ts").size()
        m=x["ex"].mean()
        dev=x.groupby("ts").apply(lambda q:(q["ex"]-m).sum())
        se=np.sqrt((dev**2).sum())/len(x) if len(x)>1 else np.nan
        return pd.Series(dict(n=len(x),days=x.ts.nunique(),mean=m,t_day=m/se if se else np.nan))
    out={}
    out["events by side x touches"]=E.groupby(["side","touch"]).apply(ct)
    out["events by side x touches x agitation"]=E[E.ag!="unknown"].groupby(["side","ag","touch"]).apply(ct)
    cg=g[g.ag=="calm"].dropna(subset=["dhi"]).copy()
    cg["b"]=pd.cut(cg["dhi"],[-1,-0.4,-0.25,-0.12,-0.05,0.01])
    out["calm by dist below 90d high"]=cg.groupby("b").apply(ct)
    mid=cg[(cg.dhi>-0.4)&(cg.dhi<=-0.12)]
    out["calm mid-range by coin"]=mid.groupby("coin").apply(ct)
    out["calm mid-range by year"]=mid.groupby("yr").apply(ct)
    out["calm mid-range by trend"]=mid.groupby("tr").apply(ct)
    out["calm all by trend"]=g[g.ag=="calm"].groupby("tr").apply(ct)
    out["calm spearman dhi vs ex"]=pd.Series(dict(zip(["rho","p"],stats.spearmanr(cg.dhi,cg.ex))))
    ag=g[g.ag=="agitated"].dropna(subset=["dhi"])
    out["agitated spearman dhi vs ex"]=pd.Series(dict(zip(["rho","p"],stats.spearmanr(ag.dhi,ag.ex))))
    return out
