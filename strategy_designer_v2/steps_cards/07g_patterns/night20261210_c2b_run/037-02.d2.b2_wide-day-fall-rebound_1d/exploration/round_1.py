def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]
            d = pd.DataFrame({"coin": coin, "win": w})
            d["pos"] = np.arange(len(b))
            d["ret1"] = c.pct_change()
            rng = (h - l) / c.shift(1)
            d["width"] = rng / rng.shift(1).rolling(20, min_periods=10).mean()
            d["clv"] = (c - l) / (h - l).replace(0, np.nan)
            d["ret5"] = c / c.shift(5) - 1
            d["ret20"] = c / c.shift(20) - 1
            d["dd20"] = c / h.rolling(20, min_periods=10).max() - 1
            d["vrel"] = b["volume"] / b["volume"].shift(1).rolling(20, min_periods=10).mean()
            d["vol20"] = d["ret1"].rolling(20, min_periods=10).std()
            d["z1"] = d["ret1"] / d["vol20"].shift(1)
            d["downrun"] = (d["ret1"] < 0).astype(int).groupby((d["ret1"] >= 0).cumsum()).cumsum()
            for k in (1, 3, 5, 10):
                d[f"f{k}"] = c.shift(-k) / c - 1
            d["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            d["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            d["fa"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            d["alloc"] = b["postRebalance_current_allocation"]
            d["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    mean_by = {}
    for k in (1, 3, 5, 10):
        g = A[A.pos % k == 0]
        mean_by[k] = g.groupby("coin")[f"f{k}"].mean()
    for k in (1, 3, 5, 10):
        A[f"x{k}"] = A[f"f{k}"] - A["coin"].map(mean_by[k])
    F = A[A.fa].copy()
    out = {}
    def tab(df, col, k=1, q=5, only=None):
        g = df[df.pos % k == 0].dropna(subset=[col, f"x{k}"]).copy()
        if only is not None: g = g[only(g)]
        g["b"] = pd.qcut(g[col].rank(method="first"), q, labels=False)
        r = g.groupby("b").agg(lo=(col, "min"), hi=(col, "max"), n=(f"x{k}", "size"),
                               mean=(f"x{k}", "mean"), sd=(f"x{k}", "std"))
        r["t"] = r["mean"] / (r["sd"] / np.sqrt(r["n"]))
        return r.drop(columns="sd").round(4)
    out["fa share of bars"] = float(F.shape[0] / A.shape[0])
    out["fa all f1 mean,t,n"] = str((F.x1.mean(), F.x1.mean()/F.x1.std()*np.sqrt(F.x1.notna().sum()), F.x1.notna().sum()))
    out["ret1 -> x1"] = tab(F, "ret1")
    out["ret1 -> x5"] = tab(F, "ret1", 5)
    out["z1 down -> x1"] = tab(F, "z1", 1, 4, lambda g: g.ret1 < 0)
    out["width down -> x1"] = tab(F, "width", 1, 4, lambda g: g.ret1 < 0)
    out["clv down -> x1"] = tab(F, "clv", 1, 4, lambda g: g.ret1 < 0)
    out["clv all -> x1"] = tab(F, "clv", 1, 5)
    out["ret5 -> x5"] = tab(F, "ret5", 5)
    out["ret20 -> x5"] = tab(F, "ret20", 5)
    out["dd20 -> x5"] = tab(F, "dd20", 5)
    out["dd20 -> x10"] = tab(F, "dd20", 10)
    out["vrel -> x3"] = tab(F, "vrel", 3)
    out["vol20 -> x5"] = tab(F, "vol20", 5)
    out["downrun -> x1"] = F.groupby(F.downrun.clip(upper=5)).x1.agg(["size", "mean", lambda s: s.mean()/s.std()*np.sqrt(len(s))])
    out["weekday -> x1"] = F.groupby("wd").x1.agg(["size", "mean", lambda s: s.mean()/s.std()*np.sqrt(len(s))])
    out["year -> x1"] = F.groupby("yr").x1.agg(["size", "mean"])
    out["coin -> x5"] = F[F.pos % 5 == 0].groupby("coin").x5.agg(["size", "mean"])
    return out
