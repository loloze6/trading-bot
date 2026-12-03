def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"];h=b["high"];l=b["low"];o=b["open"]
            rng=(h-l)/c
            b["r3"]=(h.rolling(3).max()-l.rolling(3).min())/c/ rng.rolling(20).mean()
            b["r1"]=rng/rng.rolling(20).mean()
            b["ret1"]=c.pct_change();b["ret3"]=c.pct_change(3);b["ret5"]=c.pct_change(5);b["ret10"]=c.pct_change(10);b["ret20"]=c.pct_change(20)
            b["clv3"]=(c-l.rolling(3).min())/(h.rolling(3).max()-l.rolling(3).min())
            b["clv1"]=(c-l)/(h-l)
            b["dhi20"]=c/h.rolling(20).max()-1
            b["vol20"]=b["ret1"].rolling(20).std()
            b["volr"]=b["ret1"].rolling(5).std()/b["ret1"].rolling(60).std()
            b["vrat"]=b["volume"]/b["volume"].rolling(20).mean()
            b["fwd5"]=c.shift(-5)/c-1
            b["fwd1"]=c.shift(-1)/c-1
            b["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            b["yr"]=pd.to_datetime(b["timestamp"]).dt.year
            b["coin"]=coin;b["w"]=w
            g=b.iloc[::5]
            g=g[(g.regime_trend=="rising")&(g.regime_agitation=="agitated")]
            rows.append(g)
    d=pd.concat(rows).dropna(subset=["fwd5"])
    # coin mean 5-bar return over all windows
    allm={}
    for coin,ws in data["bars"].items():
        r=[]
        for w,b in ws.items():
            c=b["close"].reset_index(drop=True);r+=list((c.shift(-5)/c-1).iloc[::5].dropna())
        allm[coin]=np.mean(r)
    d["ex5"]=d["fwd5"]-d["coin"].map(allm)
    out={"n":len(d),"mean_ex5":d.ex5.mean(),"t":stats.ttest_1samp(d.ex5,0).statistic}
    res=[]
    for f in ["r3","r1","ret1","ret3","ret5","ret10","ret20","clv3","clv1","dhi20","vol20","volr","vrat"]:
        x=d[[f,"ex5"]].dropna()
        q=pd.qcut(x[f],3,labels=False,duplicates="drop")
        m=x.groupby(q).ex5.mean()
        tt=stats.ttest_ind(x.ex5[q==q.max()],x.ex5[q==0],equal_var=False).statistic
        res.append([f,len(x),stats.spearmanr(x[f],x.ex5).correlation,m.iloc[0],m.iloc[1] if len(m)>2 else np.nan,m.iloc[-1],tt])
    out["terciles"]=pd.DataFrame(res,columns=["feat","n","spearman","low","mid","high","t_hi_lo"])
    out["by_coin"]=d.groupby("coin").ex5.agg(["count","mean"])
    out["by_w"]=d.groupby("w").ex5.agg(["count","mean"])
    out["by_wd"]=d.groupby("wd").ex5.agg(["count","mean"])
    # r3 terciles by coin
    d["q3"]=pd.qcut(d.r3,3,labels=False)
    out["r3_by_coin"]=d.groupby(["coin","q3"]).ex5.mean().unstack()
    return out
