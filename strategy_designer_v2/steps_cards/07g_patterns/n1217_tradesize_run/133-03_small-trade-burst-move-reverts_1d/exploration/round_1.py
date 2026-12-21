def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            if len(b) < 40: continue
            c = b["close"]; tc = b["trade_count"].astype(float); v = b["volume"].astype(float)
            size = v / tc.replace(0, np.nan)
            r1 = c.pct_change()
            vol = r1.rolling(30).std()
            cr = tc / tc.shift(1).rolling(30).mean()
            sr = size / size.shift(1).rolling(30).mean()
            vr = v / v.shift(1).rolling(30).mean()
            r3 = c / c.shift(3) - 1
            f2 = c.shift(-2) / c - 1
            f5 = c.shift(-5) / c - 1
            d = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)), "z1": r1 / vol, "r1": r1,
                              "cr": cr, "sr": sr, "vr": vr, "z3": r3 / (vol * np.sqrt(3)), "f2": f2, "f5": f5,
                              "fc": b["forecast"], "alloc": b["postRebalance_current_allocation"],
                              "trend": b["regime_trend"], "agit": b["regime_agitation"],
                              "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                              "yr": pd.to_datetime(b["timestamp"]).dt.year})
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    mean2 = D[D.pos % 2 == 0].groupby("coin")["f2"].mean()
    mean5 = D[D.pos % 5 == 0].groupby("coin")["f5"].mean()
    D["x2"] = D["f2"] - D.coin.map(mean2)
    D["x5"] = D["f5"] - D.coin.map(mean5)
    G2 = D[(D.pos % 2 == 0)].dropna(subset=["x2", "z1", "cr", "sr"]).copy()
    G5 = D[(D.pos % 5 == 0)].dropna(subset=["x5", "z1", "cr", "sr"]).copy()
    def summ(g, col):
        x = g[col]
        return pd.Series({"n": len(x), "mean%": 100 * x.mean(), "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})
    out = {}
    # directed continuation: sign of day move times excess return
    for G, col in [(G2, "x2"), (G5, "x5")]:
        G["dir"] = np.sign(G["z1"]) * G[col]
        G["crq"] = pd.qcut(G["cr"], 5, labels=False, duplicates="drop")
        G["srq"] = pd.qcut(G["sr"], 5, labels=False, duplicates="drop")
        G["zq"] = pd.qcut(G["z1"].abs(), 5, labels=False, duplicates="drop")
        out[f"{col} dir by count-ratio quint"] = G.groupby("crq").apply(lambda g: summ(g, "dir"))
        out[f"{col} dir by size-ratio quint"] = G.groupby("srq").apply(lambda g: summ(g, "dir"))
        out[f"{col} dir by |z1| quint"] = G.groupby("zq").apply(lambda g: summ(g, "dir"))
        out[f"{col} dir by up/down day x size hi/lo"] = G.assign(up=G.z1 > 0, big=G.sr > 1).groupby(["up", "big"]).apply(lambda g: summ(g, "dir"))
        out[f"{col} dir by regime"] = G.groupby(["trend", "agit"]).apply(lambda g: summ(g, "dir"))
        out[f"{col} raw excess by regime"] = G.groupby(["trend", "agit"]).apply(lambda g: summ(g, col))
    G2["sit"] = (G2.cr > 1) & (G2.sr < 1)
    out["x2 dir in situation by up/down"] = G2[G2.sit].assign(up=G2.z1 > 0).groupby("up").apply(lambda g: summ(g, "dir"))
    out["x2 raw by weekday"] = G2.groupby("wd").apply(lambda g: summ(g, "x2"))
    out["x5 dir by 3day z quint"] = G5.assign(q=pd.qcut(G5.z3, 5, labels=False)).groupby("q").apply(lambda g: summ(g.assign(d=g["x5"]), "d"))
    # book by regime
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            bb = data["bars"][coin][w].reset_index(drop=True)
            dd.append(pd.DataFrame({"br": d["book_return"].values, "trend": bb["regime_trend"].shift(1).values[:len(d)],
                                    "agit": bb["regime_agitation"].shift(1).values[:len(d)]}))
    DD = pd.concat(dd).dropna()
    out["book coin-day ret by regime"] = DD.groupby(["trend", "agit"])["br"].agg(["count", "mean"]).assign(mean_bps=lambda x: x["mean"] * 1e4)
    return out
