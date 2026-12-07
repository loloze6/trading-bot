def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = (b.high - b.low)
            mr = rng.rolling(20, min_periods=10).mean()
            b["shadow"] = (np.minimum(b.open, b.close) - b.low) / mr
            b["upper"] = (b.high - np.maximum(b.open, b.close)) / mr
            b["clv"] = (b.close - b.low) / rng.replace(0, np.nan)
            b["dret"] = b.close / b.close.shift(1) - 1
            b["r5"] = b.close / b.close.shift(5) - 1
            b["rngrel"] = rng / mr
            b["fr"] = b.close.shift(-0) * 0
            for h in (1, 3, 5, 10):
                f = b.close.shift(-h) / b.close - 1
                g = (np.arange(len(b)) % h == 0)
                b[f"f{h}"] = f.where(g)
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            b["reg"] = (b.regime_trend == "falling") & (b.regime_agitation == "agitated")
            b["year"] = pd.to_datetime(b.timestamp).dt.year
            b["date"] = pd.to_datetime(b.timestamp).dt.normalize()
            rows.append(b[["coin","win","year","date","reg","shadow","upper","clv","dret","r5","rngrel","f1","f3","f5","f10"]])
    d = pd.concat(rows, ignore_index=True)
    for h in (1,3,5,10):
        d[f"x{h}"] = d[f"f{h}"] - d.groupby("coin")[f"f{h}"].transform("mean")
    r = d[d.reg & d.shadow.notna()].copy()
    r["sq"] = pd.qcut(r.shadow.rank(method="first"), 5, labels=False)
    out = {}
    def summ(g, col):
        s = g[col].dropna()
        return pd.Series({"n": len(s), "mean%": 100*s.mean(), "t": s.mean()/(s.std()/np.sqrt(len(s))) if len(s)>2 else np.nan})
    for h in (1,3,5,10):
        out[f"shadow quintile x{h}"] = r.groupby("sq").apply(lambda g: summ(g, f"x{h}")).assign(shadow_med=r.groupby("sq").shadow.median())
    # regressions with date averaging
    reg = {}
    for v in ["shadow","clv","dret","r5","upper","rngrel"]:
        for h in (1,3,5,10):
            s = r[[v, f"x{h}", "date"]].dropna().groupby("date").mean()
            if len(s) > 10:
                lr = stats.linregress(s[v], s[f"x{h}"])
                reg[(v,h)] = {"n_dates": len(s), "slope_t": lr.slope/lr.stderr, "corr": lr.rvalue}
    out["regressions in regime"] = pd.DataFrame(reg).T
    # all-regime comparison: shadow slope outside regime
    o = d[~d.reg & d.shadow.notna()]
    reg2 = {}
    for h in (1,3,5,10):
        s = o[["shadow", f"x{h}", "date"]].dropna().groupby("date").mean()
        lr = stats.linregress(s.shadow, s[f"x{h}"])
        reg2[h] = {"n_dates": len(s), "slope_t": lr.slope/lr.stderr}
    out["shadow slope outside regime"] = pd.DataFrame(reg2).T
    out["regime x3 by coin"] = r.groupby("coin").apply(lambda g: summ(g, "x3"))
    out["regime x3 by year"] = r.groupby("year").apply(lambda g: summ(g, "x3"))
    # shadow interaction with close location: long shadow & close near high vs not
    r["longsh"] = r.shadow > r.shadow.median()
    r["clvhi"] = r.clv > 0.5
    r["down"] = r.dret < 0
    out["regime x3 by longshadow/clv/down"] = r.groupby(["longsh","clvhi","down"]).apply(lambda g: pd.concat([summ(g,"x3"), summ(g,"x10").add_suffix("_10")]))
    return out
