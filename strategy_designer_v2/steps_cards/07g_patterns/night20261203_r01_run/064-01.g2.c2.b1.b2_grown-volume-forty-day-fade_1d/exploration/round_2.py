def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            d = df.copy().reset_index(drop=True)
            c = d["close"].astype(float); v = d["volume"].astype(float)
            d["r1"] = c.pct_change()
            d["r5"] = c / c.shift(5) - 1
            d["vol20"] = d["r1"].rolling(20).std()
            d["rng"] = (d["high"] - d["low"]) / c
            d["rngrel"] = d["rng"] / d["rng"].rolling(30).mean()
            d["rng5rel"] = d["rng"].rolling(5).mean() / d["rng"].rolling(60).mean()
            d["hi20"] = c / c.rolling(20).max() - 1
            d["hi20z"] = d["hi20"] / d["vol20"]
            d["clpos"] = (c - d["low"]) / (d["high"] - d["low"]).replace(0, np.nan)
            d["clpos5"] = d["clpos"].rolling(5).mean()
            d["vspike"] = np.log(v / v.rolling(30).mean())
            d["uppwick"] = (d["high"] - np.maximum(d["open"], c)) / c / d["vol20"]
            for h in (5, 10):
                d[f"f{h}"] = c.shift(-h) / c - 1
            d["pos"] = np.arange(len(d))
            d["coin"] = coin; d["win"] = w
            d["day"] = pd.to_datetime(d["timestamp"]).dt.floor("D")
            d["reg"] = d["regime_trend"].astype(str) + " " + d["regime_agitation"].astype(str)
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    wnum = A["win"].str[1:].astype(int)
    A["half"] = np.where(wnum <= 12, "w1-12", "w13-18")
    feats = ["rng", "rngrel", "rng5rel", "hi20", "hi20z", "clpos", "clpos5", "vspike", "uppwick", "r5"]
    out = {}
    res = []
    for h in (5, 10):
        drift = A[A.pos % h == 0].groupby("coin")[f"f{h}"].mean()
        for reg in ("rising agitated", "rising calm"):
            G = A[(A.pos % h == 0) & (A.reg == reg)].copy()
            G["ex"] = G[f"f{h}"] - G["coin"].map(drift)
            G["exn"] = G["ex"] / (G["vol20"] * np.sqrt(h))
            G = G.dropna(subset=["ex"])
            for f in feats:
                g = G.dropna(subset=[f, "exn"]).copy()
                if len(g) < 20: continue
                g["fz"] = (g[f].rank(pct=True) - 0.5)
                # slope of excess on rank, day-clustered t
                X = g["fz"].values; y = g["ex"].values
                b = np.sum(X * (y - y.mean())) / np.sum(X * X)
                e = (X - X.mean()) * (y - y.mean() - b * (X - X.mean()))
                cl = pd.Series(e).groupby(g["day"].values).sum()
                se = np.sqrt(np.sum(cl ** 2)) / np.sum((X - X.mean()) ** 2)
                hs = {}
                for hh, gg in g.groupby("half"):
                    hs[hh] = stats.spearmanr(gg[f], gg["ex"])[0] if len(gg) > 10 else np.nan
                q = pd.qcut(g[f].rank(method="first"), 3, labels=False)
                m = g.groupby(q)["ex"].mean()
                res.append({"h": h, "reg": reg, "feat": f, "n": len(g), "days": g["day"].nunique(),
                            "slope": b, "t_cl": b / se, "ic_w1_12": hs.get("w1-12"), "ic_w13_18": hs.get("w13-18"),
                            "lo3": m.iloc[0], "hi3": m.iloc[-1]})
    out["features by regime, clustered"] = pd.DataFrame(res).round(4)
    return out
