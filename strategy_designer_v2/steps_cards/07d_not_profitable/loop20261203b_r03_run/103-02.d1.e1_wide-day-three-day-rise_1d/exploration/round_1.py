def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    grid = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            b["ret1"] = b["close"].shift(-1) / b["close"] - 1
            b["pos"] = b["postRebalance_current_allocation"]
            b["bookret"] = b["postRebalance_total_value"].shift(-1) / b["postRebalance_total_value"] - 1
            b["fwd3"] = b["close"].shift(-3) / b["close"] - 1
            b["r1"] = b["close"] / b["close"].shift(1) - 1
            b["r5"] = b["close"] / b["close"].shift(5) - 1
            b["r20"] = b["close"] / b["close"].shift(20) - 1
            sd = b["r1"].rolling(20).std()
            b["width"] = (b["high"] - b["low"]) / b["close"] / sd
            b["clv"] = (b["close"] - b["low"]) / (b["high"] - b["low"])
            b["ma20dist"] = b["close"] / b["close"].rolling(20).mean() - 1
            # days since regime start
            run = (b["inreg"] != b["inreg"].shift()).cumsum()
            b["age"] = b.groupby(run).cumcount()
            b["coin"] = coin; b["win"] = w
            b["wnum"] = int(w[1:])
            b["t"] = np.arange(len(b))
            rows.append(b)
            g = b.iloc[::3]
            grid.append(g)
    B = pd.concat(rows); G = pd.concat(grid)
    R = B[B["inreg"]].dropna(subset=["bookret"])
    # daily book on regime days
    day = R.groupby(["wnum", "timestamp"]).agg(br=("bookret", "mean"), cr=("ret1", "mean"), pos=("pos", "mean"), n=("coin", "size")).reset_index().sort_values(["wnum", "timestamp"])
    day["eq"] = (1 + day["br"]).cumprod()
    day["dd"] = day["eq"] / day["eq"].cummax() - 1
    out["book_by_window"] = day.groupby("wnum").agg(days=("br", "size"), mean_bps=("br", lambda x: x.mean()*1e4), coin_bps=("cr", lambda x: x.mean()*1e4), pos=("pos", "mean"), sum_pct=("br", lambda x: x.sum()*100), worst_dd=("dd", "min"))
    out["maxdd"] = float(day["dd"].min())
    # mark worst drawdown episode
    trough = day["dd"].idxmin()
    peak = day.loc[:trough, "eq"].idxmax()
    ep = day.loc[peak:trough]
    out["dd_episode"] = pd.Series({"days": len(ep), "windows": str(sorted(ep["wnum"].unique())), "book_sum": ep["br"].sum(), "coin_sum": ep["cr"].sum(), "pos_mean": ep["pos"].mean()})
    # grid analysis in regime
    Gr = G[G["inreg"]].dropna(subset=["fwd3", "width"]).copy()
    drift = B.iloc[::1]
    # holding mean 3-bar: from grid over all bars
    hm = G.dropna(subset=["fwd3"]).groupby("coin")["fwd3"].mean()
    Gr["ex"] = Gr["fwd3"] - Gr["coin"].map(hm)
    Gr["fq"] = pd.qcut(Gr["forecast"].rank(method="first"), 4, labels=False)
    def summ(g):
        return pd.Series({"n": len(g), "fwd3": g["fwd3"].mean()*100, "ex": g["ex"].mean()*100, "t": g["ex"].mean()/g["ex"].std()*np.sqrt(len(g)), "fc": g["forecast"].mean()})
    out["by_forecast_q"] = Gr.groupby("fq").apply(summ)
    Gr["up"] = Gr["r1"] > 0
    out["by_daysign"] = Gr.groupby("up").apply(summ)
    Gr["r20q"] = pd.qcut(Gr["r20"].rank(method="first"), 4, labels=False)
    out["by_r20q"] = Gr.groupby("r20q").apply(summ)
    Gr["r5q"] = pd.qcut(Gr["r5"].rank(method="first"), 4, labels=False)
    out["by_r5q"] = Gr.groupby("r5q").apply(summ)
    Gr["ageq"] = pd.cut(Gr["age"], [-1, 20, 50, 100, 1000])
    out["by_age"] = Gr.groupby("ageq").apply(summ)
    # cross forecast-high x r20
    Gr["hi"] = Gr["fq"] >= 2
    out["hi_x_r20"] = Gr.groupby(["hi", "r20q"]).apply(summ)
    out["hi_x_up"] = Gr.groupby(["hi", "up"]).apply(summ)
    out["by_window_grid"] = Gr.groupby("wnum").apply(summ)
    out["by_coin"] = Gr.groupby("coin").apply(summ)
    return out
