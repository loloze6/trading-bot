def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b))})
            d["fa"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            d["clv"] = (c - l) / (h - l).replace(0, np.nan)
            d["rng"] = (h - l) / c
            d["r1"] = c.pct_change()
            d["r3p"] = c / c.shift(3) - 1
            d["r10p"] = c / c.shift(10) - 1
            d["r20p"] = c / c.shift(20) - 1
            d["vol20"] = d["r1"].rolling(20).std()
            d["rng_rel"] = d["rng"] / d["rng"].rolling(20).mean()
            d["dd20"] = c / c.rolling(20).max() - 1
            d["up20"] = c / c.rolling(20).min() - 1
            d["vrel"] = b["volume"] / b["volume"].rolling(20).mean()
            for hz in (1, 3, 5, 10):
                d[f"f{hz}"] = c.shift(-hz) / c - 1
            d["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            d["year"] = pd.to_datetime(b["timestamp"]).dt.year
            d["alloc"] = b["postRebalance_current_allocation"]
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    # drift per coin over all windows for each horizon (non overlapping)
    for hz in (1, 3, 5, 10):
        g = D[D["pos"] % hz == 0]
        dr = g.groupby("coin")[f"f{hz}"].mean()
        D[f"x{hz}"] = D[f"f{hz}"] - D["coin"].map(dr)
    F = D[D["fa"]].copy()
    out = {}
    out["fa share and counts"] = pd.Series({"fa bars": len(F), "all bars": len(D),
                                          "fa by coin": str(F.groupby("coin").size().to_dict())})
    def tab(feat, hz, q=5):
        g = F[(F["pos"] % hz == 0)].dropna(subset=[feat, f"x{hz}"]).copy()
        g["q"] = pd.qcut(g[feat].rank(method="first"), q, labels=False)
        r = g.groupby("q").agg(feat_mean=(feat, "mean"), n=(f"x{hz}", "size"),
                               mean_x=(f"x{hz}", "mean"), sd=(f"x{hz}", "std"))
        r["t"] = r["mean_x"] / (r["sd"] / np.sqrt(r["n"]))
        rho, p = stats.spearmanr(g[feat], g[f"x{hz}"])
        r["spearman"] = rho; r["p"] = p
        return r.drop(columns="sd")
    for feat in ["clv", "rng_rel", "r1", "r3p", "r10p", "r20p", "dd20", "up20", "vol20", "vrel"]:
        for hz in (1, 5):
            out[f"{feat} h{hz}"] = tab(feat, hz)
    g = F.dropna(subset=["x1"])
    out["weekday h1"] = g.groupby("wd")["x1"].agg(["size", "mean", lambda s: s.mean()/(s.std()/np.sqrt(len(s)))])
    out["year h1"] = g.groupby("year")["x1"].agg(["size", "mean"])
    return out
