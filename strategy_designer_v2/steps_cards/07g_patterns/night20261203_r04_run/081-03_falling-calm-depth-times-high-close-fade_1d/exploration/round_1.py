def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    allret = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            allret.append(r1.dropna())
            nxt = c.shift(-1)/c - 1
            nxt3 = c.shift(-3)/c - 1
            rng = (b["high"]-b["low"]).astype(float)
            loc = (c-b["low"])/rng.replace(0,np.nan)
            vol20 = r1.rolling(20).std()
            df = pd.DataFrame({
                "coin": coin, "win": w,
                "pos": np.arange(len(b)),
                "ts": pd.to_datetime(b["timestamp"]),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "r1": r1, "r5": c/c.shift(5)-1, "r20": c/c.shift(20)-1, "r60": c/c.shift(60)-1,
                "loc": loc, "rngrel": (rng/c)/ (rng/c).rolling(20).mean(),
                "r1z": r1/vol20, "nxt": nxt, "nxt3": nxt3,
                "dist_hi20": c/b["high"].rolling(20).max()-1,
                "alloc": b["postRebalance_current_allocation"].astype(float),
                "vlrel": b["volume"]/b["volume"].rolling(20).mean(),
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    drift = d.groupby("coin")["nxt"].mean()
    d["unx"] = d["nxt"] - d["coin"].map(drift)
    fc = d[(d.trend=="falling")&(d.agit=="calm")].dropna(subset=["unx"]).copy()
    out = {}
    out["counts"] = pd.Series({"fc_days": len(fc), "all_days": len(d.dropna(subset=['unx'])),
                               "fc_mean_unx_bps": fc.unx.mean()*1e4,
                               "fc_t": stats.ttest_1samp(fc.unx,0).statistic})
    def qtab(col, q=5):
        x = fc.dropna(subset=[col]).copy()
        x["q"] = pd.qcut(x[col].rank(method="first"), q, labels=False)
        g = x.groupby("q").agg(n=("unx","size"), mean_col=(col,"mean"),
                              unx_bps=("unx", lambda s: s.mean()*1e4),
                              t=("unx", lambda s: s.mean()/(s.std()/np.sqrt(len(s)))))
        return g
    for col in ["r1","r1z","r5","r20","r60","loc","rngrel","dist_hi20","vlrel"]:
        out["q_"+col] = qtab(col)
    fc["wd"] = fc.ts.dt.weekday
    out["weekday"] = fc.groupby("wd").agg(n=("unx","size"), unx_bps=("unx",lambda s:s.mean()*1e4),
                                         t=("unx", lambda s: s.mean()/(s.std()/np.sqrt(len(s)))))
    out["by_coin"] = fc.groupby("coin").agg(n=("unx","size"), unx_bps=("unx",lambda s:s.mean()*1e4))
    out["by_year"] = fc.groupby(fc.ts.dt.year).agg(n=("unx","size"), unx_bps=("unx",lambda s:s.mean()*1e4))
    # 3-day non-overlapping
    g3 = fc[fc.pos%3==0].dropna(subset=["nxt3"]).copy()
    d3 = d.groupby("coin").apply(lambda x: x[x.pos%3==0]["nxt3"].mean())
    g3["u3"] = g3.nxt3 - g3.coin.map(d3)
    for col in ["r1z","r5","r20","dist_hi20"]:
        x=g3.dropna(subset=[col]).copy(); x["q"]=pd.qcut(x[col].rank(method="first"),3,labels=False)
        out["h3_"+col]=x.groupby("q").agg(n=("u3","size"),u3_bps=("u3",lambda s:s.mean()*1e4),
                        t=("u3", lambda s: s.mean()/(s.std()/np.sqrt(len(s)))))
    return out
