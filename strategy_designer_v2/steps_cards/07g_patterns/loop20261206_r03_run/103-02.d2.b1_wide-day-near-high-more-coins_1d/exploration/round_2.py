def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; r = c.pct_change()
            sd20 = r.rolling(20).std()
            b["sd20"] = sd20
            b["ret5"] = c / c.shift(5) - 1
            b["ret5z"] = b["ret5"] / (sd20 * np.sqrt(5))
            b["ret10z"] = (c / c.shift(10) - 1) / (sd20 * np.sqrt(10))
            b["ret3z"] = (c / c.shift(3) - 1) / (sd20 * np.sqrt(3))
            b["depth"] = c / c.rolling(20).max() - 1
            b["rng"] = ((b["high"] - b["low"]) / c) / sd20
            for h in (3, 5, 10):
                b["fwd%d" % h] = c.shift(-h) / c - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["alloc"] = b["postRebalance_current_allocation"]
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    ra = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "agitated")
    out = {}
    def grid(h, offset=0):
        gall = df[((df["pos"] - offset) % h == 0) & (df["pos"] >= offset) & df["fwd%d" % h].notna()]
        drift = df[(df["pos"] % h == 0) & df["fwd%d" % h].notna()].groupby("coin")["fwd%d" % h].mean()
        g = gall[ra.loc[gall.index]].copy()
        g["ex"] = g["fwd%d" % h] - g["coin"].map(drift)
        return g
    def tb(g, col, q=4):
        x = g.dropna(subset=[col]).copy()
        x["b"] = pd.qcut(x[col], q, labels=False, duplicates="drop")
        hi = x[x["b"] == x["b"].max()]["ex"]; lo = x[x["b"] == 0]["ex"]
        rho, p = stats.spearmanr(x[col], x["ex"])
        # slope t clustered-ish: simple OLS t
        sl = stats.linregress(x[col].clip(x[col].quantile(.01), x[col].quantile(.99)), x["ex"])
        return dict(n=len(x), top=hi.mean(), bottom=lo.mean(),
                    welch=stats.ttest_ind(hi, lo, equal_var=False).statistic,
                    rho=rho, slope_t=sl.slope / sl.stderr)
    res = {}
    for h in (3, 5, 10):
        for col in ["ret3z", "ret5z", "ret10z", "depth", "rng"]:
            res["h%d %s" % (h, col)] = tb(grid(h), col)
    out["horizon x situation"] = pd.DataFrame(res).T.round(4)
    # robustness over grid offsets for h=5 ret5z and depth (informative)
    rob = {}
    for off in range(5):
        g = grid(5, off)
        rob["off%d" % off] = {**{"ret5z_" + k: v for k, v in tb(g, "ret5z").items() if k in ("welch", "rho")},
                              **{"depth_" + k: v for k, v in tb(g, "depth").items() if k in ("welch", "rho")}}
    out["grid offsets h5"] = pd.DataFrame(rob).T.round(3)
    # by coin and by window-half: ret5z top vs bottom half
    g = grid(5)
    g["hi"] = g["ret5z"] > g["ret5z"].median()
    bc = g.dropna(subset=["ret5z"]).groupby(["coin", "hi"])["ex"].mean().unstack().round(4)
    bc["n"] = g.dropna(subset=["ret5z"]).groupby("coin").size()
    out["ret5z hi/lo half by coin"] = bc
    g["wn"] = g["win"].str[1:].astype(int)
    g["half"] = np.where(g["wn"] <= 12, "w1-w12", "w13-w18")
    out["ret5z hi/lo by window group"] = g.dropna(subset=["ret5z"]).groupby(["half", "hi"])["ex"].agg(["size", "mean"]).round(4)
    # interaction: ret5z quartile x rng half
    x = g.dropna(subset=["ret5z", "rng"]).copy()
    x["q5"] = pd.qcut(x["ret5z"], 3, labels=False); x["wide"] = x["rng"] > x["rng"].median()
    out["ret5z tercile x wide"] = x.groupby(["q5", "wide"])["ex"].agg(["size", "mean"]).round(4)
    # book's largest gains/losses: what precedes them (daily, in RA days in position)
    d = df[ra & (df["alloc"] > 0)].copy()
    d["pnl"] = d["alloc"] * (df.loc[d.index, "close"].shift(-1) / df.loc[d.index, "close"] - 1)
    d = d[d["pnl"].notna() & (d["coin"] == d["coin"])]
    d["pq"] = pd.qcut(d["pnl"], 10, labels=False, duplicates="drop")
    out["book pnl decile: preceding state"] = d.groupby("pq")[["ret5z", "depth", "rng", "sd20"]].mean().round(4)
    return out
