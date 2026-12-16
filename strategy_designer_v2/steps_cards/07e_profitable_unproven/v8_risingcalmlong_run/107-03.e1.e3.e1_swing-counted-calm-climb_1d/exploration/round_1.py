def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]; days = data["days"]
    # --- book on regime days: per coin-day, regime at previous day's last bar
    rows = []
    for c in bars:
        for w in bars[c]:
            b = bars[c][w].copy()
            b["ts"] = pd.to_datetime(b["timestamp"])
            b["day"] = b["ts"].dt.floor("D")
            last = b.groupby("day").last()
            d = pd.DataFrame(index=last.index)
            d["val"] = last["postRebalance_total_value"]
            d["close"] = last["close"]
            d["alloc"] = last["postRebalance_current_allocation"]
            d["rc"] = (last["regime_trend"] == "rising") & (last["regime_agitation"] == "calm")
            d["fc"] = last["forecast"]
            d["book_r"] = d["val"].shift(-1) / d["val"] - 1
            d["coin_r"] = d["close"].shift(-1) / d["close"] - 1
            d["coin"] = c; d["win"] = w
            d["year"] = d.index.year
            # steadiness and size features
            r1 = d["close"].pct_change()
            d["up_share20"] = (r1 > 0).rolling(20).mean()
            d["ret20"] = d["close"] / d["close"].shift(20) - 1
            d["vs20"] = d["ret20"] / (r1.rolling(20).std() * np.sqrt(20))
            for h in (1, 3, 5, 10, 20):
                d[f"f{h}"] = d["close"].shift(-h) / d["close"] - 1
            d["pos"] = np.arange(len(d))
            rows.append(d.reset_index())
    D = pd.concat(rows, ignore_index=True)
    coin_mean = D.groupby("coin")["coin_r"].mean()
    D["drift"] = D["coin"].map(coin_mean)
    R = D[D["rc"] & D["book_r"].notna()].copy()
    R["mkt_part"] = R["alloc"] * R["drift"]
    out["book on regime coin-days: mean book_r, mean mkt part, mean coin_r, n"] = pd.Series({
        "book_mean": R["book_r"].mean(), "mkt_part": R["mkt_part"].mean(),
        "timing": R["book_r"].mean() - R["mkt_part"].mean(),
        "coin_mean_same_days": R["coin_r"].mean(), "mean_alloc": R["alloc"].mean(), "n": len(R)})
    out["by coin"] = R.groupby("coin").agg(n=("book_r", "size"), book_sum=("book_r", "sum"),
                                           book_mean=("book_r", "mean"), coin_mean=("coin_r", "mean"),
                                           alloc=("alloc", "mean"))
    out["by window"] = R.groupby("win").agg(n=("book_r", "size"), book_sum=("book_r", "sum"),
                                            coin_mean=("coin_r", "mean"))
    out["by year"] = R.groupby("year").agg(n=("book_r", "size"), book_sum=("book_r", "sum"),
                                           coin_mean=("coin_r", "mean"))
    # concentration of best days
    s = R["book_r"].sort_values(ascending=False)
    out["share of book sum from top 10 / top 30 coin-days"] = pd.Series({
        "total": s.sum(), "top10": s.head(10).sum(), "top30": s.head(30).sum(), "n": len(s)})
    # trades concentration
    T = []
    for c in data["trades"]:
        for w in data["trades"][c]:
            t = data["trades"][c][w]
            if len(t): T.append(t.assign(coin=c))
    T = pd.concat(T)
    tp = T["net_profit_loss_percent"].sort_values(ascending=False)
    out["trades"] = pd.Series({"n": len(tp), "sum": tp.sum(), "top5": tp.head(5).sum(),
                               "top10": tp.head(10).sum(), "win_share": (tp > 0).mean(),
                               "mean_dur_days": T["duration_minutes"].mean() / 1440})
    # forecast-in vs out on regime days, forward returns by horizon (grid per window)
    res = []
    for h in (1, 3, 5, 10, 20):
        G = D[D["rc"] & (D["pos"] % h == 0) & D[f"f{h}"].notna()].copy()
        mean_h = D[(D["pos"] % h == 0)].groupby("coin")[f"f{h}"].mean()
        G["ex"] = G[f"f{h}"] - G["coin"].map(mean_h)
        on = G[G["fc"] > 0]["ex"]; off = G[G["fc"] <= 0]["ex"]
        t_on = on.mean() / (on.std() / np.sqrt(len(on))) if len(on) > 2 else np.nan
        res.append({"h": h, "n_on": len(on), "ex_on": on.mean(), "t_on": t_on,
                    "n_off": len(off), "ex_off": off.mean(),
                    "welch_on_off": stats.ttest_ind(on, off, equal_var=False).statistic})
    out["regime days: excess fwd ret, forecast on vs off"] = pd.DataFrame(res)
    # quintiles of features on regime days, 5-day grid
    G = D[D["rc"] & (D["pos"] % 5 == 0) & D["f5"].notna()].copy()
    m5 = D[(D["pos"] % 5 == 0)].groupby("coin")["f5"].mean()
    G["ex5"] = G["f5"] - G["coin"].map(m5)
    for f in ("vs20", "ret20", "up_share20"):
        g = G.dropna(subset=[f])
        g["q"] = pd.qcut(g[f].rank(method="first"), 4, labels=False)
        out[f"quartiles {f}: ex5"] = g.groupby("q").agg(n=("ex5", "size"), lo=(f, "min"),
                                                        ex5=("ex5", "mean"), f5=("f5", "mean"))
    # 10-day grid too
    G10 = D[D["rc"] & (D["pos"] % 10 == 0) & D["f10"].notna()].copy()
    m10 = D[(D["pos"] % 10 == 0)].groupby("coin")["f10"].mean()
    G10["ex10"] = G10["f10"] - G10["coin"].map(m10)
    for f in ("vs20", "up_share20"):
        g = G10.dropna(subset=[f])
        g["q"] = pd.qcut(g[f].rank(method="first"), 4, labels=False)
        out[f"quartiles {f}: ex10"] = g.groupby("q").agg(n=("ex10", "size"), ex10=("ex10", "mean"))
    return out
