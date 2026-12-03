def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            n = len(b)
            b["win"] = w; b["coin"] = coin
            b["pos"] = np.arange(n)
            b["fwd3"] = c.shift(-3) / c - 1
            b["fwd1"] = c.shift(-1) / c - 1
            b["r1"] = c / c.shift(1) - 1
            b["r3"] = c / c.shift(3) - 1
            b["r10"] = c / c.shift(10) - 1
            b["r20"] = c / c.shift(20) - 1
            sd = b["r1"].rolling(30, min_periods=20).std()
            b["s3"] = b["r3"] / (sd * np.sqrt(3))
            b["s10"] = b["r10"] / (sd * np.sqrt(10))
            b["s1"] = b["r1"] / sd
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["clv"] = (b["close"] - b["low"]) / rng
            b["wid"] = rng / c / sd
            hi20 = b["high"].rolling(20, min_periods=10).max(); lo20 = b["low"].rolling(20, min_periods=10).min()
            b["rp20"] = (c - lo20) / (hi20 - lo20)
            b["vrel"] = b["volume"] / b["volume"].rolling(30, min_periods=15).mean()
            fc = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")
            b["fc"] = fc
            # days in regime run
            grp = (fc != fc.shift()).cumsum()
            b["age"] = fc.groupby(grp).cumcount()
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.dayofweek
            b["vol30"] = sd
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    mean3 = B[B.pos % 3 == 0].groupby("coin")["fwd3"].mean()
    B["ex3"] = B["fwd3"] - B["coin"].map(mean3)
    G = B[(B.pos % 3 == 0) & B.fc & B.fwd3.notna()].copy()
    G["short"] = -G["ex3"]
    out = {}
    out["n grid fc"] = len(G)
    out["fc mean short excess"] = float(G.short.mean())
    def dec(col, q=5):
        d = G.dropna(subset=[col]).copy()
        d["q"] = pd.qcut(d[col], q, labels=False, duplicates="drop")
        r = d.groupby("q").agg(lo=(col, "min"), hi=(col, "max"), n=("short", "size"), mean=("short", "mean"), sd=("short", "std"))
        r["t"] = r["mean"] / (r["sd"] / np.sqrt(r["n"]))
        rho = stats.spearmanr(d[col], d["short"])
        r.loc["spearman", "mean"] = rho.correlation; r.loc["spearman", "t"] = rho.pvalue
        return r.drop(columns="sd")
    for col in ["s1", "s3", "s10", "r20", "clv", "wid", "rp20", "vrel", "age", "vol30"]:
        out["by " + col] = dec(col)
    wd = G.groupby("wd")["short"].agg(["size", "mean", "std"]); wd["t"] = wd["mean"] / (wd["std"] / np.sqrt(wd["size"]))
    out["by weekday"] = wd
    G["year"] = pd.to_datetime(G["timestamp"]).dt.year
    out["by year"] = G.groupby("year")["short"].agg(["size", "mean"])
    out["by coin"] = G.groupby("coin")["short"].agg(["size", "mean"])
    # book: daily returns on fc days
    D = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; D.append(d)
    D = pd.concat(D)
    out["book daily mean all days"] = float(D["book_return"].mean())
    return out
