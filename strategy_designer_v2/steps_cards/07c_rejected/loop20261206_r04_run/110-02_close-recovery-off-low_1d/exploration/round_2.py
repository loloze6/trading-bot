def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    hs = [1, 2, 3, 5]
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True).copy()
            rng = (df.high - df.low)
            r20 = rng.rolling(20, min_periods=20).mean()
            df["rec"] = (df.close - df.low) / r20
            df["shadow"] = (np.minimum(df.open, df.close) - df.low) / r20
            df["offhigh"] = (df.high - df.close) / r20
            df["clv"] = (df.close - df.low) / rng.replace(0, np.nan)
            df["dret_r"] = (df.close / df.close.shift(1) - 1) / (r20 / df.close)
            df["ret3_r"] = (df.close / df.close.shift(3) - 1) / (r20 / df.close)
            df["body_r"] = (df.close - df.open) / r20
            df["fa"] = (df.regime_trend == "falling") & (df.regime_agitation == "agitated")
            for h in hs:
                df[f"f{h}"] = df.close.shift(-h) / df.close - 1
            df["pos"] = np.arange(len(df))
            df["coin"] = coin
            rows.append(df[["timestamp", "coin", "pos", "fa", "rec", "shadow", "offhigh", "clv",
                            "dret_r", "ret3_r", "body_r"] + [f"f{h}" for h in hs]])
    A = pd.concat(rows, ignore_index=True)
    drift = {h: A[A.pos % h == 0].groupby("coin")[f"f{h}"].mean() for h in hs}
    def clus_t(x, y, ts):
        d = pd.DataFrame({"x": x, "y": y, "t": ts}).dropna()
        if len(d) < 20: return (np.nan, np.nan, len(d), np.nan)
        xm = d.x - d.x.mean()
        b = (xm * (d.y - d.y.mean())).sum() / (xm ** 2).sum()
        res = d.y - d.y.mean() - b * xm
        s = (xm * res).groupby(d.t).sum()
        G = len(s)
        se = np.sqrt((s ** 2).sum() * G / (G - 1)) / (xm ** 2).sum()
        return (b, b / se, len(d), G)
    out = {}
    feats = ["rec", "shadow", "offhigh", "clv", "dret_r", "ret3_r", "body_r"]
    res = []
    for h in hs:
        g = A[(A.pos % h == 0) & A.fa].copy()
        g["ex"] = g[f"f{h}"] - g.coin.map(drift[h])
        for f in feats:
            b, t, n, G = clus_t(g[f], g["ex"], g["timestamp"])
            res.append({"h": h, "feat": f, "t": t})
        out[f"n_h{h}"] = f"{len(g.dropna(subset=['ex','rec']))} cases, mean ex {g.ex.mean():.4f}, t {g.ex.mean()/g.ex.std()*np.sqrt(g.ex.notna().sum()):.2f}"
    out["slopes_FA"] = pd.DataFrame(res).pivot(index="feat", columns="h", values="t").round(2)
    for h in [1, 3]:
        g = A[(A.pos % h == 0) & A.fa].copy()
        g["ex"] = g[f"f{h}"] - g.coin.map(drift[h])
        for f in ["offhigh", "dret_r", "ret3_r"]:
            g["q"] = pd.qcut(g[f], 5, labels=False, duplicates="drop")
            out[f"q_{f}_h{h}"] = g.groupby("q").agg(xmean=(f, "mean"), ex=("ex", "mean"), n=("ex", "count"),
                                                     t=("ex", lambda s: s.mean() / s.std() * np.sqrt(len(s)))).round(4)
    g = A[(A.pos % 1 == 0) & A.fa].copy()
    g["ex"] = g["f1"] - g.coin.map(drift[1])
    g["year"] = pd.to_datetime(g.timestamp).dt.year
    bc = []
    for key, gg in list(g.groupby("coin")) + list(g.groupby("year")):
        for f in ["offhigh", "dret_r"]:
            b, t, n, G = clus_t(gg[f], gg["ex"], gg["timestamp"])
            bc.append({"grp": str(key), "feat": f, "t": t, "n": n})
    out["h1_by_coin_year"] = pd.DataFrame(bc).pivot(index="grp", columns="feat", values="t").round(2)
    # opposite: in FA, down-day (body<0) vs up day h1,h3
    for h in [1, 3]:
        gg = A[(A.pos % h == 0) & A.fa].copy()
        gg["ex"] = gg[f"f{h}"] - gg.coin.map(drift[h])
        gg["down"] = gg.body_r < 0
        out[f"downday_h{h}"] = gg.groupby("down")["ex"].agg(["mean", "count"]).round(4)
    return out
