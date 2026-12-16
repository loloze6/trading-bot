def explore(data):
    import numpy as np, pandas as pd
    out = {}
    bars = data["bars"]
    rows = []
    for c in bars:
        for w in bars[c]:
            b = bars[c][w].copy()
            b["ts"] = pd.to_datetime(b["timestamp"])
            b["day"] = b["ts"].dt.floor("D")
            d = b.groupby("day").last()
            d = d[["close", "high", "low", "postRebalance_total_value", "postRebalance_current_allocation",
                   "forecast", "regime_trend", "regime_agitation"]].copy()
            d.columns = ["close", "high", "low", "val", "alloc", "fc", "tr", "ag"]
            d["rc"] = (d["tr"] == "rising") & (d["ag"] == "calm")
            d["book_r"] = d["val"].shift(-1) / d["val"] - 1
            r1 = d["close"].pct_change()
            sd = r1.rolling(20).std()
            for p in (5, 10, 20, 60):
                d[f"ret{p}"] = d["close"] / d["close"].shift(p) - 1
                d[f"vs{p}"] = d[f"ret{p}"] / (sd * np.sqrt(p))
            d["up20"] = (r1 > 0).rolling(20).mean()
            d["near_hi20"] = (d["close"] / d["close"].rolling(20).max() - 1) / (sd * np.sqrt(20))
            for h in (5, 10):
                d[f"f{h}"] = d["close"].shift(-h) / d["close"] - 1
            d["pos"] = np.arange(len(d))
            d["coin"] = c; d["win"] = w; d["year"] = d.index.year
            rows.append(d.reset_index())
    D = pd.concat(rows, ignore_index=True)

    R = D[D["rc"] & D["book_r"].notna()]
    s = R.sort_values("book_r", ascending=False)
    out["book regime days: mean all / without top30 / without top30 & bottom30"] = pd.Series({
        "all": R["book_r"].mean(), "no_top30": s["book_r"].iloc[30:].mean(),
        "no_top_bot30": s["book_r"].iloc[30:-30].mean(),
        "top30_btc_eth_share": s.head(30)["coin"].isin(["BTCUSD", "ETHUSD"]).mean(),
        "top30_year_2020_share": (s.head(30)["year"] == 2020).mean()})

    def clus_reg(G, y, xs):
        g = G.dropna(subset=[y] + xs)
        X = np.column_stack([np.ones(len(g))] + [g[x].values for x in xs])
        Y = g[y].values
        XtX = np.linalg.inv(X.T @ X)
        beta = XtX @ X.T @ Y
        e = Y - X @ beta
        meat = np.zeros((X.shape[1], X.shape[1]))
        for _, idx in g.groupby("day").indices.items():
            sc = X[idx].T @ e[idx]; meat += np.outer(sc, sc)
        V = XtX @ meat @ XtX
        return pd.Series(beta[1:] / np.sqrt(np.diag(V)[1:]), index=xs), len(g), g["day"].nunique()

    res = []
    for h in (5, 10):
        G = D[D["rc"] & (D["pos"] % h == 0) & D[f"f{h}"].notna()].copy()
        mh = D[D["pos"] % h == 0].groupby("coin")[f"f{h}"].mean()
        G["ex"] = G[f"f{h}"] - G["coin"].map(mh)
        for xs in (["ret20"], ["vs20"], ["vs20", "ret20"], ["up20"], ["up20", "ret20"],
                   ["ret5"], ["ret10"], ["ret60"], ["vs60"], ["near_hi20"], ["near_hi20", "ret20"],
                   ["ret60", "ret20"]):
            t, n, nd = clus_reg(G, "ex", xs)
            res.append({"h": h, "x": "+".join(xs), "t_first": t.iloc[0],
                        "t_second": t.iloc[1] if len(t) > 1 else np.nan, "n": n, "days": nd})
    out["clustered t of excess fwd return on signals (rising calm grid)"] = pd.DataFrame(res)

    # graded inside positive ret20? and sign split
    G = D[D["rc"] & (D["pos"] % 5 == 0) & D["f5"].notna()].copy()
    m5 = D[D["pos"] % 5 == 0].groupby("coin")["f5"].mean()
    G["ex5"] = G["f5"] - G["coin"].map(m5)
    P = G[G["ret20"] > 0].dropna(subset=["vs20"])
    P["q"] = pd.qcut(P["vs20"].rank(method="first"), 3, labels=False)
    out["ret20>0, vs20 terciles: ex5"] = P.groupby("q").agg(n=("ex5", "size"), ex5=("ex5", "mean"),
                                                           ret20=("ret20", "mean"))
    G["q60"] = pd.qcut(G["ret60"].rank(method="first"), 4, labels=False)
    out["ret60 quartiles: ex5"] = G.groupby("q60").agg(n=("ex5", "size"), lo=("ret60", "min"), ex5=("ex5", "mean"))
    G["qh"] = pd.qcut(G["near_hi20"].rank(method="first"), 4, labels=False)
    out["near 20d high (swings) quartiles: ex5"] = G.groupby("qh").agg(n=("ex5", "size"), lo=("near_hi20", "min"), ex5=("ex5", "mean"))
    out["ret20 sign split by coin: ex5 pos / neg"] = G.assign(s=G["ret20"] > 0).groupby(["coin", "s"])["ex5"].agg(["size", "mean"]).unstack()
    out["ret20 sign split by year: ex5"] = G.assign(s=G["ret20"] > 0).groupby(["year", "s"])["ex5"].agg(["size", "mean"]).unstack()
    return out
