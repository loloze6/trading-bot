def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, ws in data["bars"].items():
        allr = []
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            for i in range(0, n - 5, 5):
                allr.append(c[i+5]/c[i]-1)
        drift[coin] = np.mean(allr) if allr else np.nan
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; v = b["volume"]
            b["r1"] = c.pct_change()
            b["r3"] = c.pct_change(3)
            b["r10"] = c.pct_change(10)
            b["r20"] = c.pct_change(20)
            sd = b["r1"].rolling(20).std()
            b["r3s"] = b["r3"]/(sd*np.sqrt(3))
            b["r10s"] = b["r10"]/(sd*np.sqrt(10))
            b["vr"] = v.rolling(3).mean()/v.shift(3).rolling(20).mean()
            b["v1r"] = v/v.shift(1).rolling(20).mean()
            rng = (b["high"]-b["low"]).replace(0,np.nan)
            b["clv"] = (c-b["low"])/rng
            b["wid"] = rng/c/sd
            b["dhi"] = c/b["high"].rolling(20).max()-1
            b["dlo"] = c/b["low"].rolling(20).min()-1
            b["vol20"] = sd
            b["f5"] = c.shift(-5)/c-1
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["coin"] = coin; b["win"] = w
            b["pos"] = np.arange(len(b))
            g = b[(b["pos"] % 5 == 0) & b["f5"].notna()]
            g = g[(g["regime_trend"]=="choppy") & (g["regime_agitation"]=="calm")]
            g = g.assign(ex=g["f5"]-drift[coin])
            rows.append(g)
    d = pd.concat(rows)
    out = {"n_cases_choppy_calm": len(d), "mean_ex": d["ex"].mean(),
           "t_ex": stats.ttest_1samp(d["ex"], 0).statistic,
           "by_coin": d.groupby("coin")["ex"].agg(["count","mean"])}
    def q(col, k=5):
        x = d.dropna(subset=[col, "ex"])
        x = x.assign(b=pd.qcut(x[col].rank(method="first"), k, labels=False))
        r = x.groupby("b").agg(n=("ex","size"), mean_col=(col,"mean"), mean_ex=("ex","mean"),
                              t=("ex", lambda s: s.mean()/(s.std()/np.sqrt(len(s)))))
        sl = stats.linregress(x[col].clip(x[col].quantile(.01), x[col].quantile(.99)), x["ex"])
        r.loc["slope_t"] = [len(x), np.nan, sl.slope, sl.slope/sl.stderr]
        return r
    for col in ["r1","r3s","r10s","r20","vr","v1r","clv","wid","dhi","dlo","vol20"]:
        out["q_"+col] = q(col)
    # falls only: volume ratio among r3<0
    f = d[d["r3"]<0]
    x = f.dropna(subset=["vr"])
    x = x.assign(b=pd.qcut(x["vr"].rank(method="first"),3,labels=False))
    out["falls_by_vr"] = x.groupby("b").agg(n=("ex","size"), vr=("vr","mean"), ex=("ex","mean"))
    out["by_weekday"] = d.groupby("wd")["ex"].agg(["count","mean"])
    out["by_window"] = d.groupby("win")["ex"].agg(["count","mean"])
    # book on regime days
    bd = []
    for coin, ws in data["days"].items():
        for w, dd in ws.items():
            bb = data["bars"][coin][w]
            reg = (bb["regime_trend"]=="choppy")&(bb["regime_agitation"]=="calm")
            dd = dd.copy(); dd["reg_prev"] = reg.shift(1).values[:len(dd)] if len(bb)==len(dd) else np.nan
            dd["coin"]=coin
            bd.append(dd)
    bd = pd.concat(bd)
    bd = bd[bd["reg_prev"]==True]
    out["book_regime_days"] = pd.Series({"n": len(bd), "book_mean_bps": bd["book_return"].mean()*1e4,
                                         "coin_mean_bps": bd["coin_return"].mean()*1e4})
    return out
