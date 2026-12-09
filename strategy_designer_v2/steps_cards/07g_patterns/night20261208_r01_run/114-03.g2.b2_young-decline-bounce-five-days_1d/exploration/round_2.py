def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats as st
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            n = len(b)
            for h in (5, 10):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["r1"] = c.pct_change()
            b["r10"] = c / c.shift(10) - 1
            b["r20"] = c / c.shift(20) - 1
            b["vol20"] = b["r1"].rolling(20).std()
            hi = b["high"].astype(float).rolling(20).max()
            lo = b["low"].astype(float).rolling(20).min()
            b["rpos"] = (c - lo) / (hi - lo)
            fall = (b["regime_trend"] == "falling").astype(int)
            grp = (fall != fall.shift()).cumsum()
            b["fage"] = fall.groupby(grp).cumsum()
            b["pos"] = np.arange(n)
            b["coin"] = coin
            b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["dayk"] = pd.to_datetime(b["timestamp"]).dt.floor("D").astype("int64")
            rows.append(b[["coin", "win", "year", "pos", "dayk", "regime_trend", "regime_agitation",
                           "f5", "f10", "r1", "r10", "r20", "vol20", "rpos", "fage"]])
    df = pd.concat(rows, ignore_index=True)

    def grid(h):
        g = df[(df["pos"] % h == 0) & df[f"f{h}"].notna()].copy()
        m = g.groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g["coin"].map(m)
        return g

    def stats(g, by):
        out = []
        for k, s in g.groupby(by, observed=True):
            n = len(s); mu = s["ex"].mean()
            dev = (s["ex"] - mu).groupby(s["dayk"]).sum()
            se = np.sqrt((dev ** 2).sum()) / n
            out.append({"grp": str(k), "n": n, "days": s["dayk"].nunique(),
                        "mean_ex_%": 100 * mu, "t": mu / se if se > 0 else np.nan})
        return pd.DataFrame(out)

    def slope(s, x):
        s = s[s[x].notna()]
        xs = s[x] - s[x].mean()
        b = (xs * s["ex"]).sum() / (xs ** 2).sum()
        a = s["ex"].mean() - b * s[x].mean()
        r = s["ex"] - a - b * s[x]
        u = (xs * r).groupby(s["dayk"]).sum()
        se = np.sqrt((u ** 2).sum()) / (xs ** 2).sum()
        return {"n": len(s), "days": s["dayk"].nunique(), "slope": b, "t": b / se}

    res = {}
    g5, g10 = grid(5), grid(10)
    out = []
    for h, g in (("5d", g5), ("10d", g10)):
        for reg in [("choppy", None), ("choppy", "agitated"), ("falling", None), ("falling", "agitated"), ("rising", None)]:
            s = g[g["regime_trend"] == reg[0]]
            if reg[1]: s = s[s["regime_agitation"] == reg[1]]
            for x in ("r10", "r20", "rpos", "fage"):
                if x == "fage" and reg[0] != "falling": continue
                d = slope(s, x); d.update({"h": h, "reg": str(reg), "x": x}); out.append(d)
    res["slopes of excess return"] = pd.DataFrame(out)
    ch = g10[g10["regime_trend"] == "choppy"]
    res["choppy 10d by window"] = stats(ch, "win")
    res["choppy 10d by year"] = stats(ch, "year")
    res["choppy 10d by coin"] = stats(ch, "coin")
    ch5 = g5[(g5["regime_trend"] == "choppy") & g5["rpos"].notna()].copy()
    ch5["q"] = pd.qcut(ch5["rpos"], 3, labels=False, duplicates="drop")
    res["choppy 5d by 20d range position tercile"] = stats(ch5, "q")
    fa = g5[(g5["regime_trend"] == "falling") & g5["r10"].notna()].copy()
    fa["young"] = fa["fage"] <= 40
    fa["q"] = pd.qcut(fa["r10"], 3, labels=False)
    res["falling 5d young x r10 tercile"] = stats(fa, ["young", "q"])
    res["falling 5d top r10 tercile by year"] = stats(fa[fa["q"] == 2], "year")
    return res
