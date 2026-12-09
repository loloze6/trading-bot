def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            r28 = c / c.shift(28) - 1
            r7 = c / c.shift(7) - 1
            r1d = r1
            neg = (-r1).clip(lower=0); pos = r1.clip(lower=0)
            def share(x):
                s = x.rolling(28).sum()
                top = x.rolling(28).apply(lambda a: np.sort(a)[-3:].sum(), raw=True)
                return 1 - top / s
            ls = share(neg); gs = share(pos)
            vol28 = r1.rolling(28).std()
            vol90 = r1.rolling(90).std()
            fwd14 = c.shift(-14) / c - 1
            fwd3 = c.shift(-3) / c - 1
            df = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)), "r28": r28, "r7": r7, "r1": r1,
                               "ls": ls, "gs": gs, "vr": vol28 / vol90, "fwd14": fwd14, "fwd3": fwd3,
                               "tr": b["regime_trend"], "ag": b["regime_agitation"], "fc": b["forecast"],
                               "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                               "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                               "alloc": b["postRebalance_current_allocation"]})
            rows.append(df)
    A = pd.concat(rows)
    drift = A[A.pos % 14 == 0].groupby("coin")["fwd14"].mean()
    A["u14"] = A["fwd14"] - A["coin"].map(drift)
    G = A[(A.pos % 14 == 0)].dropna(subset=["u14", "r28", "ls", "gs"])
    out = {}
    def summ(g):
        return pd.Series({"n": len(g), "mean_u14": g.u14.mean(), "t": g.u14.mean() / (g.u14.std() / np.sqrt(len(g))) if len(g) > 2 else np.nan})
    G["side"] = np.where(G.r28 < 0, "down", "up")
    G["smooth"] = np.where(G.r28 < 0, G.ls, G.gs)
    G["sq"] = G.groupby("side")["smooth"].transform(lambda x: pd.qcut(x, 3, labels=False, duplicates="drop"))
    out["side x smooth tercile, all"] = G.groupby(["side", "sq"]).apply(summ)
    out["side x smooth tercile x agit"] = G.groupby(["ag", "side", "sq"]).apply(summ)
    out["trend x agit x side"] = G.groupby(["tr", "ag", "side"]).apply(summ)
    G["r28q"] = pd.qcut(G.r28, 5, labels=False)
    out["r28 quintile x agit"] = G.groupby(["ag", "r28q"]).apply(summ)
    G["vrq"] = pd.qcut(G.vr, 4, labels=False)
    out["vol28/vol90 quartile"] = G.groupby(["vrq"]).apply(summ)
    G["r7q"] = pd.qcut(G.r7, 5, labels=False)
    out["r7 quintile x agit"] = G.groupby(["ag", "r7q"]).apply(summ)
    # 3-day after large one-day moves, grid 3
    H = A[A.pos % 3 == 0].dropna(subset=["fwd3", "r1"]).copy()
    d3 = H.groupby("coin")["fwd3"].mean()
    H["u3"] = H.fwd3 - H.coin.map(d3)
    H["z"] = H.r1 / H.groupby("coin")["r1"].transform("std")
    H["zq"] = pd.cut(H.z, [-99, -2, -1, 1, 2, 99])
    out["3d after 1d move z, by agit"] = H.groupby(["ag", "zq"]).apply(lambda g: pd.Series({"n": len(g), "m": g.u3.mean(), "t": g.u3.mean() / (g.u3.std() / np.sqrt(len(g)))}))
    out["weekday 1d coin returns"] = A.groupby("wd")["r1"].agg(["count", "mean", lambda x: x.mean() / (x.std() / np.sqrt(len(x)))])
    return out
