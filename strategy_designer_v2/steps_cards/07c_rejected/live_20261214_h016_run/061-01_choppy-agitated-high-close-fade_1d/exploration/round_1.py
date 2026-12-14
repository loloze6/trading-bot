def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; h = b["high"].values; l = b["low"].values; o = b["open"].values
            rng = h - l
            cl = np.where(rng > 0, (c - l) / np.where(rng > 0, rng, 1), np.nan)
            n = len(b)
            prevc = np.r_[np.nan, c[:-1]]
            ret1d = c / prevc - 1
            rngpct = rng / c
            # 20-day realised vol for scaling
            lr = pd.Series(np.log(c)).diff()
            vol20 = lr.rolling(20).std().values
            ret5 = c / np.r_[[np.nan]*5, c[:-5]] - 1 if n > 5 else np.full(n, np.nan)
            for H in (1, 2, 3, 5, 10):
                fwd = np.full(n, np.nan)
                if n > H:
                    fwd[:-H] = c[H:] / c[:-H] - 1
                grid = (np.arange(n) % H == 0)
                for i in range(n):
                    rows.append((coin, w, H, i, grid[i], b["regime_trend"].iat[i], b["regime_agitation"].iat[i],
                                 cl[i], ret1d[i], rngpct[i], vol20[i], ret5[i], fwd[i], b["timestamp"].iat[i]))
    df = pd.DataFrame(rows, columns=["coin","w","H","i","grid","tr","ag","cl","r1","rng","vol","r5","fwd","ts"])
    df = df.dropna(subset=["fwd","cl"])
    # drift per coin, H over all windows using grid
    drift = df[df.grid].groupby(["coin","H"])["fwd"].mean().rename("drift")
    df = df.join(drift, on=["coin","H"])
    df["ex"] = df["fwd"] - df["drift"]
    df["reg"] = df["tr"].astype(str) + " " + df["ag"].astype(str)
    out = {}
    g = df[df.grid]
    ca = g[g.reg == "choppy agitated"].copy()
    ca["q"] = pd.qcut(ca["cl"], 5, labels=False, duplicates="drop")
    def summ(x):
        return pd.Series({"n": len(x), "mean_ex%": 100*x["ex"].mean(), "t": x["ex"].mean()/(x["ex"].std()/np.sqrt(len(x))) if len(x)>2 else np.nan})
    out["CA by cl quintile x H (excess)"] = ca.groupby(["H","q"]).apply(summ).unstack("q")["mean_ex%"].round(3)
    out["CA by cl quintile x H (t)"] = ca.groupby(["H","q"]).apply(summ).unstack("q")["t"].round(2)
    # correlation of cl with ex by regime and H
    def corr(x):
        if len(x) < 20: return pd.Series({"n": len(x), "slope_ex%_per_cl": np.nan, "t": np.nan})
        r = stats.linregress(x["cl"], x["ex"])
        return pd.Series({"n": len(x), "slope_ex%_per_cl": 100*r.slope, "t": r.slope/r.stderr})
    out["slope ex on cl by regime, H=2"] = g[g.H==2].groupby("reg").apply(corr).round(3)
    out["slope ex on cl by regime, H=1"] = g[g.H==1].groupby("reg").apply(corr).round(3)
    out["slope ex on cl by regime, H=5"] = g[g.H==5].groupby("reg").apply(corr).round(3)
    c2 = ca[ca.H==2]
    out["CA H2 slope by coin"] = c2.groupby("coin").apply(corr).round(3)
    out["CA H2 slope by year"] = c2.groupby(c2.ts.dt.year).apply(corr).round(3)
    # condition: up day vs down day
    c2 = c2.copy()
    c2["up"] = np.sign(c2["r1"])
    out["CA H2 slope by day sign"] = c2.groupby("up").apply(corr).round(3)
    c2["rq"] = pd.qcut(c2["rng"]/c2["vol"], 3, labels=False, duplicates="drop")
    out["CA H2 slope by range/vol tercile"] = c2.groupby("rq").apply(corr).round(3)
    c2["r5s"] = np.sign(c2["r5"])
    out["CA H2 slope by 5d ret sign"] = c2.groupby("r5s").apply(corr).round(3)
    # return-based: excess on 1-day return scaled, by H
    def corr_r(x, col):
        x = x.dropna(subset=[col])
        r = stats.linregress(x[col], x["ex"])
        return pd.Series({"n": len(x), "slope": r.slope, "t": r.slope/r.stderr})
    ca2 = ca.copy(); ca2["r1z"] = ca2["r1"]/ca2["vol"]; ca2["r5z"] = ca2["r5"]/ca2["vol"]
    out["CA ex on 1d ret z by H"] = ca2.groupby("H").apply(lambda x: corr_r(x, "r1z")).round(4)
    out["CA ex on 5d ret z by H"] = ca2.groupby("H").apply(lambda x: corr_r(x, "r5z")).round(4)
    out["CA ex on range/vol by H"] = ca2.assign(rv=ca2["rng"]/ca2["vol"]).groupby("H").apply(lambda x: corr_r(x, "rv")).round(4)
    return out
