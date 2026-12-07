def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]
    rows = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["ret1"] = b["close"].shift(-1)/b["close"] - 1
            b["pc"] = b["close"].shift(1)
            b["fall"] = b["close"]/b["pc"]-1
            b["rng"] = (b["high"]-b["low"])/b["pc"]
            b["rngrel"] = b["rng"]/b["rng"].shift(1).rolling(20, min_periods=10).mean()
            b["exc"] = b["rng"] - b["fall"].abs()
            b["clv"] = (b["close"]-b["low"])/(b["high"]-b["low"])
            b["lowwick"] = (np.minimum(b["open"],b["close"])-b["low"])/b["pc"]
            b["r5"] = b["close"]/b["close"].shift(5)-1
            b["r20"] = b["close"]/b["close"].shift(20)-1
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            b["gain"] = b["pos"]*b["ret1"]
            b["fc"] = b["forecast"].fillna(0)
            b["inreg"] = (b["regime_trend"]=="falling") & (b["regime_agitation"]=="agitated")
            b["coin"]=c; b["w"]=w
            rows.append(b)
    A = pd.concat(rows)
    drift = A.groupby("coin")["ret1"].mean()
    A["ex"] = A["ret1"] - A["coin"].map(drift)
    R = A[A["inreg"]].dropna(subset=["ret1","fall"])
    D = R[R["fall"]<0].copy()
    out["n down days in regime"] = len(D)
    def tab(col, q=4, df=D):
        x = df.dropna(subset=[col]).copy()
        x["q"] = pd.qcut(x[col], q, labels=False, duplicates="drop")
        g = x.groupby("q").agg(n=("ex","size"), xmean=(col,"mean"), ex=("ex","mean"), sd=("ex","std"))
        g["t"] = g["ex"]/g["sd"]*np.sqrt(g["n"])
        return g.drop(columns="sd")
    for col in ["fall","rngrel","exc","clv","lowwick","r5","r20"]:
        out["down: ex by "+col] = tab(col)
    sp = {}
    for col in ["fall","rngrel","exc","clv","lowwick","r5","r20","fc"]:
        x = D.dropna(subset=[col])
        sp[col] = stats.spearmanr(x[col], x["ex"])[0]
    out["down: spearman with excess next day"] = pd.Series(sp)
    # all regime days (up too): r5 and clv
    sp2 = {}
    for col in ["fall","rngrel","clv","lowwick","r5","r20"]:
        x = R.dropna(subset=[col]); sp2[col]=stats.spearmanr(x[col], x["ex"])[0]
    out["all regime days: spearman"] = pd.Series(sp2)
    out["all regime: ex by r5"] = tab("r5", 5, R)
    out["all regime: ex by lowwick"] = tab("lowwick", 4, R)
    # concentration of book gain
    S = R[R["pos"]>0]
    gs = S["gain"].sort_values(ascending=False)
    out["gain concentration"] = pd.Series({"n_pos_days":len(S),"total":gs.sum(),"top5":gs.head(5).sum(),"top10":gs.head(10).sum(),
        "share_positive":(gs>0).mean()})
    S2 = S.copy(); S2["yr"]=S2["day"].dt.year
    out["gain by year"] = S2.groupby("yr").agg(n=("gain","size"), gain=("gain","sum"), ret=("ret1","mean"))
    # day-clustered t of signal-day excess
    sg = R[R["fc"]>0]
    dd = sg.groupby("day")["ex"].sum()
    nd = sg.groupby("day")["ex"].size()
    m = dd.sum()/nd.sum()
    dev = sg.groupby("day")["ex"].apply(lambda s:(s-m).sum())
    se = np.sqrt((dev**2).sum())/nd.sum()
    out["signal ex clustered"] = pd.Series({"mean":m,"t":m/se,"days":len(dd),"cases":len(sg)})
    return out
