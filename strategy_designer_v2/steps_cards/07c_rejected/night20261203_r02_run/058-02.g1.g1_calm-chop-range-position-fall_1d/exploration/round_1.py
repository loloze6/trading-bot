def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            hi = b["high"].rolling(20).max(); lo = b["low"].rolling(20).min()
            pos = 2*(b["close"]-lo)/(hi-lo) - 1
            cc = (b["regime_trend"]=="choppy") & (b["regime_agitation"]=="calm")
            n = len(b)
            for h in (1,3,5,10):
                fr = b["close"].shift(-h)/b["close"] - 1
                for i in range(0, n, h):
                    if i+h < n:
                        rows.append(dict(coin=coin, w=w, h=h, i=i, pos=pos.iloc[i], cc=bool(cc.iloc[i]),
                                         ag=b["regime_agitation"].iloc[i], tr=b["regime_trend"].iloc[i],
                                         r=fr.iloc[i], ts=b["timestamp"].iloc[i]))
    df = pd.DataFrame(rows).dropna(subset=["r"])
    drift = df.groupby(["coin","h"])["r"].mean().rename("drift")
    df = df.join(drift, on=["coin","h"]); df["ex"] = df["r"]-df["drift"]
    df["year"] = pd.to_datetime(df["ts"]).dt.year
    d = df.dropna(subset=["pos"]).copy()
    d["q"] = pd.cut(d["pos"], [-1.01,-0.6,-0.2,0.2,0.6,1.01], labels=["bot","lowmid","mid","highmid","top"])
    def summ(g):
        return pd.Series({"n": len(g), "mean_ex%": 100*g["ex"].mean(),
                          "t": g["ex"].mean()/(g["ex"].std()/np.sqrt(len(g))) if len(g)>2 else np.nan})
    cc = d[d.cc]
    out["cc by quintile x h"] = cc.groupby(["h","q"]).apply(summ)
    out["choppy agitated h5 by q"] = d[(d.tr=="choppy")&(d.ag=="agitated")&(d.h==5)].groupby("q").apply(summ)
    out["all regimes h5 by q"] = d[d.h==5].groupby("q").apply(summ)
    c5 = cc[cc.h==5]
    out["cc h5 corr pos vs ex"] = pd.Series({"spearman": stats.spearmanr(c5["pos"], c5["ex"])[0], "n": len(c5)})
    out["cc h5 by coin x half"] = c5.assign(low=c5["pos"]<0).groupby(["coin","low"]).apply(summ)
    out["cc h5 by year x half"] = c5.assign(low=c5["pos"]<0).groupby(["year","low"]).apply(summ)
    out["cc h10 by coin x half"] = cc[cc.h==10].assign(low=lambda x: x["pos"]<0).groupby(["coin","low"]).apply(summ)
    return out
