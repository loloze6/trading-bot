def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float); o = b["open"].astype(float)
            n = len(b)
            hh = h.rolling(10).max(); ll = l.rolling(10).min()
            pos = (c - ll) / (hh - ll)
            r1 = c.pct_change()
            r3b = c / c.shift(3) - 1
            r5b = c / c.shift(5) - 1
            vol20 = r1.rolling(20).std()
            rng = (h - l) / c
            rngz = rng / rng.rolling(20).mean()
            clv = (c - l) / (h - l)
            f1 = c.shift(-1) / c - 1
            f3 = c.shift(-3) / c - 1
            f5 = c.shift(-5) / c - 1
            df = pd.DataFrame({"coin": coin, "w": w, "i": np.arange(n), "pos": pos, "r1": r1, "r3b": r3b, "r5b": r5b,
                               "vol20": vol20, "rngz": rngz, "clv": clv, "f1": f1, "f3": f3, "f5": f5,
                               "ca": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
                               "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                               "year": pd.to_datetime(b["timestamp"]).dt.year,
                               "fc": b["forecast"], "alloc": b["postRebalance_current_allocation"]})
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    # coin mean 3-day on grid, all windows
    g = A[(A.i % 3 == 0) & A.f3.notna()]
    m3 = g.groupby("coin").f3.mean(); s3 = g.groupby("coin").f3.std()
    A["x3"] = A.f3 - A.coin.map(m3)
    A["z3"] = A.x3 / A.coin.map(s3)
    G = A[(A.i % 3 == 0) & A.x3.notna() & A.ca].copy()
    out = {}
    out["n_grid_ca"] = len(G)
    def summ(df, key):
        r = df.groupby(key).x3.agg(["count", "mean", "std"])
        r["t"] = r["mean"] / (r["std"] / np.sqrt(r["count"]))
        return r.round(4)
    G["down"] = G.r1 < 0
    G["posq"] = pd.cut(G.pos, [-.01, .2, .4, .6, .8, 1.01])
    out["by_down_posq"] = summ(G, ["down", "posq"])
    G["r1q"] = pd.qcut(G.r1 / G.vol20, 5)
    out["by_r1z_q"] = summ(G, "r1q")
    G["r5q"] = pd.qcut(G.r5b / G.vol20, 5)
    out["by_r5z_q"] = summ(G, "r5q")
    G["clvq"] = pd.cut(G.clv, [-.01, .2, .4, .6, .8, 1.01])
    out["by_clv"] = summ(G, "clvq")
    G["rngq"] = pd.qcut(G.rngz, 4)
    out["by_rangez"] = summ(G, "rngq")
    G["volq"] = pd.qcut(G.vol20, 4)
    out["by_vol"] = summ(G, "volq")
    out["by_wd"] = summ(G, "wd")
    out["by_year"] = summ(G, "year")
    out["by_coin"] = summ(G, "coin")
    # grid offset robustness for pos low & down
    res = {}
    for off in range(3):
        H = A[(A.i % 3 == off) & A.x3.notna() & A.ca]
        s = H[(H.r1 < 0) & (H.pos < .3)].x3; s2 = H[(H.r1 < 0) & (H.pos >= .3)].x3
        res[off] = [len(s), s.mean(), len(s2), s2.mean()]
    out["offset_down_low_vs_rest"] = pd.DataFrame(res, index=["n_low", "m_low", "n_rest", "m_rest"]).T.round(4)
    # 1-day and 5-day forward after down day low pos, all ca bars (overlapping, info)
    C = A[A.ca & A.f5.notna()]
    out["ca_all_f1_by_posq"] = C.groupby(pd.cut(C.pos, [-.01, .2, .4, .6, .8, 1.01])).f1.agg(["count", "mean"]).round(4)
    # book: days, gains/losses
    D = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; D.append(d)
    D = pd.concat(D)
    out["book_ret_stats"] = D.book_return.describe().round(5)
    return out
