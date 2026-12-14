def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); v = b["volume"].astype(float)
            r1 = c.pct_change()
            vol20 = r1.rolling(20).std()
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b))})
            d["z1"] = r1 / vol20
            d["r3z"] = (c / c.shift(3) - 1) / (vol20 * np.sqrt(3))
            d["r10z"] = (c / c.shift(10) - 1) / (vol20 * np.sqrt(10))
            d["vr"] = v / v.shift(1).rolling(20).mean()
            rng = (b["high"] - b["low"]).astype(float)
            d["clv"] = ((c - b["low"]) / rng.replace(0, np.nan))
            d["uwick"] = ((b["high"] - np.maximum(b["open"], c)) / rng.replace(0, np.nan))
            d["dist_hi20"] = (c / b["high"].rolling(20).max() - 1) / vol20
            d["fwd5"] = c.shift(-5) / c - 1
            d["fwd2"] = c.shift(-2) / c - 1
            d["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            d["ca"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            d["alloc"] = b["postRebalance_current_allocation"]
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    g = D[D["pos"] % 5 == 0].dropna(subset=["fwd5"])
    drift = g.groupby("coin")["fwd5"].mean()
    usd = g.groupby("coin")["fwd5"].std()
    g = g.assign(dev=g["fwd5"] - g["coin"].map(drift))
    g["short_dev"] = -g["dev"]
    G = g[g["ca"]].copy()
    out = {}
    out["regime grid cases"] = pd.Series({"ca_cases": len(G), "all_cases": len(g), "ca_mean_shortdev": G["short_dev"].mean(),
        "ca_t": stats.ttest_1samp(G["short_dev"], 0).statistic})
    def tab(col, bins):
        x = G.dropna(subset=[col]).copy()
        x["b"] = pd.cut(x[col], bins)
        return x.groupby("b", observed=True)["short_dev"].agg(["count", "mean", lambda s: s.mean()/(s.std()/np.sqrt(len(s))) if len(s)>2 else np.nan])
    out["CA by z1"] = tab("z1", [-99, -2, -1, -0.3, 0.3, 1, 2, 99])
    out["CA by r3z"] = tab("r3z", [-99, -1.5, -0.5, 0.5, 1.5, 99])
    out["CA by r10z"] = tab("r10z", [-99, -1.5, -0.5, 0.5, 1.5, 99])
    out["CA by vr"] = tab("vr", [0, 0.7, 1.0, 1.4, 2, 99])
    out["CA by clv"] = tab("clv", [-0.01, 0.2, 0.4, 0.6, 0.8, 1.01])
    out["CA by uwick"] = tab("uwick", [-0.01, 0.1, 0.25, 0.5, 1.01])
    out["CA by dist_hi20"] = tab("dist_hi20", [-99, -4, -2, -1, -0.3, 0.01])
    out["CA by weekday"] = G.groupby("wd")["short_dev"].agg(["count", "mean"])
    up = G[G["z1"] > 0.5]
    out["CA up days by clv"] = up.assign(b=pd.cut(up["clv"], [-0.01, 0.5, 0.8, 1.01])).groupby("b", observed=True)["short_dev"].agg(["count", "mean"])
    out["CA by coin"] = G.groupby("coin")["short_dev"].agg(["count", "mean"])
    out["CA by year"] = G.assign(y=G["win"]).groupby("win")["short_dev"].agg(["count", "mean"])
    sp = G[["short_dev", "z1", "r3z", "r10z", "vr", "clv", "uwick", "dist_hi20"]].corr(method="spearman")["short_dev"]
    out["CA spearman with short_dev"] = sp
    return out
