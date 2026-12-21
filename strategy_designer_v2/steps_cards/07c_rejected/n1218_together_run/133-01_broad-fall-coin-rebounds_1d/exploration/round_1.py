def explore(data):
    import numpy as np, pandas as pd
    H = [1, 3, 5, 10]
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            cols = [f"other_close_{k}" for k in range(1, 12) if f"other_close_{k}" in b.columns]
            O = b[cols].astype(float)
            or3 = O / O.shift(3) - 1
            n = or3.notna().sum(axis=1).replace(0, np.nan)
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "day": pd.to_datetime(b["timestamp"]).dt.strftime("%Y%m%d"),
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "r3": c / c.shift(3) - 1,
                "share": (or3 < 0).sum(axis=1) / n,
                "om3": or3.mean(axis=1),
                "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values,
            })
            for h in H:
                df[f"f{h}"] = c.shift(-h) / c - 1
                df[f"of{h}"] = (O.shift(-h) / O - 1).mean(axis=1)
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)

    def tstat(x, days):
        x = np.asarray(x, float); m = x.mean(); dev = x - m
        S = pd.Series(dev).groupby(np.asarray(days)).sum(); Dn = len(S)
        if Dn < 3: return np.nan, Dn
        se = np.sqrt((S ** 2).sum() * Dn / (Dn - 1)) / len(x)
        return m / se, Dn

    G = {}
    for h in H:
        g = D[D["pos"] % h == 0].copy()
        drift = g.groupby("coin")[f"f{h}"].mean()
        g["u"] = g[f"f{h}"] - g["coin"].map(drift)
        g["rel"] = g[f"f{h}"] - g[f"of{h}"]
        g = g.dropna(subset=["u", "r3", "share", "rel"])
        g["side"] = np.where(g["r3"] < 0, "fall", "rise")
        # breadth with the coin: share of others moving the coin's way
        g["with"] = np.where(g["side"] == "fall", g["share"], 1 - g["share"])
        g["wbin"] = pd.cut(g["with"], [-0.01, 0.25, 0.5, 0.75, 1.0], labels=["0-25", "25-50", "50-75", "75-100"])
        G[h] = g

    def summ(g, keys):
        out = []
        for k, s in g.groupby(keys, observed=True):
            if len(s) < 10: continue
            tu, dn = tstat(s["u"], s["day"]); tr, _ = tstat(s["rel"], s["day"])
            out.append(dict(key=str(k), n=len(s), days=dn, mean_u=s["u"].mean(), t_u=tu,
                            mean_rel=s["rel"].mean(), t_rel=tr))
        return pd.DataFrame(out)

    res = {}
    res["h5 side x breadth-with"] = summ(G[5], ["side", "wbin"])
    allh = []
    for h in H:
        t = summ(G[h], ["side", "wbin"]); t.insert(0, "h", h); allh.append(t)
    res["all h side x breadth"] = pd.concat(allh)[["h", "key", "n", "days", "mean_u", "t_u", "mean_rel", "t_rel"]]
    g5 = G[5]
    bf = g5[(g5.side == "fall") & (g5["with"] > 0.5)].copy()
    bf["depth_q"] = pd.qcut(bf["r3"], 4, labels=["deep", "q2", "q3", "shallow"])
    res["h5 broad falls by depth"] = summ(bf, ["depth_q"])
    res["h5 broad falls by trend"] = summ(bf, ["trend"])
    res["h5 broad falls by agit"] = summ(bf, ["agit"])
    res["h5 broad falls by year"] = summ(bf, ["year"])
    res["h5 broad falls by coin"] = summ(bf, ["coin"])
    # idiosyncratic part of the 3-day move: coin minus others' mean
    g5 = g5.copy(); g5["idio"] = g5["r3"] - g5["om3"]
    g5["iq"] = pd.qcut(g5["idio"], 5, labels=["i1low", "i2", "i3", "i4", "i5high"])
    res["h5 by idio move quintile"] = summ(g5, ["iq"])
    g5["mq"] = pd.qcut(g5["om3"], 5, labels=["m1low", "m2", "m3", "m4", "m5high"])
    res["h5 by others mean 3d quintile"] = summ(g5, ["mq"])
    return res
