def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd = r1.rolling(20, min_periods=10).std()
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "r3": c / c.shift(3) - 1,
                "sd": sd,
                "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values,
                "year": pd.to_datetime(b["timestamp"]).dt.year.values,
            })
            for h in (1, 3, 5, 10):
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    d["z3"] = d["r3"] / (d["sd"] * np.sqrt(3))
    out = {}
    # drift per coin per horizon on non-overlapping grid, all windows
    for h in (1, 3, 5, 10):
        g = d[(d["pos"] % h == 0)]
        drift[h] = g.groupby("coin")[f"f{h}"].mean()
        d[f"x{h}"] = d[f"f{h}"] - d["coin"].map(drift[h])
    fc = d[(d["trend"] == "falling") & (d["agit"] == "calm")].copy()
    out["n falling calm bars by coin"] = fc.groupby("coin").size()
    neg = fc[fc["r3"] < 0].copy()
    # excess return (not short-signed) by horizon, grid per horizon
    res = []
    for h in (1, 3, 5, 10):
        for nm, sub in (("r3<0", neg), ("r3>=0", fc[fc["r3"] >= 0]), ("all fc", fc)):
            g = sub[sub["pos"] % h == 0][f"x{h}"].dropna()
            res.append({"h": h, "set": nm, "n": len(g), "mean_excess": g.mean(),
                        "t": g.mean() / (g.std() / np.sqrt(len(g))) if len(g) > 2 else np.nan})
    out["excess fwd return (long-signed) by horizon"] = pd.DataFrame(res)
    # quintiles of z3 among all falling calm, h=3 grid
    g3 = fc[fc["pos"] % 3 == 0].dropna(subset=["z3", "x3"]).copy()
    g3["q"] = pd.qcut(g3["z3"], 5, labels=False)
    out["h3 excess by z3 quintile (fc)"] = g3.groupby("q").agg(z=("z3", "mean"), r3=("r3", "mean"), n=("x3", "size"), mean=("x3", "mean"), sd=("x3", "std")).assign(t=lambda x: x["mean"] / (x["sd"] / np.sqrt(x["n"])))
    g5 = fc[fc["pos"] % 5 == 0].dropna(subset=["z3", "x5"]).copy()
    g5["q"] = pd.qcut(g5["z3"], 5, labels=False)
    out["h5 excess by z3 quintile (fc)"] = g5.groupby("q").agg(z=("z3", "mean"), n=("x5", "size"), mean=("x5", "mean"), sd=("x5", "std")).assign(t=lambda x: x["mean"] / (x["sd"] / np.sqrt(x["n"])))
    # by coin, by year for r3<0, h=3
    n3 = neg[neg["pos"] % 3 == 0].dropna(subset=["x3"])
    out["h3 neg by coin"] = n3.groupby("coin")["x3"].agg(["size", "mean", "std"]).assign(t=lambda x: x["mean"] / (x["std"] / np.sqrt(x["size"])))
    out["h3 neg by year"] = n3.groupby("year")["x3"].agg(["size", "mean", "std"]).assign(t=lambda x: x["mean"] / (x["std"] / np.sqrt(x["size"])))
    # correlation z3 vs x3 in fc
    out["corr z3,x3 fc (spearman, p)"] = str(stats.spearmanr(g3["z3"], g3["x3"]))
    out["corr z3,x5 fc"] = str(stats.spearmanr(g5["z3"], g5["x5"]))
    # compare: other regimes, r3<0, h3
    oth = d[(d["r3"] < 0) & (d["pos"] % 3 == 0)].dropna(subset=["x3"])
    oth = oth.assign(reg=oth["trend"] + " " + oth["agit"])
    out["h3 excess after r3<0 by regime"] = oth.groupby("reg")["x3"].agg(["size", "mean", "std"]).assign(t=lambda x: x["mean"] / (x["std"] / np.sqrt(x["size"])))
    return out
