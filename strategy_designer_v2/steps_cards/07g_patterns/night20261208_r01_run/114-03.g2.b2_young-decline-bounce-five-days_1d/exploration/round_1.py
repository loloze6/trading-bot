def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            n = len(b)
            for h in (1, 5, 10):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["r1"] = c.pct_change()
            b["r5"] = c / c.shift(5) - 1
            b["r10"] = c / c.shift(10) - 1
            b["r20"] = c / c.shift(20) - 1
            b["vol20"] = b["r1"].rolling(20).std()
            fall = (b["regime_trend"] == "falling").astype(int)
            grp = (fall != fall.shift()).cumsum()
            b["fage"] = fall.groupby(grp).cumsum()
            b["pos"] = np.arange(n)
            b["coin"] = coin
            b["win"] = w
            b["dayk"] = pd.to_datetime(b["timestamp"]).dt.floor("D").astype("int64")
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["alloc"] = b["postRebalance_current_allocation"]
            rows.append(b[["coin", "win", "pos", "dayk", "wd", "regime_trend", "regime_agitation",
                           "forecast", "alloc", "f1", "f5", "f10", "r1", "r5", "r10", "r20",
                           "vol20", "fage"]])
    df = pd.concat(rows, ignore_index=True)

    def grid(h):
        g = df[(df["pos"] % h == 0) & df[f"f{h}"].notna()].copy()
        m = g.groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g["coin"].map(m)
        return g

    def stats(g, by):
        out = []
        for k, s in g.groupby(by, observed=True):
            d = s.groupby("dayk")["ex"].sum()
            n = len(s)
            mu = s["ex"].mean()
            se = np.sqrt(((d - d.index.map(lambda x: 0)).pow(2).sum()
                          - 0) ) / n if n > 1 else np.nan
            # clustered SE of mean: sqrt(sum_day (sum dev)^2)/n
            dev = (s["ex"] - mu).groupby(s["dayk"]).sum()
            se = np.sqrt((dev ** 2).sum()) / n
            out.append({"grp": str(k), "n": n, "days": s["dayk"].nunique(),
                        "mean_ex_%": 100 * mu, "t": mu / se if se > 0 else np.nan})
        return pd.DataFrame(out)

    res = {}
    g5 = grid(5)
    g1 = grid(1)
    g10 = grid(10)
    res["5d by regime"] = stats(g5, ["regime_trend", "regime_agitation"])
    res["10d by regime"] = stats(g10, ["regime_trend", "regime_agitation"])
    fl5 = g5[g5["regime_trend"] == "falling"].copy()
    fl5["agebin"] = pd.cut(fl5["fage"], [0, 40, 80, 150, 1000])
    res["falling 5d by age (age counted inside window)"] = stats(fl5, "agebin")
    fl10 = g10[g10["regime_trend"] == "falling"].copy()
    fl10["agebin"] = pd.cut(fl10["fage"], [0, 40, 80, 150, 1000])
    res["falling 10d by age"] = stats(fl10, "agebin")
    for nm, g in (("5d", g5), ("10d", g10)):
        gg = g[g["r10"].notna()].copy()
        gg["q"] = gg.groupby("regime_trend")["r10"].transform(lambda x: pd.qcut(x, 5, labels=False, duplicates="drop"))
        res[f"{nm} by trend x past10d quintile"] = stats(gg, ["regime_trend", "q"])
    gg = g5[g5["r1"].notna()].copy()
    gg["q"] = pd.qcut(gg["r1"].abs() / gg["vol20"], 4, labels=False, duplicates="drop") * np.sign(gg["r1"])
    res["5d after 1d move scaled by vol (signed quartile)"] = stats(gg, "q")
    gv = g5[g5["vol20"].notna()].copy()
    gv["vq"] = pd.qcut(gv["vol20"], 4, labels=False)
    res["5d by vol20 quartile"] = stats(gv, "vq")
    res["1d by weekday"] = stats(g1, "wd")
    fl1 = g1[g1["regime_trend"] == "falling"]
    res["1d falling by weekday"] = stats(fl1, "wd")
    ga = g5[g5["regime_trend"] == "falling"].copy()
    ga["inpos"] = ga["alloc"].abs() > 1e-6
    res["falling 5d by in position"] = stats(ga, "inpos")
    # book days
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; d["win"] = w
            dd.append(d)
    D = pd.concat(dd)
    res["book days per window"] = D.groupby("win").agg(n=("book_return", "count"),
        book_mean_bps=("book_return", lambda x: 1e4 * x.mean()),
        coin_mean_bps=("coin_return", lambda x: 1e4 * x.mean()))
    return res
