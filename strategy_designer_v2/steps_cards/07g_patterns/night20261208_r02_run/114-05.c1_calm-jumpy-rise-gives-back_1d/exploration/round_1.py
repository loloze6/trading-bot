def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    bars = data["bars"]
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            n = len(b)
            ret28 = c / c.shift(28) - 1
            path = r.abs().rolling(28).sum()
            eff = (np.log(c / c.shift(28))) / np.log1p(r).abs().rolling(28).sum()
            # top3 share of rise
            top3 = r.rolling(28).apply(lambda x: np.sort(x)[-3:].clip(min=0).sum(), raw=True)
            share = (top3 / ret28.where(ret28 > 0)).clip(upper=1)
            vol28 = r.rolling(28).std()
            ret1 = r
            fwd14 = c.shift(-14) / c - 1
            fwd5 = c.shift(-5) / c - 1
            for i in range(0, n, 14):
                if i + 14 >= n:
                    break
                rows.append(dict(coin=coin, w=w, ts=b["timestamp"].iloc[i], ret28=ret28.iloc[i], eff=eff.iloc[i],
                                 share=share.iloc[i], vol28=vol28.iloc[i], fwd14=fwd14.iloc[i],
                                 fc=b["forecast"].iloc[i], pos=b["postRebalance_current_allocation"].iloc[i],
                                 tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i]))
    d = pd.DataFrame(rows).dropna(subset=["fwd14"])
    d["mu"] = d.groupby("coin")["fwd14"].transform("mean")
    d["ex"] = d["fwd14"] - d["mu"]
    d["day"] = pd.to_datetime(d["ts"]).dt.floor("D")
    d["reg"] = d["tr"] + " " + d["ag"]
    out = {}
    def tt(x):
        x = x.dropna()
        if len(x) < 3: return (len(x), np.nan, np.nan)
        return (len(x), x.mean(), x.mean() / (x.std() / np.sqrt(len(x))))
    # by regime
    g = d.groupby("reg")["ex"].apply(lambda s: pd.Series(tt(s), index=["n", "mean", "t"])).unstack()
    out["excess14 by regime"] = g
    # signed efficiency (smoothness*direction) predicting excess, by regime
    dd = d.dropna(subset=["eff", "ret28"])
    res = []
    for reg, s in list(dd.groupby("reg")) + [("all", dd)]:
        if len(s) < 30: continue
        sl, ic, rr, p, se = stats.linregress(s["eff"], s["ex"])
        sl2, _, _, _, se2 = stats.linregress(s["ret28"], s["ex"])
        res.append(dict(reg=reg, n=len(s), slope_eff=sl, t_eff=sl / se, slope_ret28=sl2, t_ret28=sl2 / se2))
    out["eff and ret28 slopes by regime"] = pd.DataFrame(res)
    # quintiles of eff
    dd = dd.copy()
    dd["q"] = pd.qcut(dd["eff"], 5, labels=False)
    out["excess by eff quintile"] = dd.groupby("q")["ex"].apply(lambda s: pd.Series(tt(s), index=["n", "mean", "t"])).unstack()
    dd["qr"] = pd.qcut(dd["ret28"], 5, labels=False)
    out["excess by ret28 quintile"] = dd.groupby("qr")["ex"].apply(lambda s: pd.Series(tt(s), index=["n", "mean", "t"])).unstack()
    # share among rising windows
    s = d.dropna(subset=["share"]).copy()
    s["q"] = pd.qcut(s["share"], 4, labels=False, duplicates="drop")
    out["excess by top3 share quartile (rises)"] = s.groupby(["q"])["ex"].apply(lambda x: pd.Series(tt(x), index=["n", "mean", "t"])).unstack()
    # vol level
    v = d.dropna(subset=["vol28"]).copy()
    v["q"] = pd.qcut(v["vol28"], 5, labels=False)
    out["excess by vol28 quintile"] = v.groupby("q")["ex"].apply(lambda x: pd.Series(tt(x), index=["n", "mean", "t"])).unstack()
    # book by window
    bk = []
    for coin, wins in data["days"].items():
        for w, t in wins.items():
            bk.append(t.assign(coin=coin, w=w))
    bk = pd.concat(bk)
    out["book daily mean by window (bps)"] = bk.groupby("w")["book_return"].mean().mul(1e4).round(2)
    out["book mean by coin (bps)"] = bk.groupby("coin")["book_return"].mean().mul(1e4).round(2)
    return out
