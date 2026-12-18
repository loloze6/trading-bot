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
            others3 = r3.iloc[:, 1:].mean(axis=1)
            own3 = r3.iloc[:, 0]
            mvol = r1.iloc[:, 1:].mean(axis=1).rolling(60, min_periods=20).std()
            c = b["close"].astype(float)
            d = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)), "br": br.values,
                              "mkt3": others3.values, "own3": own3.values, "mvol": mvol.values,
                              "trend": b["regime_trend"].values, "ag": b["regime_agitation"].values,
                              "year": pd.to_datetime(b["timestamp"]).dt.year.values,
                              "ts": pd.to_datetime(b["timestamp"]).values})
            for h in (1, 3, 5, 10):
                d[f"f{h}"] = (c.shift(-h) / c - 1).values
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D["gap"] = D["own3"] - D["mkt3"]
    D["mz"] = D["mkt3"] / (D["mvol"] * np.sqrt(3))
    out = {}
    # unusual move per horizon on grid, by breadth bucket
    res = []
    for h in (1, 3, 5, 10):
        G = D[(D.pos % h == 0) & D[f"f{h}"].notna()].copy()
        drift = G.groupby("coin")[f"f{h}"].mean()
        G["u"] = G[f"f{h}"] - G["coin"].map(drift)
        G["bq"] = pd.cut(G["br"], [-1.01, -0.6, -0.3, 0, 0.3, 0.6, 1.01])
        for q, g in G.groupby("bq", observed=True):
            dd = g.groupby("ts")["u"].sum()
            res.append({"h": h, "breadth": str(q), "n": len(g), "days": len(dd), "mean_u%": 100*g.u.mean(),
                        "t_day": dd.mean()/dd.std()*np.sqrt(len(dd)) if len(dd) > 2 else np.nan})
    out["unusual by breadth & horizon"] = pd.DataFrame(res)
    # laggard test: after broad falls (br<0) and rises (br>0), gap vs forward relative return
    h = 5
    G = D[(D.pos % h == 0) & D["f5"].notna() & D["gap"].notna()].copy()
    drift = G.groupby("coin")["f5"].mean()
    G["u"] = G["f5"] - G["coin"].map(drift)
    lag = []
    for side, g in (("fall", G[G.br < 0]), ("rise", G[G.br > 0])):
        rho, p = stats.spearmanr(g["gap"], g["u"])
        g = g.copy(); g["gq"] = pd.qcut(g["gap"], 4, labels=False)
        m = g.groupby("gq")["u"].agg(["mean", "count"])
        for q, r in m.iterrows():
            lag.append({"side": side, "gap_quartile": q, "mean_u%": 100*r["mean"], "n": r["count"], "spearman": rho, "p": p})
    out["laggard gap quartiles 5d"] = pd.DataFrame(lag)
    # graded by market move size (mz) after falls, 5d
    Gf = G[G.br < 0].copy()
    Gf["mzq"] = pd.qcut(Gf["mz"], 4, labels=False)
    out["fall: by market move z quartile"] = Gf.groupby("mzq")["u"].agg(lambda x: 100*x.mean()).to_frame("mean_u%").join(Gf.groupby("mzq")["u"].count())
    # by year and regime, after falls, 5d
    out["fall by year"] = Gf.groupby("year")["u"].agg(["mean", "count"])
    out["fall by trend/ag"] = Gf.groupby(["trend", "ag"])["u"].agg(["mean", "count"])
    out["fall by coin"] = Gf.groupby("coin")["u"].agg(["mean", "count"])
    return out
