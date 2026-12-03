def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, ws in bars.items():
        for h in (5, 10, 20):
            rs = []
            for w, df in ws.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"]; v = df["volume"]
            f = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(df))})
            f["inreg"] = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "agitated")
            lr = np.log(c).diff()
            f["r1"] = lr
            f["r5"] = np.log(c / c.shift(5))
            f["r10"] = np.log(c / c.shift(10))
            f["r20"] = np.log(c / c.shift(20))
            f["vol20"] = lr.rolling(20).std()
            f["z1"] = lr / f["vol20"]
            f["z5"] = f["r5"] / (f["vol20"] * np.sqrt(5))
            f["z20"] = f["r20"] / (f["vol20"] * np.sqrt(20))
            f["volchg"] = np.log(lr.rolling(10).std() / lr.rolling(40).std())
            f["nearhi"] = np.log(c / c.rolling(20).max())
            f["rng"] = np.log(df["high"] / df["low"]) / (np.log(df["high"] / df["low"]).rolling(20).mean())
            f["clpos"] = (c - df["low"]) / (df["high"] - df["low"]).replace(0, np.nan)
            f["vratio"] = np.log(v.rolling(30).mean() / v.shift(30).rolling(30).mean())
            f["v5"] = np.log(v.rolling(5).mean() / v.rolling(30).mean())
            f["wd"] = pd.to_datetime(df["timestamp"]).dt.weekday
            for h in (5, 10, 20):
                fr = c.shift(-h) / c - 1
                f[f"f{h}"] = fr - drift[(coin, h)]
                f[f"g{h}"] = (f["pos"] % h == 0)
            rows.append(f)
    A = pd.concat(rows)
    R = A[A.inreg]
    feats = ["r1", "z1", "r5", "z5", "r10", "r20", "z20", "vol20", "volchg", "nearhi", "rng", "clpos", "vratio", "v5"]
    res = []
    for h in (5, 10, 20):
        G = R[R[f"g{h}"]]
        for ft in feats:
            d = G[[ft, f"f{h}"]].dropna()
            if len(d) < 20: continue
            sl = stats.linregress(d[ft], d[f"f{h}"])
            rho = stats.spearmanr(d[ft], d[f"f{h}"])[0]
            res.append([h, ft, len(d), sl.slope, sl.slope / sl.stderr, rho])
    out["feature_slopes"] = pd.DataFrame(res, columns=["h", "feat", "n", "slope", "t", "rho"])
    G = R[R["g10"]].dropna(subset=["f10"])
    out["mean_excess_10d_inregime"] = pd.Series({"mean": G.f10.mean(), "t": G.f10.mean() / (G.f10.std() / np.sqrt(len(G))), "n": len(G)})
    out["by_coin_10d"] = G.groupby("coin").f10.agg(["mean", "count"])
    out["weekday_next1"] = R.assign(n1=R.groupby(["coin", "w"]).r1.shift(-1)).groupby("wd").n1.agg(["mean", "count", lambda x: x.mean() / (x.std() / np.sqrt(len(x)))])
    for ft in ["z20", "nearhi", "volchg", "r5"]:
        g = R[R["g10"]].dropna(subset=[ft, "f10"])
        g = g.assign(q=pd.qcut(g[ft], 5, labels=False, duplicates="drop"))
        out[f"q_{ft}_f10"] = g.groupby("q").f10.agg(["mean", "count"])
    # book
    dd = []
    for coin, ws in data["days"].items():
        for w, df in ws.items():
            b = bars[coin][w]
            reg = b.groupby(pd.to_datetime(b["timestamp"]).dt.floor("D")).apply(lambda x: (x.regime_trend.iloc[-1] == "rising") and (x.regime_agitation.iloc[-1] == "agitated"))
            x = df.copy(); x["day"] = pd.to_datetime(x["day"]).dt.floor("D")
            x["reg"] = x["day"].map(reg).shift(1)
            x["coin"] = coin; x["w"] = w
            dd.append(x)
    D = pd.concat(dd)
    D = D[D.reg == True]
    out["book_by_window"] = D.groupby("w").agg(br=("book_return", "mean"), cr=("coin_return", "mean"), n=("book_return", "count"))
    return out
