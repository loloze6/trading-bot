def explore(data):
    import numpy as np, pandas as pd
    out = {}
    H = {"0_5":(0,5),"0_10":(0,10),"0_20":(0,20),"2_20":(2,20),"0_30":(0,30)}
    drifts = {}
    allrows = []; ev = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float).values; n = len(c)
            r = pd.Series(c).pct_change()
            sd = r.rolling(30, min_periods=20).std()
            z = (r/sd).values
            zs = pd.Series(z).rolling(60, min_periods=20).apply(lambda x:(x[-1]-np.nanmean(x))/np.nanstd(x), raw=True).values
            rc = ((b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")).values
            ts = pd.to_datetime(b["timestamp"]).dt.normalize().values
            yr = pd.to_datetime(b["timestamp"]).dt.year.values
            for k,(a,e) in H.items():
                h=e-a
                for i in range(0,n-h,h):
                    allrows.append({"coin":coin,"k":k,"ret":c[i+h]/c[i]-1})
            last = -999
            for i in range(n):
                if rc[i] and z[i]<=-1.5 and i-last>=20:
                    d={"coin":coin,"win":w,"day":ts[i],"year":yr[i],"z":z[i],"zs":zs[i]}
                    for k,(a,e) in H.items():
                        d[k]= c[i+e]/c[i+a]-1 if i+e<n else np.nan
                    ev.append(d); last=i
    A = pd.DataFrame(allrows)
    dr = A.groupby(["coin","k"]).ret.mean()
    E = pd.DataFrame(ev)
    def ct(x, days):
        s = pd.DataFrame({"x":x,"d":days}).dropna().groupby("d").x.sum()
        nd=len(s); m = x.dropna().mean(); N=x.notna().sum()
        se = np.sqrt((s - s.mean()*0).pow(2).sum()* nd/(nd-1))/N if nd>1 else np.nan
        # deviations about mean
        dev = pd.DataFrame({"x":x-m,"d":days}).dropna().groupby("d").x.sum()
        se = np.sqrt((dev**2).sum()*nd/(nd-1))/N
        return m, m/se, nd
    res=[]
    for k,(a,e) in H.items():
        h=e-a
        ex = E.apply(lambda r: r[k]-dr.get((r.coin,k),np.nan), axis=1)
        E["ex_"+k]=ex
        m,t,nd=ct(ex,E.day)
        res.append({"h":k,"n":ex.notna().sum(),"ex_long":m,"t":t,"days":nd,"total":E[k].mean()})
    out["big falls rc, one per 20d per coin, excess vs all-window drift"]=pd.DataFrame(res).set_index("h").round(4)
    E["zb"]=pd.cut(E.z,[-20,-2.5,-2,-1.5])
    out["by z bin"]=E.groupby("zb").agg(n=("z","size"),ex20=("ex_0_20","mean"),ex2_20=("ex_2_20","mean"),ex10=("ex_0_10","mean")).round(4)
    out["by coin"]=E.groupby("coin").agg(n=("z","size"),ex20=("ex_0_20","mean"),ex10=("ex_0_10","mean")).round(4)
    out["by year"]=E.groupby("year").agg(n=("z","size"),ex20=("ex_0_20","mean")).round(4)
    out["by window"]=E.groupby("win").agg(n=("z","size"),ex20=("ex_0_20","mean")).round(4)
    out["corr z vs zs (standardised as in plan)"]=float(E[["z","zs"]].corr().iloc[0,1])
    out["share of events with zs<=-1.4 (|fcst|>=2)"]=float((E.zs<=-np.sqrt(2)).mean())
    # strategy's actual cases: forecast at entry
    tr=[]
    for coin,wins in data["trades"].items():
        for w,t in wins.items():
            if len(t): tr.append(t.assign(coin=coin))
    if tr:
        T=pd.concat(tr)
        T["ef"]=T.entry_forecast.abs()
        out["trades: n, mean pl by forecast tercile"]=T.groupby(pd.qcut(T.ef,3,duplicates="drop")).agg(n=("ef","size"),pl=("profit_loss_percent","mean")).round(3)
    return out
