def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = b[[f"other_close_{k}" for k in range(1, 12) if f"other_close_{k}" in b.columns]].astype(float)
            for h_back in [1, 3, 5]:
                pass
            r1 = c / c.shift(1) - 1
            r3 = c / c.shift(3) - 1
            r5 = c / c.shift(5) - 1
            o1 = oc / oc.shift(1) - 1
            o3 = oc / oc.shift(3) - 1
            o5 = oc / oc.shift(5) - 1
            def dshare(o):
                n = o.notna().sum(axis=1).replace(0, np.nan)
                return (o < 0).sum(axis=1) / n, n
            d1, n1 = dshare(o1); d3, n3 = dshare(o3); d5, n5 = dshare(o5)
            f5 = c.shift(-5) / c - 1
            f3 = c.shift(-3) / c - 1
            vol20 = r1.rolling(20).std()
            idx = np.arange(0, len(b), 5)
            ts = pd.to_datetime(b["timestamp"])
            d = pd.DataFrame({"coin": coin, "w": w, "day": ts.dt.floor("D").iloc[idx].values,
                              "year": ts.dt.year.iloc[idx].values,
                              "r1": r1.iloc[idx].values, "r3": r3.iloc[idx].values, "r5": r5.iloc[idx].values,
                              "d1": d1.iloc[idx].values, "d3": d3.iloc[idx].values, "d5": d5.iloc[idx].values,
                              "nothers": n3.iloc[idx].values,
                              "f5": f5.iloc[idx].values, "vol20": vol20.iloc[idx].values,
                              "trend": b["regime_trend"].iloc[idx].values, "agit": b["regime_agitation"].iloc[idx].values})
            rows.append(d)
    D = pd.concat(rows).dropna(subset=["r3", "d3", "f5"])
    D["drift"] = D.groupby("coin")["f5"].transform("mean")
    D["u"] = D["f5"] - D["drift"]
    D["sd"] = D.groupby("coin")["f5"].transform("std")
    D["s"] = D["u"] / D["sd"]
    def tstat(s, days):
        dev = (s - s.mean())
        g = dev.groupby(days.values).sum()
        se = np.sqrt((g ** 2).sum()) / len(s)
        return s.mean() / se if se > 0 else np.nan
    def summ(df, by):
        out = []
        for k, g in df.groupby(by, observed=True):
            out.append(pd.Series({"n": len(g), "days": g["day"].nunique(), "mean_u%": 100 * g["u"].mean(),
                                  "t": tstat(g["u"], g["day"]), "strength": g["s"].mean()}, name=k))
        return pd.DataFrame(out)
    res = {}
    res["n others distribution"] = D["nothers"].value_counts().sort_index()
    # graded: among own-down, share-down buckets; for 1,3,5 day lookbacks
    for L in [1, 3, 5]:
        sub = D[D[f"r{L}"] < 0].dropna(subset=[f"d{L}"]).copy()
        sub["sb"] = pd.cut(sub[f"d{L}"], [-0.01, 0.25, 0.5, 0.75, 1.01], labels=["0-25", "25-50", "50-75", "75-100"])
        res[f"own down {L}d by share of others down"] = summ(sub, "sb")
        sub2 = D[D[f"r{L}"] > 0].dropna(subset=[f"d{L}"]).copy()
        sub2["sb"] = pd.cut(1 - sub2[f"d{L}"], [-0.01, 0.25, 0.5, 0.75, 1.01], labels=["0-25", "25-50", "50-75", "75-100"])
        res[f"own up {L}d by share of others up"] = summ(sub2, "sb")
    bw = D[(D["r3"] < 0) & (D["d3"] > 0.5)].copy()
    bw["tr"] = bw["trend"].astype(str) + "_" + bw["agit"].astype(str)
    res["broad fall 3d by regime"] = summ(bw, "tr")
    res["broad fall 3d by year"] = summ(bw, "year")
    bw["mag"] = pd.qcut(bw["r3"] / bw["vol20"], 3, labels=["deep", "mid", "shallow"])
    res["broad fall 3d by own depth (vol scaled)"] = summ(bw.dropna(subset=["mag"]), "mag")
    # book's largest days
    bd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            bd.append(d.assign(coin=coin, w=w))
    B = pd.concat(bd).dropna(subset=["book_return"])
    act = B[B["book_return"] != 0]
    q = act["book_return"].quantile([0.02, 0.98])
    res["book extremes"] = pd.DataFrame({
        "n": [ (act["book_return"] <= q.iloc[0]).sum(), (act["book_return"] >= q.iloc[1]).sum()],
        "mean book": [act.loc[act["book_return"] <= q.iloc[0], "book_return"].mean(), act.loc[act["book_return"] >= q.iloc[1], "book_return"].mean()],
        "mean coin": [act.loc[act["book_return"] <= q.iloc[0], "coin_return"].mean(), act.loc[act["book_return"] >= q.iloc[1], "coin_return"].mean()]},
        index=["worst 2%", "best 2%"])
    act = act.assign(wd=pd.to_datetime(act["day"]).dt.weekday)
    g = act.groupby("wd")["book_return"]
    res["active book by weekday t"] = pd.DataFrame({"n": g.count(), "mean": g.mean(), "t": g.mean() / (g.std() / np.sqrt(g.count()))})
    return res
