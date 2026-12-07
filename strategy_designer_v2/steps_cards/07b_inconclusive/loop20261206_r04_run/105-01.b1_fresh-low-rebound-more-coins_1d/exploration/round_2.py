def explore(data):
    import numpy as np, pandas as pd
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values; lo = b["low"].astype(float).values
            n = len(b)
            fa = ((b["regime_trend"]=="falling") & (b["regime_agitation"]=="agitated")).values
            ts = pd.to_datetime(b["timestamp"])
            ages = {}
            for L in (10, 20, 30, 60):
                a = np.full(n, np.nan)
                for i in range(L-1, n):
                    seg = lo[i-L+1:i+1][::-1]
                    a[i] = int(np.argmin(seg))
                ages[L] = a
            for h in (3, 5):
                for i in range(0, n-h, h):
                    r = dict(coin=coin, w=w, h=h, ret=c[i+h]/c[i]-1, fa=fa[i],
                             day=ts.iloc[i].floor("D"), year=ts.iloc[i].year)
                    for L in ages: r[f"age{L}"] = ages[L][i]
                    rows.append(r)
    d = pd.DataFrame(rows)
    d["ex"] = d["ret"] - d.groupby(["coin","h"])["ret"].transform("mean")
    def clt(x, y, days):
        df = pd.DataFrame({"x":x,"y":y,"d":days}).dropna()
        if len(df)<10 or df.x.std()==0: return (np.nan,np.nan,len(df))
        X = df.x-df.x.mean(); beta=(X*(df.y-df.y.mean())).sum()/(X**2).sum()
        e = df.y-df.y.mean()-beta*X
        s=(X*e).groupby(df.d).sum(); G=len(s)
        se=np.sqrt((s**2).sum()*G/(G-1))/(X**2).sum()
        return (beta, beta/se, len(df))
    res=[]
    for h in (3,5):
        g = d[(d.h==h)&d.fa]
        for L in (10,20,30,60):
            a = g[f"age{L}"]
            for nm, x in (("linear",-a), ("inverse",1/(1+a)), ("log",-np.log1p(a))):
                b_,t_,n_ = clt(x, g.ex, g.day)
                res.append(dict(h=h, L=L, form=nm, n=n_, t=t_))
    out["fa slope t by lookback, form, horizon"] = pd.DataFrame(res)
    g = d[(d.h==5)&d.fa&d.age30.notna()].copy()
    g["fresh5"] = g.age30<=5
    out["fa h5 age30<=5 vs >5"] = g.groupby("fresh5").ex.agg(["count","mean","median",lambda s:(s>0).mean()])
    g3 = d[(d.h==3)&d.fa&d.age30.notna()].copy(); g3["fresh5"]=g3.age30<=5
    out["fa h3 age30<=5 vs >5"] = g3.groupby("fresh5").ex.agg(["count","mean","median"])
    g["b"]=g.fresh5
    out["fa h5 fresh5 by coin"] = g.groupby(["coin","b"]).ex.agg(["count","mean"]).unstack()
    out["fa h5 fresh5 by year"] = g.groupby(["year","b"]).ex.agg(["count","mean"]).unstack()
    # inverse-age t by coin and year, h5 L30
    out["fa h5 inverse age30 t by coin"] = g.groupby("coin").apply(lambda q: clt(1/(1+q.age30), q.ex, q.day)[1])
    out["fa h5 inverse age30 t by year"] = g.groupby("year").apply(lambda q: clt(1/(1+q.age30), q.ex, q.day)[1])
    # other regimes h5
    o = d[(d.h==5)&~d.fa&d.age30.notna()]
    out["non-fa h5 t inverse age30"] = clt(1/(1+o.age30), o.ex, o.day)[1]
    return out
