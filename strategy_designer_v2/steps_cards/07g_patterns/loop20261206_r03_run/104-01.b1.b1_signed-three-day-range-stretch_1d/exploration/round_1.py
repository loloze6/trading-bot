def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c, h, l, o = b["close"], b["high"], b["low"], b["open"]
            rng = (h - l) / c
            b["r1"] = c.pct_change()
            b["ret3"] = c / c.shift(3) - 1
            b["ret10"] = c / c.shift(10) - 1
            b["ret20"] = c / c.shift(20) - 1
            hi3 = h.rolling(3).max(); lo3 = l.rolling(3).min()
            mr20 = (h - l).rolling(20).mean()
            b["stretch3"] = (hi3 - lo3) / mr20
            b["stretch1"] = (h - l) / mr20
            b["loc3"] = (c - lo3) / (hi3 - lo3)
            b["loc1"] = (c - l) / (h - l)
            hi20 = h.rolling(20).max(); lo20 = l.rolling(20).min()
            b["loc20"] = (c - lo20) / (hi20 - lo20)
            b["dist_hi20"] = c / hi20 - 1
            b["vol20"] = b["r1"].rolling(20).std()
            b["vol_ratio"] = b["vol20"] / b["r1"].rolling(60).std()
            b["fwd5"] = c.shift(-5) / c - 1
            b["fwd1"] = c.shift(-1) / c - 1
            b["pos"] = np.arange(len(b))
            b["grid"] = (b["pos"] % 5 == 0)
            b["coin"] = coin; b["win"] = w
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["dayk"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            b["alloc"] = b["postRebalance_current_allocation"]
            rows.append(b)
    A = pd.concat(rows, ignore_index=True)
    G = A[A["grid"]].copy()
    drift = G.groupby("coin")["fwd5"].mean()
    G["ex5"] = G["fwd5"] - G["coin"].map(drift)
    R = G[G["inreg"]].dropna(subset=["ex5"])
    out = {}
    out["n_inreg_grid"] = len(R)
    out["drift5_by_coin"] = drift
    def bucket(feat, q=5):
        d = R.dropna(subset=[feat]).copy()
        d["q"] = pd.qcut(d[feat], q, labels=False, duplicates="drop")
        g = d.groupby("q").agg(lo=(feat, "min"), hi=(feat, "max"), n=("ex5", "size"),
                               mean_ex5=("ex5", "mean"), sd=("ex5", "std"))
        g["t"] = g["mean_ex5"] / (g["sd"] / np.sqrt(g["n"]))
        top = d[d["q"] == d["q"].max()]["ex5"]; bot = d[d["q"] == 0]["ex5"]
        g["welch_top_bot_t"] = stats.ttest_ind(top, bot, equal_var=False).statistic
        return g.round(4)
    for f in ["stretch3", "stretch1", "ret3", "loc3", "loc1", "loc20", "dist_hi20", "ret20", "r1", "vol_ratio"]:
        out["q_" + f] = bucket(f)
    # stretch3 given direction of 3-day close
    d = R.dropna(subset=["stretch3", "ret3"]).copy()
    d["up"] = d["ret3"] > 0
    d["sq"] = pd.qcut(d["stretch3"], 3, labels=False)
    out["stretch3_x_up"] = d.groupby(["up", "sq"])["ex5"].agg(["size", "mean"]).round(4)
    d["lq"] = pd.qcut(d["loc3"], 3, labels=False)
    out["stretch3_x_loc3"] = d.groupby(["lq", "sq"])["ex5"].agg(["size", "mean"]).round(4)
    out["weekday"] = R.groupby("wd")["ex5"].agg(["size", "mean"]).round(4)
    # book daily by weekday in regime days
    D = A[A["inreg"]].dropna(subset=["fwd1"]).copy()
    D["pnl"] = D["alloc"] * D["fwd1"]
    out["book_pnl_by_weekday_bps"] = (D.groupby("wd")["pnl"].agg(["size", "mean"]) * [1, 1e4]).round(2)
    out["inreg_held_vs_flat_fwd1"] = D.groupby(D["alloc"] > 0)["fwd1"].agg(["size", "mean"]).round(5)
    return out
