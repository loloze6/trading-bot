def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    H = [1, 3, 5, 10]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [k for k in b.columns if k.startswith("other_close_")]
            O = b[oc].astype(float)
            r3o = O / O.shift(3) - 1
            nvalid = r3o.notna().sum(axis=1)
            down = (r3o < 0).sum(axis=1)
            share = down / nvalid.replace(0, np.nan)
            own3 = c / c.shift(3) - 1
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                              "own3": own3, "share": share, "nvalid": nvalid,
                              "agit": b["regime_agitation"].values, "trend": b["regime_trend"].values,
                              "year": pd.to_datetime(b["timestamp"]).dt.year})
            for h in H:
                d[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D = D[D["nvalid"] >= 3]
    out = {}
    # drift per horizon: non-overlapping grid of all windows
    drift = {}
    for h in H:
        g = D[(D["pos"] % h == 0)]
        drift[h] = g[f"f{h}"].mean()
    out["drift"] = pd.Series(drift)
    D["owndir"] = np.sign(D["own3"])
    D["broad"] = np.where(D["owndir"] < 0, D["share"], 1 - D["share"])  # share moving with own
    D["bcat"] = pd.cut(D["broad"], [-0.01, 0.34, 0.5, 0.67, 0.84, 1.01], labels=["<1/3", "1/3-1/2", "1/2-2/3", "2/3-5/6", ">5/6"])
    res = []
    for h in [1, 3, 5, 10]:
        g = D[(D["pos"] % h == 0) & D[f"f{h}"].notna() & (D["owndir"] != 0)].copy()
        g["ex"] = (g[f"f{h}"] - drift[h]) * g["owndir"]  # continuation in own direction
        for agit in ["calm", "agitated"]:
            for side in [-1, 1]:
                for cat, gg in g[(g["agit"] == agit) & (g["owndir"] == side)].groupby("bcat", observed=True):
                    if len(gg) < 5: continue
                    t = gg["ex"].mean() / (gg["ex"].std() / np.sqrt(len(gg)))
                    res.append([h, agit, "fall" if side < 0 else "rise", cat, len(gg), round(gg["ex"].mean() * 100, 2), round(t, 2)])
    out["continuation_by_breadth"] = pd.DataFrame(res, columns=["h", "agit", "own", "with_share", "n", "cont_pct", "t"]).query("h in [1,5]")
    out["cont_h3_10"] = pd.DataFrame(res, columns=["h", "agit", "own", "with_share", "n", "cont_pct", "t"]).query("h in [3,10]")
    # tested situation per coin, calm, own fall, share>0.5, h5
    g = D[(D["pos"] % 5 == 0) & D["f5"].notna() & (D["agit"] == "calm") & (D["own3"] < 0) & (D["share"] > 0.5)].copy()
    g["short_ex"] = -(g["f5"] - drift[5])
    out["tested_by_coin"] = g.groupby("coin")["short_ex"].agg(["count", "mean"])
    out["tested_by_year"] = g.groupby("year")["short_ex"].agg(["count", "mean"])
    out["tested_by_trend"] = g.groupby("trend")["short_ex"].agg(["count", "mean"])
    # graded: size of own 3d fall
    g["mag"] = pd.qcut(g["own3"], 3, labels=["big", "mid", "small"])
    out["tested_by_ownfall"] = g.groupby("mag", observed=True)["short_ex"].agg(["count", "mean"])
    return out
