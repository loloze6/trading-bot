def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            closes = [b["close"].astype(float)] + [b[f"other_close_{k}"].astype(float) for k in range(1, 12) if f"other_close_{k}" in b]
            C = pd.concat(closes, axis=1)
            r1 = C.pct_change()
            up = (r1 > 0).sum(axis=1); dn = (r1 < 0).sum(axis=1); n = r1.notna().sum(axis=1)
            br = ((up - dn) / n.replace(0, np.nan)).rolling(3).mean()
            r3 = C / C.shift(3) - 1
            mkt3 = r3.iloc[:, 1:].mean(axis=1); own3 = r3.iloc[:, 0]
            c = b["close"].astype(float)
            Cf = C.shift(-5) / C - 1
            d = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)), "br": br.values,
                              "gap": (own3 - mkt3).values,
                              "f5": (c.shift(-5) / c - 1).values, "f1": (c.shift(-1)/c-1).values,
                              "f3": (c.shift(-3)/c-1).values,
                              "mktf5": Cf.iloc[:, 1:].mean(axis=1).values,
                              "trend": b["regime_trend"].values, "ag": b["regime_agitation"].values,
                              "year": pd.to_datetime(b["timestamp"]).dt.year.values,
                              "ts": pd.to_datetime(b["timestamp"]).values})
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    out = {}
    def tday(g, col):
        dd = g.groupby("ts")[col].sum()
        return pd.Series({"n": len(g), "days": len(dd), "mean%": 100*g[col].mean(),
                          "t_day": dd.mean()/dd.std()*np.sqrt(len(dd)) if len(dd) > 2 else np.nan})
    res = {}
    for h in (1, 3, 5):
        G = D[(D.pos % h == 0) & D[f"f{h}"].notna() & D.br.notna()].copy()
        G["u"] = G[f"f{h}"] - G["coin"].map(G.groupby("coin")[f"f{h}"].mean())
        # graded both-side: u * br (momentum of breadth)
        G["ub"] = G["u"] * G["br"]
        res[f"h{h} u*breadth all"] = tday(G, "ub")
        res[f"h{h} br<=-0.6 u"] = tday(G[G.br <= -0.6], "u")
        res[f"h{h} br>=0.6 u"] = tday(G[G.br >= 0.6], "u")
        res[f"h{h} br<0 u*|br| short"] = tday(G[G.br < 0].assign(s=-G["u"]*G["br"].abs()), "s")
    out["graded tests"] = pd.DataFrame(res).T
    G = D[(D.pos % 5 == 0) & D.f5.notna() & D.br.notna()].copy()
    G["u"] = G["f5"] - G["coin"].map(G.groupby("coin")["f5"].mean())
    G["rel"] = G["f5"] - G["mktf5"]
    Gb = G[G.br <= -0.6]
    out["broad fall 5d by year"] = Gb.groupby("year").apply(lambda g: tday(g, "u"))
    out["broad fall 5d by trend"] = Gb.groupby("trend").apply(lambda g: tday(g, "u"))
    out["broad fall 5d by agitation"] = Gb.groupby("ag").apply(lambda g: tday(g, "u"))
    out["broad fall 5d by window half"] = Gb.assign(half=np.where(Gb.w.str[1:].astype(int) <= 9, "w1-9", "w10-18")).groupby("half").apply(lambda g: tday(g, "u"))
    # catch-up relative: after falls, gap vs relative forward return
    Gf = G[(G.br < 0) & G.gap.notna() & G.rel.notna()].copy()
    Gf["gq"] = pd.qcut(Gf["gap"], 4, labels=False)
    out["fall: gap quartile vs coin-minus-market 5d"] = Gf.groupby("gq").apply(lambda g: tday(g, "rel"))
    Gr = G[(G.br > 0) & G.gap.notna() & G.rel.notna()].copy()
    Gr["gq"] = pd.qcut(Gr["gap"], 4, labels=False)
    out["rise: gap quartile vs coin-minus-market 5d"] = Gr.groupby("gq").apply(lambda g: tday(g, "rel"))
    G1 = D[D.f1.notna() & (D.br <= -0.6)].copy()
    G1["u"] = G1["f1"] - G1["coin"].map(D.groupby("coin")["f1"].mean())
    out["broad fall 1d bounce by trend"] = G1.groupby("trend").apply(lambda g: tday(g, "u"))
    return out
