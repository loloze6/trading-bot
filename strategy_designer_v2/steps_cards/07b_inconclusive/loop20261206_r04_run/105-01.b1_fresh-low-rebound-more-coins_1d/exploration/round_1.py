def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); lo = b["low"].astype(float)
            n = len(b)
            # days since lowest low of past 30 bars (incl. today), within window
            age = np.full(n, np.nan); depth = np.full(n, np.nan); bounce = np.full(n, np.nan)
            for i in range(29, n):
                seg = lo.iloc[i-29:i+1].values
                j = int(np.argmin(seg[::-1]))  # most recent lowest
                age[i] = j
                mn = seg.min()
                bounce[i] = c.iloc[i]/mn - 1
                depth[i] = c.iloc[i]/c.iloc[i-29] - 1
            fe = b.get("debug_info.components.low_recency.post_pipeline_value")
            for h in (1, 3, 5, 10):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, i=i, ts=b["timestamp"].iloc[i],
                        ret=c.iloc[i+h]/c.iloc[i]-1, age=age[i], depth=depth[i], bounce=bounce[i],
                        fa=(b["regime_trend"].iloc[i]=="falling") and (b["regime_agitation"].iloc[i]=="agitated"),
                        fc=np.nan if fe is None else fe.iloc[i]))
    d = pd.DataFrame(rows)
    d["ex"] = d["ret"] - d.groupby(["coin","h"])["ret"].transform("mean")
    d["year"] = pd.to_datetime(d["ts"]).dt.year
    d["day"] = pd.to_datetime(d["ts"]).dt.floor("D")
    fa = d[d.fa & d.age.notna()].copy()
    def clt(x, y, days):
        df = pd.DataFrame({"x":x,"y":y,"d":days}).dropna()
        if len(df)<10: return (np.nan,np.nan,len(df))
        X = df.x - df.x.mean(); beta = (X*(df.y-df.y.mean())).sum()/(X**2).sum()
        e = df.y - df.y.mean() - beta*X
        s = (X*e).groupby(df.d).sum(); G=len(s)
        se = np.sqrt((s**2).sum()*G/(G-1))/(X**2).sum()
        return (beta, beta/se, len(df))
    res = []
    for h in (1,3,5,10):
        g = fa[fa.h==h]
        b_,t_,n_ = clt(-g.age, g.ex, g.day)
        bd,td,_ = clt(g.depth, g.ex, g.day)
        bb,tb,_ = clt(g.bounce, g.ex, g.day)
        res.append(dict(h=h, n=n_, t_fresh=t_, t_depth=td, t_bounce=tb, mean_ex=g.ex.mean()))
    out["fa slope t by horizon (fresh = -age)"] = pd.DataFrame(res)
    g5 = fa[fa.h==5].copy()
    g5["ageb"] = pd.cut(g5.age, [-1,0,2,5,10,20,30])
    out["fa h5 by age bucket"] = g5.groupby("ageb").ex.agg(["count","mean","std"])
    g1 = fa[fa.h==1].copy(); g1["ageb"]=pd.cut(g1.age,[-1,0,2,5,10,20,30])
    out["fa h1 by age bucket"] = g1.groupby("ageb").ex.agg(["count","mean"])
    g10 = fa[fa.h==10].copy(); g10["ageb"]=pd.cut(g10.age,[-1,0,2,5,10,20,30])
    out["fa h10 by age bucket"] = g10.groupby("ageb").ex.agg(["count","mean"])
    out["fa h5 by coin"] = g5.groupby("coin").apply(lambda g: pd.Series(dict(n=len(g), t=clt(-g.age,g.ex,g.day)[1], mean=g.ex.mean())))
    out["fa h5 by year"] = g5.groupby("year").apply(lambda g: pd.Series(dict(n=len(g), t=clt(-g.age,g.ex,g.day)[1], mean=g.ex.mean())))
    # all regimes, h5
    a5 = d[(d.h==5)&d.age.notna()]
    out["all regimes h5 t_fresh"] = clt(-a5.age, a5.ex, a5.day)[1]
    out["fa h5 corr forecast vs -age"] = g5[["fc"]].assign(na=-g5.age).corr().iloc[0,1]
    return out
