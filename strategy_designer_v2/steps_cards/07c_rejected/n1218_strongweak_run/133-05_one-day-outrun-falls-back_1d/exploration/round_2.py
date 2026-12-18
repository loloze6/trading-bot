def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            O = pd.concat([b[f"other_close_{k}"].astype(float) for k in range(1, 12) if f"other_close_{k}" in b.columns], axis=1)
            v = b["volume"].astype(float)
            r1 = np.log(c / c.shift(1)); om1 = np.log(O / O.shift(1)).mean(axis=1)
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)), "ts": b["timestamp"].astype(str),
                              "gap1": r1 - om1, "mkt1": om1, "r1": r1,
                              "vz": np.log(v / v.rolling(20, min_periods=10).median().shift(1)),
                              "trend": b["regime_trend"], "agit": b["regime_agitation"]})
            m = d["gap1"].rolling(60, min_periods=20).mean(); s = d["gap1"].rolling(60, min_periods=20).std()
            d["z1"] = (d["gap1"] - m) / s
            for h in [1, 2, 3, 5]:
                d[f"f{h}"] = c.shift(-h) / c - 1
                d[f"rel{h}"] = np.log(c.shift(-h) / c) - np.log(O.shift(-h) / O).mean(axis=1)
                d[f"mf{h}"] = np.log(O.shift(-h) / O).mean(axis=1)
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    for h in [1, 2, 3, 5]:
        g = D[D["pos"] % h == 0]
        D[f"u{h}"] = D[f"f{h}"] - D["coin"].map(g.groupby("coin")[f"f{h}"].mean())

    def slope(g, y, x):
        g = g[[y, x, "ts"]].dropna()
        X = g[x] - g[x].mean(); Y = g[y]
        b = (X * Y).sum() / (X * X).sum(); e = Y - Y.mean() - b * X
        se = np.sqrt(((X * e).groupby(g["ts"].values).sum() ** 2).sum()) / (X * X).sum()
        return round(b * 100, 4), round(b / se, 2), len(g)

    out = {}
    res = []
    for h in [1, 2, 3, 5]:
        g = D[D["pos"] % h == 0]
        for y in ["u", "rel", "mf"]:
            for lab, sel in [("all", g["z1"].notna()), ("z1>0", g["z1"] > 0), ("z1<0", g["z1"] < 0)]:
                b, t, n = slope(g[sel], f"{y}{h}", "z1")
                res.append({"h": h, "y": y, "part": lab, "slope%perz": b, "t": t, "n": n})
    out["slopes on z1 (u=coin unusual, rel=vs others, mf=others' future)"] = pd.DataFrame(res)
    res = []
    for h in [1, 2]:
        g = D[(D["pos"] % h == 0) & (D["z1"] > 0)]
        for lab, sel in [("mkt up", g["mkt1"] > 0), ("mkt down", g["mkt1"] <= 0),
                         ("coin up", g["r1"] > 0), ("coin down", g["r1"] <= 0),
                         ("vol high", g["vz"] > 0.3), ("vol normal", g["vz"] <= 0.3)]:
            for y in ["u", "rel"]:
                b, t, n = slope(g[sel], f"{y}{h}", "z1")
                res.append({"h": h, "cond": lab, "y": y, "slope%perz": b, "t": t, "n": n})
    out["outrun side slopes by condition"] = pd.DataFrame(res)
    res = []
    g = D[(D["pos"] % 2 == 0) & (D["z1"] > 0)]
    for tr, gg in g.groupby("trend"):
        for y in ["u", "rel"]:
            b, t, n = slope(gg, f"{y}2", "z1"); res.append({"trend": tr, "y": y, "slope": b, "t": t, "n": n})
    for ag, gg in g.groupby("agit"):
        for y in ["u", "rel"]:
            b, t, n = slope(gg, f"{y}2", "z1"); res.append({"trend": "agit:" + ag, "y": y, "slope": b, "t": t, "n": n})
    out["outrun side h2 slopes by regime"] = pd.DataFrame(res)
    res = []
    g = D[(D["pos"] % 2 == 0) & (D["z1"] > 0)]
    for wn, gg in g.groupby("win"):
        b, t, n = slope(gg, "rel2", "z1"); res.append({"win": wn, "slope": b, "t": t, "n": n})
    out["outrun rel2 slope by window"] = pd.DataFrame(res)
    return out
