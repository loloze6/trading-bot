def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            b["reg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            b["ret1"] = b["close"].shift(-1) / b["close"] - 1
            b["bk1"] = b["postRebalance_total_value"].shift(-1) / b["postRebalance_total_value"] - 1
            r = b["close"].pct_change()
            b["up20"] = (r > 0).rolling(20).mean()
            b["r20"] = b["close"] / b["close"].shift(20) - 1
            b["absmean20"] = r.abs().rolling(20).mean()
            b["eff20"] = b["r20"] / (r.abs().rolling(20).sum())
            b["hi_dist"] = b["close"] / b["close"].rolling(60).max() - 1
            for h in (1, 3, 5, 10, 20):
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["coin"] = coin; b["win"] = w; b["i"] = np.arange(len(b))
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    drift = B.groupby("coin")["ret1"].mean()
    B["drift1"] = B["coin"].map(drift)
    R = B[B["reg"] & B["ret1"].notna()].copy()
    R["mkt"] = R["pos"] * R["drift1"]
    R["timing"] = R["bk1"] - R["mkt"]
    out["book_split_regime_days"] = pd.Series({
        "n_coin_days": len(R), "share_in_pos": (R["pos"] > 0).mean(),
        "mean_book": R["bk1"].mean(), "mean_mkt_part": R["mkt"].mean(), "mean_timing": R["timing"].mean(),
        "mean_hold": R["ret1"].mean(),
        "t_timing": R["timing"].mean() / (R["timing"].std() / np.sqrt(len(R)))})
    out["by_coin"] = R.groupby("coin").agg(n=("bk1", "size"), book=("bk1", "mean"), hold=("ret1", "mean"),
                                         mkt=("mkt", "mean"), timing=("timing", "mean"), sumbook=("bk1", "sum"))
    out["by_year"] = R.groupby("year").agg(n=("bk1", "size"), book=("bk1", "mean"), hold=("ret1", "mean"),
                                         timing=("timing", "mean"), sumbook=("bk1", "sum"))
    # top days concentration
    s = R["bk1"].sort_values(ascending=False)
    out["concentration"] = pd.Series({"sum_all": s.sum(), "sum_top10": s.head(10).sum(),
                                      "sum_top30": s.head(30).sum(), "sum_bottom10": s.tail(10).sum()})
    # in-position vs out: returns of coin
    out["coin_ret_pos_vs_flat"] = R.groupby(R["pos"] > 0)["ret1"].agg(["size", "mean", "std"])
    # signals on grids in regime, horizons
    res = []
    for h in (1, 3, 5, 10, 20):
        G = B[(B["i"] % h == 0) & B["reg"] & B[f"f{h}"].notna()].copy()
        dr = B[(B["i"] % h == 0)].groupby("coin")[f"f{h}"].mean()
        G["ex"] = G[f"f{h}"] - G["coin"].map(dr)
        for sig in ["forecast", "up20", "r20", "eff20", "hi_dist", "absmean20"]:
            g = G[[sig, "ex"]].dropna()
            if len(g) < 30: continue
            rho, p = stats.spearmanr(g[sig], g["ex"])
            q = pd.qcut(g[sig].rank(method="first"), 3, labels=False)
            m = g.groupby(q)["ex"].mean()
            res.append({"h": h, "sig": sig, "n": len(g), "rho": rho, "p": p,
                        "low": m.iloc[0], "mid": m.iloc[1], "high": m.iloc[2],
                        "mean_ex": g["ex"].mean(), "mean_tot": G[f"f{h}"].mean()})
    out["signals_in_regime"] = pd.DataFrame(res)
    # forecast>0 vs forecast==0 in regime, 5-day grid
    G = B[(B["i"] % 5 == 0) & B["reg"] & B["f5"].notna()].copy()
    out["f5_by_forecast_pos"] = G.groupby(G["forecast"] > 0)["f5"].agg(["size", "mean", "std"])
    # partial: up20 controlling r20 (tercile of r20 then up20 split)
    G["r20q"] = pd.qcut(G["r20"].rank(method="first"), 3, labels=False)
    G["upq"] = G.groupby("r20q")["up20"].transform(lambda x: pd.qcut(x.rank(method="first"), 2, labels=False))
    out["f5_r20q_x_up20half"] = G.pivot_table(index="r20q", columns="upq", values="f5", aggfunc="mean")
    tr = pd.concat([t.assign(coin=c) for c, ws in data["trades"].items() for t in ws.values()], ignore_index=True)
    p = tr["net_profit_loss_percent"]
    out["trades"] = pd.Series({"n": len(tr), "mean": p.mean(), "median": p.median(), "win": (p > 0).mean(),
                               "top10_sum": p.nlargest(10).sum(), "sum": p.sum()})
    return out
