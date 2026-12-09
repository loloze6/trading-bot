def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            fall = (b["regime_trend"] == "falling").values
            run = np.zeros(len(b), dtype=int); cens = np.zeros(len(b), dtype=bool)
            r = 0; started_at_edge = False
            for i in range(len(b)):
                if fall[i]:
                    if r == 0:
                        started_at_edge = (i == 0)
                    r += 1
                else:
                    r = 0; started_at_edge = False
                run[i] = r; cens[i] = started_at_edge
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "fall": fall, "age": run, "cens": cens,
                               "agit": b["regime_agitation"].values,
                               "rise10": c / c.shift(10) - 1,
                               "ret1": c.shift(-1) / c - 1,
                               "year": pd.to_datetime(b["timestamp"]).dt.year.values,
                               "fc": b["forecast"].values})
            for h in (5, 10, 20):
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    def tt(x):
        x = x.dropna()
        if len(x) < 3: return (len(x), np.nan, np.nan)
        return (len(x), x.mean(), x.mean() / (x.std(ddof=1) / np.sqrt(len(x))))
    for h in (5, 10, 20):
        g = d[d["pos"] % h == 0].copy()
        hold = g.groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g["coin"].map(hold)
        gf = g[g["fall"] & ~g["cens"]].copy()
        gf["agebin"] = pd.cut(gf["age"], [0, 30, 50, 80, 120, 1000])
        res = gf.groupby("agebin", observed=True)["ex"].apply(lambda x: pd.Series(tt(x), index=["n", "mean", "t"])).unstack()
        out[f"h{h} excess by age (uncensored)"] = res
        gf["risebin"] = np.where(gf["rise10"] > 0, "up10", "down10")
        gf["young"] = np.where(gf["age"] <= 50, "young<=50", "old>50")
        res2 = gf.groupby(["young", "risebin"])["ex"].apply(lambda x: pd.Series(tt(x), index=["n", "mean", "t"])).unstack()
        out[f"h{h} excess young x rise"] = res2
        if h == 5:
            gfa = g[g["fall"]].copy()
            gfa["young"] = np.where(gfa["age"] <= 50, "young", "old")
            out["h5 by agitation x young (all)"] = gfa.groupby(["agit", "young"])["ex"].apply(lambda x: pd.Series(tt(x), index=["n", "mean", "t"])).unstack()
            out["h5 by coin (fall)"] = gfa.groupby("coin")["ex"].apply(lambda x: pd.Series(tt(x), index=["n", "mean", "t"])).unstack()
            out["h5 by year (fall)"] = gfa.groupby("year")["ex"].apply(lambda x: pd.Series(tt(x), index=["n", "mean", "t"])).unstack()
            gfa["rq"] = pd.qcut(gfa["rise10"], 5, duplicates="drop")
            out["h5 by rise10 quintile (fall)"] = gfa.groupby("rq", observed=True)["ex"].apply(lambda x: pd.Series(tt(x), index=["n", "mean", "t"])).unstack()
            gfa["fcb"] = np.where(gfa["fc"] > 0, "fc>0", "fc<=0")
            out["h5 by forecast sign"] = gfa.groupby("fcb")["ex"].apply(lambda x: pd.Series(tt(x), index=["n", "mean", "t"])).unstack()
    out["share censored falling bars"] = float(d.loc[d["fall"], "cens"].mean())
    return out
