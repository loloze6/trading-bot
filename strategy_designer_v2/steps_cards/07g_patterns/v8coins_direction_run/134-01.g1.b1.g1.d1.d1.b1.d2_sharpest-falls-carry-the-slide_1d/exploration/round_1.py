def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            vol = r.rolling(20).std()
            z = r / vol
            df = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)),
                               "r": r, "z": z, "zlag2": z.shift(2),
                               "slide2": c / c.shift(2) - 1,
                               "slide_z": (c / c.shift(2) - 1) / vol.shift(2),
                               "ret5p": c / c.shift(5) - 1,
                               "z5": (c / c.shift(5) - 1) / (vol * np.sqrt(5)),
                               "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "alloc": b["postRebalance_current_allocation"].astype(float),
                               "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                               "vol": vol})
            for h in (1, 5, 10, 20):
                df[f"f{h}"] = c.shift(-h) / c - 1
            df["reg"] = df["trend"].astype(str) + " " + df["agit"].astype(str)
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    # drift per coin (20d grid)
    def grid(d, h):
        return d[d["pos"] % h == 0].dropna(subset=[f"f{h}"])
    g20 = grid(D, 20)
    drift20 = g20.groupby("coin")["f20"].mean()
    g10 = grid(D, 10); drift10 = g10.groupby("coin")["f10"].mean()
    g5 = grid(D, 5); drift5 = g5.groupby("coin")["f5"].mean()
    out["regime 20d grid"] = g20.groupby("reg")["f20"].agg(["count", "mean", "median"])
    # event: sharp fall 2 days ago
    for h, dr in ((5, drift5), (10, drift10), (20, drift20)):
        E = D[(D["zlag2"] <= -2)].dropna(subset=[f"f{h}"]).copy()
        E["cell"] = E["pos"] // h
        E = E.drop_duplicates(["coin", "w", "cell"])
        E["ex"] = E[f"f{h}"] - E["coin"].map(dr)
        E["kind"] = np.where(E["slide2"] <= 0, "slide", "rebound")
        E["calm"] = E["agit"]
        res = E.groupby(["calm", "kind"])["ex"].agg(["count", "mean",
                lambda x: x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan])
        out[f"sharpfall t-2 by agit/kind h{h}"] = res
    # graded: in falling calm, 5d scaled return vs future excess 10d
    for h, dr in ((5, drift5), (10, drift10), (20, drift20)):
        G = grid(D, h).dropna(subset=["z5"]).copy()
        G["ex"] = G[f"f{h}"] - G["coin"].map(dr)
        G["q"] = pd.qcut(G["z5"], 5, labels=False, duplicates="drop")
        out[f"z5 quintile all h{h}"] = G.groupby("q")["ex"].agg(["count", "mean"])
        rk = {}
        for reg, gg in G.groupby("reg"):
            if len(gg) > 30:
                rr = stats.spearmanr(gg["z5"], gg["ex"])
                rk[reg] = (len(gg), round(rr.correlation, 3), round(rr.pvalue, 4))
        out[f"z5 vs ex spearman by regime h{h}"] = pd.DataFrame(rk, index=["n", "rho", "p"]).T
    # weekday daily returns by regime agit
    out["weekday"] = D.groupby("wd")["f1"].agg(["count", "mean", lambda x: x.mean() / (x.std() / np.sqrt(len(x)))])
    # vol level: vol percentile vs next 20
    G = g20.dropna(subset=["vol"]).copy(); G["ex"] = G["f20"] - G["coin"].map(drift20)
    G["vq"] = G.groupby("coin")["vol"].transform(lambda x: pd.qcut(x.rank(method="first"), 4, labels=False))
    out["vol quartile in coin -> ex20"] = G.groupby("vq")["ex"].agg(["count", "mean", "std"])
    # book
    dd = []
    for coin, ws in data["days"].items():
        for w, d in ws.items():
            dd.append(d.assign(coin=coin, w=w))
    DD = pd.concat(dd)
    out["book by window"] = DD.groupby("w")["book_return"].agg(["count", "sum"])
    tr = pd.concat([t.assign(coin=c) for c, ws in data["trades"].items() for t in ws.values() if len(t)])
    out["trades"] = tr.groupby("side")["net_profit_loss_percent"].agg(["count", "mean", "median", "std"])
    return out
