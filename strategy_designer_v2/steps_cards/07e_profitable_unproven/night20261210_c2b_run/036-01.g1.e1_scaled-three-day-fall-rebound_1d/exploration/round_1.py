def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, ws in bars.items():
        # coin mean daily return over all windows
        allr = pd.concat([w["close"].pct_change() for w in ws.values()])
        mu1 = allr.mean()
        for wn, b in ws.items():
            b = b.copy().reset_index(drop=True)
            c = b["close"]
            d = pd.DataFrame({"coin": coin, "win": wn,
                              "year": pd.to_datetime(b["timestamp"]).dt.year,
                              "reg": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
                              "pos": b["postRebalance_current_allocation"].fillna(0),
                              "fc": b["forecast"].fillna(0)})
            d["r1n"] = c.shift(-1) / c - 1
            d["book"] = b["postRebalance_total_value"].shift(-1) / b["postRebalance_total_value"] - 1
            d["mkt"] = d["pos"] * mu1
            r = c.pct_change()
            sd30 = r.rolling(30).std()
            d["z1"] = r / sd30
            d["z3"] = (c / c.shift(3) - 1) / sd30
            d["z10"] = (c / c.shift(10) - 1) / sd30
            d["r20"] = c / c.shift(20) - 1
            d["r60"] = c / c.shift(60) - 1
            d["pos_i"] = np.arange(len(b))
            for h in [1, 2, 3, 5, 10]:
                d[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    # demean forward by coin mean h-return (grid over all windows)
    for h in [1, 2, 3, 5, 10]:
        g = D[D["pos_i"] % h == 0]
        m = g.groupby("coin")[f"f{h}"].mean()
        D[f"x{h}"] = D[f"f{h}"] - D["coin"].map(m)
    R = D[D["reg"]].dropna(subset=["book"])
    out = {}
    daily = R.groupby(["win", "year"]).agg(n=("book", "size"))
    # book per day: mean over coins (no dates: use win + pos_i proxy is wrong) -> use coin-day sums
    def summ(g):
        return pd.Series({"coindays": len(g), "book_sum_pct": g["book"].sum() * 100,
                          "mkt_sum_pct": g["mkt"].sum() * 100,
                          "hold_sum_pct": g["r1n"].sum() * 100,
                          "mean_pos": g["pos"].mean()})
    out["by_coin"] = R.groupby("coin").apply(summ).round(2)
    out["by_year"] = R.groupby("year").apply(summ).round(2)
    out["by_win"] = R.groupby("win").apply(summ).round(2)
    s = R["book"].sort_values(ascending=False)
    out["concentration"] = pd.Series({"total_pct": s.sum() * 100,
                                      "top10_days_pct": s.head(10).sum() * 100,
                                      "top30_days_pct": s.head(30).sum() * 100,
                                      "bottom10_pct": s.tail(10).sum() * 100,
                                      "n": len(s)}).round(2)
    # forward excess by horizon, grid, in regime, forecast>0 vs ==0
    res = []
    for h in [1, 2, 3, 5, 10]:
        G = D[D["reg"] & (D["pos_i"] % h == 0)].dropna(subset=[f"x{h}"])
        for lab, gg in [("fc>0", G[G["fc"] > 0]), ("fc=0", G[G["fc"] <= 0])]:
            x = gg[f"x{h}"]
            res.append({"h": h, "grp": lab, "n": len(x), "mean_pct": x.mean() * 100,
                        "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})
        for f in ["z1", "z3", "z10", "r20", "r60"]:
            gg = G.dropna(subset=[f])
            rr, p = stats.spearmanr(gg[f], gg[f"x{h}"])
            res.append({"h": h, "grp": "rho_" + f, "n": len(gg), "mean_pct": rr, "t": rr * np.sqrt(len(gg) - 2) / np.sqrt(1 - rr ** 2)})
    out["fwd"] = pd.DataFrame(res).round(3)
    # quintiles of z3 and r20 within regime, h=5 grid
    G = D[D["reg"] & (D["pos_i"] % 5 == 0)].dropna(subset=["x5", "z3", "r20", "z10"])
    for f in ["z3", "z10", "r20"]:
        G["q"] = pd.qcut(G[f], 5, labels=False)
        out["q5_" + f] = G.groupby("q").agg(n=("x5", "size"), lo=(f, "min"), hi=(f, "max"),
                                             x5_pct=("x5", lambda v: v.mean() * 100),
                                             t=("x5", lambda v: v.mean() / (v.std() / np.sqrt(len(v))))).round(3)
    # book gain by forecast bucket
    R2 = R.copy()
    R2["fb"] = pd.cut(R2["fc"], [-0.01, 0, 2, 5, 10, 21])
    out["book_by_fc"] = R2.groupby("fb").agg(n=("book", "size"), book_sum_pct=("book", lambda v: v.sum() * 100),
                                              mean_bps=("book", lambda v: v.mean() * 1e4),
                                              mean_pos=("pos", "mean")).round(2)
    return out
