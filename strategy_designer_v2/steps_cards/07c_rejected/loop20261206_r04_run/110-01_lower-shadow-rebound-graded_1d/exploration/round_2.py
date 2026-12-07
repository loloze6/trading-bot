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
            b["clv"] = (b.close - b.low) / rng.replace(0, np.nan)
            b["dret"] = b.close / b.close.shift(1) - 1
            b["fallr"] = -(b.close - b.close.shift(1)) / mr  # fall in mean ranges, positive = fall
            b["r3"] = b.close / b.close.shift(3) - 1
            b["r3r"] = -(b.close - b.close.shift(3)) / mr
            b["lowclose"] = (1 - b.clv) * (b.high - b.low) / mr  # distance close above... from high? -> distance from high in ranges
            for h in (1, 2, 3, 5):
                f = b.close.shift(-h) / b.close - 1
                b[f"f{h}"] = f.where(np.arange(len(b)) % h == 0)
            b["coin"] = coin; b["win"] = w
            b["reg"] = (b.regime_trend == "falling") & (b.regime_agitation == "agitated")
            ts = pd.to_datetime(b.timestamp)
            b["year"] = ts.dt.year; b["date"] = ts.dt.normalize()
            b["wn"] = int(w[1:])
            rows.append(b[["coin","win","wn","year","date","reg","shadow","clv","dret","fallr","r3","r3r","lowclose","f1","f2","f3","f5"]])
    d = pd.concat(rows, ignore_index=True)
    for h in (1,2,3,5):
        d[f"x{h}"] = d[f"f{h}"] - d.groupby("coin")[f"f{h}"].transform("mean")
    r = d[d.reg & d.fallr.notna()].copy()
    out = {}
    def slope(df, v, h):
        s = df[[v, f"x{h}", "date"]].dropna().groupby("date").mean()
        if len(s) < 8: return {"n_dates": len(s), "slope_t": np.nan}
        lr = stats.linregress(s[v], s[f"x{h}"])
        return {"n_dates": len(s), "slope_t": lr.slope/lr.stderr, "corr": lr.rvalue}
    out["regime slopes"] = pd.DataFrame({(v,h): slope(r, v, h) for v in ["fallr","r3r","clv","shadow","lowclose"] for h in (1,2,3,5)}).T
    out["outside regime slopes"] = pd.DataFrame({(v,h): slope(d[~d.reg], v, h) for v in ["fallr","clv"] for h in (1,2,3)}).T
    def summ(g, col):
        s = g[col].dropna()
        return pd.Series({"n": len(s), "mean%": 100*s.mean(), "t": s.mean()/(s.std()/np.sqrt(len(s))) if len(s)>2 else np.nan})
    r["fq"] = pd.qcut(r.fallr.rank(method="first"), 5, labels=False)
    out["regime by fall quintile x1"] = r.groupby("fq").apply(lambda g: summ(g,"x1")).assign(fall_med=r.groupby("fq").fallr.median())
    out["regime by fall quintile x2"] = r.groupby("fq").apply(lambda g: summ(g,"x2"))
    out["regime by fall quintile x3"] = r.groupby("fq").apply(lambda g: summ(g,"x3"))
    out["fallr x1 slope by coin"] = pd.DataFrame({c: slope(g,"fallr",1) for c,g in r.groupby("coin")}).T
    out["fallr x1 slope by year"] = pd.DataFrame({y: slope(g,"fallr",1) for y,g in r.groupby("year")}).T
    out["fallr x2 slope by year"] = pd.DataFrame({y: slope(g,"fallr",2) for y,g in r.groupby("year")}).T
    r["half"] = np.where(r.wn <= 9, "w1-w9", "w10-w18")
    out["fallr slope by window half"] = pd.DataFrame({(hf,h): slope(g,"fallr",h) for hf,g in r.groupby("half") for h in (1,2,3)}).T
    # down days only: shadow vs close near low
    dn = r[r.dret < 0]
    out["down days: slopes"] = pd.DataFrame({(v,h): slope(dn, v, h) for v in ["shadow","clv","fallr"] for h in (1,2,3)}).T
    return out
