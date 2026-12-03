def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D").values,
                "r3": c / c.shift(3) - 1,
                "sd20": r1.rolling(20, min_periods=10).std(),
                "sd60": r1.rolling(60, min_periods=20).std(),
                "fc": b["forecast"].astype(float).values,
                "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values,
                "year": pd.to_datetime(b["timestamp"]).dt.year.values,
            })
            for h in (2, 3, 4, 5, 7):
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    d["z20"] = d["r3"] / (d["sd20"] * np.sqrt(3))
    d["z60"] = d["r3"] / (d["sd60"] * np.sqrt(3))
    for h in (2, 3, 4, 5, 7):
        dr = d[d["pos"] % h == 0].groupby("coin")[f"f{h}"].mean()
        d[f"s{h}"] = -(d[f"f{h}"] - d["coin"].map(dr))  # short-signed excess
    fc = d[(d["trend"] == "falling") & (d["agit"] == "calm")].copy()

    def clust(sub, col):
        sub = sub.dropna(subset=[col])
        g = sub.groupby("day")[col].sum()
        n = len(sub); m = sub[col].mean()
        se = np.sqrt(((sub.groupby("day")[col].apply(lambda x: (x - m).sum())) ** 2).sum()) / n
        return pd.Series({"cases": n, "days": len(g), "mean": m, "t_day": m / se if se > 0 else np.nan})

    out = {}
    res = {}
    for h in (2, 3, 4, 5, 7):
        g = fc[fc["pos"] % h == 0]
        res[f"h{h} fc<0"] = clust(g[g["fc"] < 0], f"s{h}")
        res[f"h{h} r3<0"] = clust(g[g["r3"] < 0], f"s{h}")
        res[f"h{h} z20 < -1"] = clust(g[g["z20"] < -1], f"s{h}")
        res[f"h{h} z20 in [-1,0)"] = clust(g[(g["z20"] >= -1) & (g["z20"] < 0)], f"s{h}")
    out["short excess, day-clustered"] = pd.DataFrame(res).T
    # graded: within r3<0 in fc, regress short excess on |z20| at h3,h5
    gr = []
    for h in (3, 5):
        g = fc[(fc["pos"] % h == 0) & (fc["r3"] < 0)].dropna(subset=["z20", f"s{h}"])
        for zc in ("z20", "z60", "r3"):
            gg = g.dropna(subset=[zc])
            sp = stats.spearmanr(-gg[zc], gg[f"s{h}"])
            lr = stats.linregress(-gg[zc], gg[f"s{h}"])
            gr.append({"h": h, "x": zc, "n": len(gg), "spearman": sp.statistic, "p": sp.pvalue, "slope": lr.slope, "t_slope": lr.slope / lr.stderr})
    out["grading within falls (bigger fall -> more short gain?)"] = pd.DataFrame(gr)
    # terciles of z20 among r3<0, h5
    g5 = fc[(fc["pos"] % 5 == 0) & (fc["r3"] < 0)].dropna(subset=["z20", "s5"]).copy()
    g5["t3"] = pd.qcut(g5["z20"], 3, labels=["big", "mid", "small"])
    out["h5 short excess by fall tercile (z20)"] = g5.groupby("t3", observed=True)["s5"].agg(["size", "mean", "std"]).assign(t=lambda x: x["mean"] / (x["std"] / np.sqrt(x["size"])))
    g3 = fc[(fc["pos"] % 3 == 0) & (fc["r3"] < 0)].dropna(subset=["z20", "s3"]).copy()
    g3["t3"] = pd.qcut(g3["z20"], 3, labels=["big", "mid", "small"])
    out["h3 short excess by fall tercile (z20)"] = g3.groupby("t3", observed=True)["s3"].agg(["size", "mean", "std"]).assign(t=lambda x: x["mean"] / (x["std"] / np.sqrt(x["size"])))
    # by year and by window group, h5, z20<-0.5
    b5 = fc[(fc["pos"] % 5 == 0) & (fc["z20"] < -0.5)].dropna(subset=["s5"])
    out["h5 big falls by year"] = b5.groupby("year")["s5"].agg(["size", "mean"])
    out["h5 big falls by coin"] = b5.groupby("coin")["s5"].agg(["size", "mean"])
    out["h3 r3<0 by window"] = fc[(fc["pos"] % 3 == 0) & (fc["r3"] < 0)].groupby("win")["s3"].agg(["size", "mean"])
    # forecast<0 vs r3<0 overlap
    out["share r3<0 among fc<0 bars"] = float((fc.loc[fc["fc"] < 0, "r3"] < 0).mean())
    out["share fc<0 among r3<0 bars"] = float((fc.loc[fc["r3"] < 0, "fc"] < 0).mean())
    # book: trades pnl by year
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if len(t):
                tt = t.copy(); tt["year"] = pd.to_datetime(tt["entry_time"]).dt.year; tt["coin"] = coin
                tr.append(tt)
    if tr:
        T = pd.concat(tr)
        out["trades net pnl% by year"] = T.groupby("year")["net_profit_loss_percent"].agg(["size", "mean"])
    return out
