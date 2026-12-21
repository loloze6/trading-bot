def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r3 = c / c.shift(3) - 1
            oc = [k for k in b.columns if k.startswith("other_close_")]
            O = b[oc].astype(float)
            o3 = O / O.shift(3) - 1
            avail = o3.notna().sum(axis=1)
            share = (o3 < 0).sum(axis=1) / avail.replace(0, np.nan)
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                              "r3": r3, "share": share, "avail": avail,
                              "omean": o3.mean(axis=1),
                              "fc": b["forecast"].astype(float),
                              "ag": b["regime_agitation"], "tr": b["regime_trend"],
                              "year": pd.to_datetime(b["timestamp"]).dt.year,
                              "day": pd.to_datetime(b["timestamp"]).dt.floor("D")})
            for h in [5, 10]:
                d[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    for h in [5, 10]:
        m = D[D["pos"] % h == 0].groupby("coin")[f"f{h}"].mean()
        D[f"x{h}"] = D[f"f{h}"] - D["coin"].map(m)
    def tst(g, col):
        g = g.dropna(subset=[col])
        n = len(g)
        if n < 5: return (n, np.nan, np.nan, 0)
        m = g[col].mean()
        dev = (g[col] - m).groupby(g["day"]).sum()
        G = len(dev)
        se = np.sqrt((dev**2).sum() * G / (G - 1)) / n
        return (n, round(100*m, 3), round(m/se, 2), G)
    out = {}
    calm = D["ag"] == "calm"
    bf = calm & (D["r3"] < 0) & (D["share"] > 0.5)
    res = []
    for h in [5, 10]:
        for off in range(h if h == 5 else 5):
            g = D[bf & ((D["pos"] - off) % h == 0)]
            n, m, t, G = tst(g, f"x{h}")
            res.append({"h": h, "offset": off, "n": n, "mean%": m, "t": t, "days": G})
    out["calm_broadfall_grid_offsets"] = pd.DataFrame(res)
    # forecast<0 bars vs my situation
    res = []
    for name, mask in [("fc<0", D["fc"] < 0), ("mine", bf), ("mine&fc<0", bf & (D["fc"] < 0)),
                       ("fc<0 not mine", (D["fc"] < 0) & ~bf),
                       ("share>=0.9", bf & (D["share"] >= 0.9)),
                       ("share 0.5-0.9", bf & (D["share"] < 0.9)),
                       ("bf falling", bf & (D["tr"] == "falling")),
                       ("bf not falling", bf & (D["tr"] != "falling")),
                       ("bf share>=0.9 falling", bf & (D["share"] >= 0.9) & (D["tr"] == "falling")),
                       ("agit bf share>=0.9", (D["ag"] == "agitated") & (D["r3"] < 0) & (D["share"] >= 0.9)),
                       ("calm broadrise share<=0.1", calm & (D["r3"] > 0) & (D["share"] <= 0.1))]:
        for h in [5, 10]:
            g = D[mask & (D["pos"] % h == 0)]
            n, m, t, G = tst(g, f"x{h}")
            res.append({"set": name, "h": h, "n": n, "mean%": m, "t": t, "days": G})
    out["sets"] = pd.DataFrame(res)
    # graded on others' mean 3d return within calm falls, all bars per offsets 0 grid h5
    g = D[calm & (D["r3"] < 0) & (D["pos"] % 5 == 0)].dropna(subset=["x5", "omean"]).copy()
    g["q"] = pd.qcut(g["omean"], 4, labels=False)
    out["calm_fall_by_others_mean_q"] = g.groupby("q").agg(n=("x5", "size"), om=("omean", "mean"), x5=("x5", "mean")).assign(om=lambda x: 100*x.om, x5=lambda x: 100*x.x5).round(3)
    out["avail_dist"] = D.loc[bf, "avail"].value_counts().sort_index()
    out["share_ge09_by_year_x5"] = D[bf & (D["share"] >= 0.9) & (D["pos"] % 5 == 0)].groupby("year")["x5"].agg(["count", "mean"]).assign(mean=lambda x: 100*x["mean"]).round(3)
    return out
