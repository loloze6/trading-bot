def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            d = df.reset_index(drop=True).copy()
            rng = (d["high"] - d["low"]).abs()
            d["ratio"] = rng.rolling(3).mean() / rng.rolling(20).mean() - 1
            d["rel1"] = rng / rng.rolling(20).mean() - 1
            d["dayret"] = d["close"] / d["open"] - 1
            d["fc"] = d["forecast"]
            d["pos"] = np.arange(len(d))
            for h in [1, 2, 3, 5, 10]:
                d[f"f{h}"] = d["close"].shift(-h) / d["close"] - 1
            d["coin"] = coin; d["win"] = w
            d["year"] = pd.to_datetime(d["timestamp"]).dt.year
            d["inreg"] = (d["regime_trend"] == "choppy") & (d["regime_agitation"] == "calm")
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    # holding means per coin per horizon on grid
    def grid(h):
        g = A[A["pos"] % h == 0].copy()
        hold = g.groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g["coin"].map(hold)
        return g[g["inreg"]].dropna(subset=["ex", "ratio"])
    hz = []
    for h in [1, 2, 3, 5, 10]:
        g = grid(h)
        r1 = stats.linregress(g["fc"], g["ex"])
        r2 = stats.linregress(g["ratio"], g["ex"])
        hz.append({"h": h, "n": len(g), "t_fc": r1.slope / r1.stderr, "t_ratio": r2.slope / r2.stderr,
                   "mean_ex_fc>0": g.loc[g.fc > 0, "ex"].mean(), "mean_ex_fc0": g.loc[g.fc == 0, "ex"].mean(),
                   "mean_ex_all": g["ex"].mean(), "t_all": stats.ttest_1samp(g["ex"], 0).statistic})
    out["by_horizon"] = pd.DataFrame(hz)
    g = grid(2)
    def per(gr):
        if len(gr) < 8: return pd.Series({"n": len(gr)})
        r = stats.linregress(gr["fc"], gr["ex"])
        return pd.Series({"n": len(gr), "n_pos": (gr.fc > 0).sum(), "slope_t": r.slope / r.stderr,
                          "ex_pos": gr.loc[gr.fc > 0, "ex"].mean(), "ex_zero": gr.loc[gr.fc == 0, "ex"].mean()})
    out["by_coin_h2"] = g.groupby("coin").apply(per)
    out["by_year_h2"] = g.groupby("year").apply(per)
    out["by_window_h2"] = g.groupby("win").apply(per)
    g["q"] = pd.qcut(g["ratio"], 5, labels=False, duplicates="drop")
    out["ratio_quintiles_h2"] = g.groupby("q").agg(n=("ex", "size"), ratio=("ratio", "mean"), ex=("ex", "mean"), sd=("ex", "std"))
    pos = g[g.fc > 0]
    pos2 = pos.assign(q=pd.qcut(pos["fc"], 4, labels=False, duplicates="drop"))
    out["fc_quartiles_pos_h2"] = pos2.groupby("q").agg(n=("ex", "size"), fc=("fc", "mean"), ex=("ex", "mean"))
    g["updown"] = np.where(g["dayret"] > 0, "up", "down")
    out["by_daysign_h2"] = g.groupby("updown").apply(per)
    g["rel1q"] = pd.qcut(g["rel1"], 5, labels=False, duplicates="drop")
    out["oneday_range_quintiles_h2"] = g.groupby("rel1q").agg(n=("ex", "size"), ex=("ex", "mean"))
    out["coins_windows"] = A.groupby("coin")["win"].nunique()
    return out
