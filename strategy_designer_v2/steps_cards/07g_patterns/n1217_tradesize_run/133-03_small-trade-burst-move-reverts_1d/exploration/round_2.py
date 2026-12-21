def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            if len(b) < 40: continue
            c = b["close"]; tc = b["trade_count"].astype(float); v = b["volume"].astype(float)
            size = v / tc.replace(0, np.nan)
            r1 = c.pct_change(); vol = r1.rolling(30).std()
            cr = tc / tc.shift(1).rolling(30).mean()
            sr = size / size.shift(1).rolling(30).mean()
            r3 = c / c.shift(3) - 1
            d = pd.DataFrame({"coin": coin, "w": w, "wn": int(w[1:]), "pos": np.arange(len(b)), "z1": r1 / vol,
                              "cr": cr, "sr": sr, "z3": r3 / (vol * np.sqrt(3)),
                              "f2": c.shift(-2) / c - 1, "f5": c.shift(-5) / c - 1,
                              "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                              "trend": b["regime_trend"], "agit": b["regime_agitation"]})
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    m2 = D[D.pos % 2 == 0].groupby("coin")["f2"].mean(); m5 = D[D.pos % 5 == 0].groupby("coin")["f5"].mean()
    D["x2"] = D.f2 - D.coin.map(m2); D["x5"] = D.f5 - D.coin.map(m5)
    def ct(g, col):
        s = g.groupby("day")[col].apply(lambda x: (x - g[col].mean()).sum())
        n = len(g); nd = len(s)
        se = np.sqrt((s ** 2).sum()) / n if n > 1 else np.nan
        return pd.Series({"n": n, "days": nd, "mean%": 100 * g[col].mean(), "t_day": g[col].mean() / se if se else np.nan})
    out = {}
    G2 = D[D.pos % 2 == 0].dropna(subset=["x2", "z1", "cr", "sr"]).copy()
    G2["prod"] = (G2.cr - 1).clip(lower=0) * (1 - G2.sr).clip(lower=0) * G2.z1.abs()
    S = G2[(G2.cr > 1) & (G2.sr < 1)].copy()
    S["up"] = S.z1 > 0
    S["half"] = np.where(S.wn <= 13, "w1-13", "w14-18")
    out["sit raw x2 by up/down"] = S.groupby("up").apply(lambda g: ct(g, "x2"))
    out["sit raw x2 by up/down and half"] = S.groupby(["up", "half"]).apply(lambda g: ct(g, "x2"))
    dn = S[~S.up].copy(); dn["q"] = pd.qcut(dn["prod"], 3, labels=False)
    out["down-day sit raw x2 by prod tercile"] = dn.groupby("q").apply(lambda g: ct(g, "x2"))
    out["down-day sit raw x2 by agit"] = dn.groupby("agit").apply(lambda g: ct(g, "x2"))
    out["down-day sit raw x2 by trend"] = dn.groupby("trend").apply(lambda g: ct(g, "x2"))
    out["down-day sit corr prod vs x2"] = float(np.corrcoef(dn["prod"], dn["x2"])[0, 1])
    # down days outside situation, for comparison
    nd = G2[(G2.z1 < 0) & ~((G2.cr > 1) & (G2.sr < 1))]
    out["down-day not-sit raw x2"] = ct(nd, "x2").to_frame().T
    nd2 = nd.copy(); nd2["zq"] = pd.qcut(nd2.z1, 3, labels=False)
    out["down-day not-sit raw x2 by z1 tercile"] = nd2.groupby("zq").apply(lambda g: ct(g, "x2"))
    dn["zq"] = pd.qcut(dn.z1, 3, labels=False)
    out["down-day sit raw x2 by z1 tercile"] = dn.groupby("zq").apply(lambda g: ct(g, "x2"))
    # 3-day z continuation over 5 days
    G5 = D[D.pos % 5 == 0].dropna(subset=["x5", "z3"]).copy()
    G5["d"] = np.sign(G5.z3) * G5.x5
    G5["half"] = np.where(G5.wn <= 13, "w1-13", "w14-18")
    out["5d directed after 3d move, by half"] = G5.groupby("half").apply(lambda g: ct(g, "d"))
    out["corr z3 vs x5"] = float(np.corrcoef(G5.z3, G5.x5)[0, 1])
    return out
