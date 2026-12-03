def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); v = b["volume"].astype(float)
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["ra"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            for h in (3, 5, 10, 20):
                b[f"f{h}"] = c.shift(-h) / c - 1
            r1 = c.pct_change()
            b["r3p"] = c / c.shift(3) - 1
            b["r5p"] = c / c.shift(5) - 1
            b["r10p"] = c / c.shift(10) - 1
            b["vol20"] = r1.rolling(20).std()
            b["vol90"] = r1.rolling(90).std()
            b["vratio"] = b["vol20"] / b["vol90"]
            b["z5"] = b["r5p"] / (b["vol90"] * np.sqrt(5))
            b["vg"] = np.log(v.rolling(30).mean() / v.shift(30).rolling(30).mean())
            b["v5"] = np.log(v.rolling(5).mean() / v.shift(5).rolling(30).mean())
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    drift = {h: B[B["pos"] % h == 0].groupby("coin")[f"f{h}"].mean() for h in (3, 5, 10, 20)}
    R = B[B["ra"]].copy()

    def graded(var, h, off=0):
        g = R[(R["pos"] % h == off)].dropna(subset=[var, f"f{h}"]).copy()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift[h])
        sl = stats.linregress(g[var], g["ex"])
        # day-clustered t of the slope via residual sums per day
        x = g[var] - g[var].mean()
        e = g["ex"] - (sl.intercept + sl.slope * g[var])
        s = (x * e).groupby(g["day"]).sum()
        se_cl = np.sqrt((s ** 2).sum()) / (x ** 2).sum()
        return pd.Series({"n": len(g), "days": g["day"].nunique(), "slope": sl.slope,
                          "t": sl.slope / sl.stderr, "t_day": sl.slope / se_cl})

    res = {}
    for var in ("r3p", "r5p", "r10p", "z5", "vratio", "vol20", "v5"):
        for h in (3, 5, 10):
            res[f"{var}->{h}d"] = graded(var, h)
    out["graded slopes in RA (offset 0)"] = pd.DataFrame(res).T

    # robustness of z5 -> 5d over grid offsets
    out["z5->5d by grid offset"] = pd.DataFrame({o: graded("z5", 5, o) for o in range(5)}).T
    out["vratio->10d by grid offset"] = pd.DataFrame({o: graded("vratio", 10, o) for o in range(0, 10, 2)}).T

    # z5 quintiles -> 5d excess, pooled over all offsets (overlap noted), by coin and by window sign
    g = R.dropna(subset=["z5", "f5"]).copy()
    g["ex"] = g["f5"] - g["coin"].map(drift[5])
    g["q"] = pd.qcut(g["z5"], 5, labels=False)
    out["z5 quintile mean excess 5d (all bars, overlapping)"] = g.groupby("q")["ex"].agg(["count", "mean"])
    low = g[g["q"] == 0]
    out["lowest z5 quintile excess 5d by coin"] = low.groupby("coin")["ex"].agg(["count", "mean"])
    out["lowest z5 quintile excess 5d by window"] = low.groupby("win")["ex"].agg(["count", "mean"])
    # vratio top quintile 10d
    g2 = R.dropna(subset=["vratio", "f10"]).copy()
    g2["ex"] = g2["f10"] - g2["coin"].map(drift[10])
    g2["q"] = pd.qcut(g2["vratio"], 5, labels=False)
    out["vratio quintile excess 10d (overlapping)"] = g2.groupby("q")["ex"].agg(["count", "mean"])
    out["top vratio quintile excess 10d by coin"] = g2[g2["q"] == 4].groupby("coin")["ex"].agg(["count", "mean"])
    # same z5 relation outside RA (rising calm) for contrast
    RC = B[(B["regime_trend"] == "rising") & (B["regime_agitation"] == "calm")]
    g3 = RC[RC["pos"] % 5 == 0].dropna(subset=["z5", "f5"]).copy()
    g3["ex"] = g3["f5"] - g3["coin"].map(drift[5])
    sl = stats.linregress(g3["z5"], g3["ex"])
    out["z5->5d in rising calm: n, slope, t"] = f"{len(g3)}, {sl.slope:.4f}, {sl.slope/sl.stderr:.2f}"
    return out
