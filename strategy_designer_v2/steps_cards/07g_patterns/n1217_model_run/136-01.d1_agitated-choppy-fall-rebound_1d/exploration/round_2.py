def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        parts = []
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(20, min_periods=15).std().shift(1)
            sd90 = r.rolling(90, min_periods=60).std().shift(1)
            ret5p = c / c.shift(5) - 1
            ret10p = c / c.shift(10) - 1
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)), "z": r / sd,
                               "z5": ret5p / (sd * np.sqrt(5)), "z10": ret10p / (sd * np.sqrt(10)),
                               "volratio": sd / sd90,
                               "fwd2": c.shift(-2) / c - 1, "fwd4": c.shift(-4) / c - 1,
                               "trend": b["regime_trend"].astype(str), "agit": b["regime_agitation"].astype(str),
                               "day": ts.dt.floor("D")})
            parts.append(df)
        d = pd.concat(parts)
        g2 = d[d["pos"] % 2 == 0]; g4 = d[d["pos"] % 4 == 0]
        d["ex2"] = d["fwd2"] - g2["fwd2"].mean()
        d["ex4"] = d["fwd4"] - g4["fwd4"].mean()
        rows.append(d)
    D = pd.concat(rows)
    D["reg"] = D["trend"] + " " + D["agit"]

    def summ(sub, col):
        sub = sub[sub[col].notna()]
        n = len(sub)
        if n < 8:
            return pd.Series({"n": n, "days": np.nan, "mean": np.nan, "t": np.nan})
        s = sub.groupby("day")[col].sum(); Dn = len(s)
        m = sub[col].mean(); se = np.sqrt((s**2).sum() * Dn / (Dn - 1)) / n
        return pd.Series({"n": n, "days": Dn, "mean": m, "t": m / se})

    out = {}
    G2 = D[(D["pos"] % 2 == 0) & D["z"].notna()]
    G4 = D[(D["pos"] % 4 == 0) & D["z"].notna()]
    f = G2[G2["z"] < 0].copy()
    f["zb"] = pd.cut(-f["z"], [0, 1, 1.5, 99])
    out["falls 2d by trend x size"] = f.groupby(["trend", "zb"]).apply(lambda s: summ(s, "ex2")).reset_index()
    f4 = G4[G4["z"] < 0].copy(); f4["zb"] = pd.cut(-f4["z"], [0, 1, 1.5, 99])
    out["falls 4d by trend x size"] = f4.groupby(["trend", "zb"]).apply(lambda s: summ(s, "ex4")).reset_index()
    # multi-day stretch
    s5 = G4[G4["z5"].notna()].copy()
    s5["b"] = pd.qcut(s5["z5"], 5, labels=False)
    out["5d scaled return quintile -> 4d ex (all)"] = s5.groupby("b").apply(lambda s: summ(s, "ex4"))
    out["5d quintile x trend -> 4d ex"] = s5.groupby(["trend", "b"]).apply(lambda s: summ(s, "ex4")).reset_index()
    # vol ratio
    v = G2[G2["volratio"].notna()].copy(); v["b"] = pd.qcut(v["volratio"], 4, labels=False)
    out["vol ratio quartile -> 2d ex"] = v.groupby("b").apply(lambda s: summ(s, "ex2"))
    # book largest days
    br = []
    for coin, wins in data["days"].items():
        for w, dd in wins.items():
            x = dd[["day", "book_return", "coin_return"]].copy(); x["coin"] = coin; br.append(x)
    B = pd.concat(br).dropna()
    bd = B.groupby("day")[["book_return", "coin_return"]].mean()
    bd = bd[bd["book_return"] != 0]
    q = bd["book_return"].quantile([0.05, 0.95])
    out["book: n active days, top5% sum, bottom5% sum, total"] = pd.Series({
        "n": len(bd), "top5_sum": bd[bd["book_return"] >= q[0.95]]["book_return"].sum(),
        "bot5_sum": bd[bd["book_return"] <= q[0.05]]["book_return"].sum(), "total": bd["book_return"].sum()})
    return out
