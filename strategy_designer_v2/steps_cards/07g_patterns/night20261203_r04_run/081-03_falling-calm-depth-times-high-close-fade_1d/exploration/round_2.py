def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            vol20 = r1.rolling(20).std()
            rng = (b["high"]-b["low"]).astype(float)
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "ts": pd.to_datetime(b["timestamp"]),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "r5": c/c.shift(5)-1, "r5z": (c/c.shift(5)-1)/(vol20*np.sqrt(5)),
                "r10z": (c/c.shift(10)-1)/(vol20*np.sqrt(10)),
                "rngrel": (rng/c)/(rng/c).rolling(20).mean(),
                "loc": (c-b["low"])/rng.replace(0,np.nan),
                "nxt": c.shift(-1)/c-1, "nxt3": c.shift(-3)/c-1,
                "fc": b["forecast"].astype(float),
                "alloc": b["postRebalance_current_allocation"].astype(float),
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    d["unx"] = d.nxt - d.coin.map(d.groupby("coin").nxt.mean())
    d3m = d[d.pos%3==0].groupby("coin").nxt3.mean()
    d["u3"] = d.nxt3 - d.coin.map(d3m)
    fc = d[(d.trend=="falling")&(d.agit=="calm")].copy()
    out = {}
    def daycl(x, col, xcol):
        x = x.dropna(subset=[col, xcol]).copy()
        z = (x[xcol]-x[xcol].mean())/x[xcol].std()
        x["p"] = -z*x[col]  # short side: positive if more negative x -> lower return... sign: larger fall in x -> continuation
        s = x.groupby(x.ts.dt.floor("D")).p.sum()
        return pd.Series({"n": len(x), "days": len(s), "mean_bps": s.mean()*1e4/ (len(x)/len(s)),
                          "t": s.mean()/(s.std()/np.sqrt(len(s))),
                          "spearman": stats.spearmanr(x[xcol], x[col]).correlation})
    res = {}
    for xc in ["r5","r5z","r10z","rngrel"]:
        res["h1_"+xc] = daycl(fc, "unx", xc)
        res["h3_"+xc] = daycl(fc[fc.pos%3==0], "u3", xc)
    out["graded_slopes"] = pd.DataFrame(res).T
    # stability of r5z continuation by year (1-day)
    x = fc.dropna(subset=["r5z","unx"]).copy()
    x["q"] = pd.qcut(x.r5z.rank(method="first"), 3, labels=["low","mid","high"])
    out["r5z_by_year"] = x.groupby([x.ts.dt.year, "q"]).unx.mean().unstack()*1e4
    out["r5z_by_coin"] = x.groupby(["coin","q"]).unx.mean().unstack()*1e4
    # same in other regimes for comparison
    d2 = d.dropna(subset=["r5z","unx"]).copy()
    d2["reg"] = d2.trend+"_"+d2.agit
    d2["q"] = d2.groupby("reg").r5z.transform(lambda s: pd.qcut(s.rank(method="first"),3,labels=False))
    out["r5z_by_regime"] = d2.groupby(["reg","q"]).unx.mean().unstack()*1e4
    # book: days around largest gains/losses
    dd = []
    for coin, wins in data["days"].items():
        for w, t in wins.items():
            t = t.copy(); t["coin"]=coin; dd.append(t)
    dd = pd.concat(dd)
    dd = dd[dd.book_return.notna()]
    act = dd[dd.book_return.abs()>1e-9]
    out["book_days"] = pd.Series({"active_days": len(act), "mean_bps": act.book_return.mean()*1e4,
        "top5pct_sum_share": act.book_return.nlargest(max(1,len(act)//20)).sum()/act.book_return.abs().sum(),
        "bot5pct_sum_share": act.book_return.nsmallest(max(1,len(act)//20)).sum()/act.book_return.abs().sum()})
    return out
