def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            b["coin"] = coin; b["win"] = w
            b["r1"] = c.shift(-1) / c - 1
            pv = b["postRebalance_total_value"]
            b["book1"] = pv.shift(-1) / pv - 1
            b["pos"] = b["postRebalance_current_allocation"]
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            lr = np.log(c).diff()
            b["vol20"] = lr.rolling(20).std()
            b["vol60"] = lr.rolling(60).std()
            b["hi20"] = c / c.rolling(20).max() - 1
            b["hi40"] = c / c.rolling(40).max() - 1
            b["hi60"] = c / c.rolling(60).max() - 1
            b["ret20"] = c / c.shift(20) - 1
            b["pos_i"] = np.arange(len(b))
            for h in (5, 10, 20):
                b[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    mu = B.groupby("coin")["r1"].mean()
    out["coin_mean_r1_bps_all"] = (mu * 1e4).round(2)
    R = B[B["inreg"] & B["r1"].notna()].copy()
    R["mu"] = R["coin"].map(mu)
    # equal-position counterfactual: what if pos = 1 for all coins (hold) vs book: by sizing tilt
    R["vol_rank"] = R.groupby("timestamp")["vol60"].rank()
    # does position size relate to next return within coin?
    res = []
    for coin, g in R.groupby("coin"):
        g = g.dropna(subset=["pos", "r1"])
        if len(g) > 20:
            rho = stats.spearmanr(g["pos"], g["r1"])[0]
            res.append({"coin": coin, "n": len(g), "rho_pos_r1": rho, "sd_r1_bps": g["r1"].std() * 1e4,
                        "pos": g["pos"].mean(), "book_sd_bps": g["book1"].std() * 1e4})
    out["pos_vs_r1_by_coin"] = pd.DataFrame(res).round(3)
    # within-coin features vs forward excess on grids
    res = []
    for h in (5, 10, 20):
        drift = B[(B["pos_i"] % h == 0) & B[f"f{h}"].notna()].groupby("coin")[f"f{h}"].mean()
        sd = B[(B["pos_i"] % h == 0) & B[f"f{h}"].notna()].groupby("coin")[f"f{h}"].std()
        g = B[(B["pos_i"] % h == 0) & B["inreg"] & B[f"f{h}"].notna()].copy()
        g["ex"] = (g[f"f{h}"] - g["coin"].map(drift)) / g["coin"].map(sd)
        for f in ["hi20", "hi40", "hi60", "vol20", "vol60", "ret20", "forecast"]:
            gg = g[["coin", f, "ex"]].dropna().copy()
            gg["fz"] = gg.groupby("coin")[f].transform(lambda x: (x - x.mean()) / (x.std() if x.std() > 0 else 1))
            gg = gg.dropna()
            if len(gg) > 10:
                sl = stats.linregress(gg["fz"], gg["ex"])
                res.append({"feat": f, "h": h, "n": len(gg), "slope": sl.slope, "t": sl.slope / sl.stderr})
                # top vs bottom half
        # tercile of hi20 within coin
    out["within_coin_feat"] = pd.DataFrame(res).round(3)
    # hi20 tercile excess at h=10, 20 (pooled, raw)
    res = []
    for h in (10, 20):
        drift = B[(B["pos_i"] % h == 0) & B[f"f{h}"].notna()].groupby("coin")[f"f{h}"].mean()
        g = B[(B["pos_i"] % h == 0) & B["inreg"] & B[f"f{h}"].notna()].copy()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift)
        g = g.dropna(subset=["hi20"])
        g["q"] = pd.qcut(g["hi20"], 3, labels=["far", "mid", "near"])
        t = g.groupby("q", observed=True)["ex"].agg(["count", "mean"])
        t["mean"] *= 100
        t["tot%"] = g.groupby("q", observed=True)[f"f{h}"].mean() * 100
        t["h"] = h
        res.append(t.reset_index())
    out["hi20_terciles"] = pd.concat(res).round(3)
    # book without BTC
    d2 = R[R["coin"] != "BTCUSD"].groupby(["win", "timestamp"]).agg(book=("book1", "mean"), hold=("r1", "mean"))
    out["noBTC_sharpe"] = pd.Series({k: d2[k].mean() / d2[k].std() * np.sqrt(365) for k in ["book", "hold"]}).round(3)
    d3 = R[~R["win"].isin(["w14", "w15"])].groupby(["win", "timestamp"]).agg(book=("book1", "mean"), hold=("r1", "mean"))
    out["no_w14_w15_sharpe"] = pd.Series({k: d3[k].mean() / d3[k].std() * np.sqrt(365) for k in ["book", "hold"]}).round(3)
    return out
