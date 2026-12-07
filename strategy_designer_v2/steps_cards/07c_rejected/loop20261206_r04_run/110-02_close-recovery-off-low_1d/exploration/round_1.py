def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    hs = [1, 3, 5, 10]
    drift = {}
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True).copy()
            rng = (df.high - df.low)
            r20 = rng.rolling(20, min_periods=20).mean()
            df["rec"] = (df.close - df.low) / r20
            df["shadow"] = (np.minimum(df.open, df.close) - df.low) / r20
            df["upper"] = (df.high - np.maximum(df.open, df.close)) / r20
            df["clv"] = (df.close - df.low) / rng.replace(0, np.nan)
            df["dret"] = df.close / df.close.shift(1) - 1
            df["dayrange"] = rng / r20
            df["low_vs_prev"] = (df.low / df.close.shift(1) - 1) / (r20 / df.close)
            df["ret5"] = df.close / df.close.shift(5) - 1
            df["fa"] = (df.regime_trend == "falling") & (df.regime_agitation == "agitated")
            for h in hs:
                df[f"f{h}"] = df.close.shift(-h) / df.close - 1
            df["pos"] = np.arange(len(df))
            df["coin"] = coin; df["win"] = w
            rows.append(df[["timestamp", "coin", "win", "pos", "fa", "rec", "shadow", "upper", "clv",
                            "dret", "dayrange", "low_vs_prev", "ret5"] + [f"f{h}" for h in hs]])
    A = pd.concat(rows, ignore_index=True)
    out = {}
    # drift per coin per h on full grid
    for h in hs:
        g = A[A.pos % h == 0]
        drift[h] = g.groupby("coin")[f"f{h}"].mean()
    def clus_t(x, y, ts):
        d = pd.DataFrame({"x": x, "y": y, "t": ts}).dropna()
        if len(d) < 30: return (np.nan, np.nan, len(d))
        xm = d.x - d.x.mean()
        b = (xm * (d.y - d.y.mean())).sum() / (xm ** 2).sum()
        res = d.y - d.y.mean() - b * xm
        s = (xm * res).groupby(d.t).sum()
        G = len(s)
        se = np.sqrt((s ** 2).sum() * G / (G - 1)) / (xm ** 2).sum()
        return (b, b / se, len(d))
    feats = ["rec", "shadow", "upper", "clv", "dret", "dayrange", "low_vs_prev", "ret5"]
    res = []
    for h in hs:
        g = A[(A.pos % h == 0) & A.fa].copy()
        g["ex"] = g[f"f{h}"] - g.coin.map(drift[h])
        for f in feats:
            b, t, n = clus_t(g[f], g["ex"], g["timestamp"])
            res.append({"h": h, "feat": f, "slope": b, "t": t, "n": n})
    out["slopes_FA"] = pd.DataFrame(res).pivot(index="feat", columns="h", values="t").round(2)
    # terciles of shadow and rec at h=3 FA
    for h in [3, 10]:
        g = A[(A.pos % h == 0) & A.fa].copy()
        g["ex"] = g[f"f{h}"] - g.coin.map(drift[h])
        for f in ["shadow", "rec", "clv", "dret"]:
            g["q"] = pd.qcut(g[f], 5, labels=False, duplicates="drop")
            out[f"q_{f}_h{h}"] = g.groupby("q")["ex"].agg(["mean", "count", lambda s: s.mean() / s.std() * np.sqrt(len(s))]).round(4)
    # non-FA comparison h=3
    res = []
    for h in [3]:
        g = A[(A.pos % h == 0) & ~A.fa].copy()
        g["ex"] = g[f"f{h}"] - g.coin.map(drift[h])
        for f in feats:
            b, t, n = clus_t(g[f], g["ex"], g["timestamp"])
            res.append({"feat": f, "t_nonFA": t, "n": n})
    out["slopes_nonFA_h3"] = pd.DataFrame(res).round(2)
    # by coin, rec and shadow h=3
    g = A[(A.pos % 3 == 0) & A.fa].copy()
    g["ex"] = g["f3"] - g.coin.map(drift[3])
    bc = []
    for c, gg in g.groupby("coin"):
        for f in ["rec", "shadow", "dret"]:
            b, t, n = clus_t(gg[f], gg["ex"], gg["timestamp"])
            bc.append({"coin": c, "feat": f, "t": t, "n": n})
    out["bycoin_h3"] = pd.DataFrame(bc).pivot(index="coin", columns="feat", values="t").round(2)
    g["year"] = pd.to_datetime(g.timestamp).dt.year
    by = []
    for y, gg in g.groupby("year"):
        for f in ["rec", "shadow", "dret"]:
            b, t, n = clus_t(gg[f], gg["ex"], gg["timestamp"])
            by.append({"year": y, "feat": f, "t": t, "n": n})
    out["byyear_h3"] = pd.DataFrame(by).pivot(index="year", columns="feat", values="t").round(2)
    out["FA_share"] = float(A.fa.mean())
    out["FA_drift_mean_ex_h3"] = float(g.ex.mean())
    return out
