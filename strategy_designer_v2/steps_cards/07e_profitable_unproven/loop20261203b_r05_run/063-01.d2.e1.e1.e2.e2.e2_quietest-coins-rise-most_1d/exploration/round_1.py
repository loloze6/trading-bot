def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy()
            b["ts"] = pd.to_datetime(b["timestamp"])
            b["day"] = b["ts"].dt.floor("D")
            g = b.groupby("day").last()
            g["next_ret"] = g["close"].shift(-1) / g["close"] - 1
            g["book_next"] = g["postRebalance_total_value"].shift(-1) / g["postRebalance_total_value"] - 1
            g["coin"] = coin; g["win"] = w
            g["year"] = g.index.year
            rows.append(g.reset_index())
    d = pd.concat(rows, ignore_index=True)
    d = d.dropna(subset=["next_ret", "book_next"])
    d["inreg"] = (d["regime_trend"] == "rising") & (d["regime_agitation"] == "calm")
    r = d[d["inreg"]].copy()
    alloc = r["postRebalance_current_allocation"]
    coin_mean = d.groupby("coin")["next_ret"].mean()
    r["coin_mean"] = r["coin"].map(coin_mean)
    r["mkt_part"] = alloc * r["coin_mean"]
    r["timing"] = r["book_next"] - r["mkt_part"]
    out = {}
    out["share long / short / flat"] = pd.Series({"long": (alloc > 0.01).mean(), "short": (alloc < -0.01).mean(), "flat": (alloc.abs() <= 0.01).mean(), "mean alloc": alloc.mean()})
    # daily book: mean over coins in regime per day
    day = r.groupby("day").agg(book=("book_next", "mean"), hold=("next_ret", "mean"), mkt=("mkt_part", "mean"), tim=("timing", "mean"))
    out["daily decomposition (bps)"] = (day.mean() * 1e4).round(2)
    out["t of daily book / timing"] = pd.Series({"book_t": stats.ttest_1samp(day["book"], 0).statistic, "timing_t": stats.ttest_1samp(day["tim"], 0).statistic, "n_days": len(day)})
    out["by coin"] = r.groupby("coin").agg(n=("book_next", "size"), book_bps=("book_next", lambda x: x.mean() * 1e4), hold_bps=("next_ret", lambda x: x.mean() * 1e4), timing_bps=("timing", lambda x: x.mean() * 1e4), alloc=("postRebalance_current_allocation", "mean")).round(2)
    out["by window"] = r.groupby("win").agg(n=("book_next", "size"), book_bps=("book_next", lambda x: x.mean() * 1e4), hold_bps=("next_ret", lambda x: x.mean() * 1e4), timing_bps=("timing", lambda x: x.mean() * 1e4)).round(2)
    out["by year"] = r.groupby("year").agg(n=("book_next", "size"), book_bps=("book_next", lambda x: x.mean() * 1e4), hold_bps=("next_ret", lambda x: x.mean() * 1e4), timing_bps=("timing", lambda x: x.mean() * 1e4)).round(2)
    # forecast quintiles vs next 10-day return (non overlapping grid)
    fq = []
    for (coin, w), g in d.groupby(["coin", "win"]):
        g = g.reset_index(drop=True)
        g["f10"] = g["close"].shift(-10) / g["close"] - 1
        g["f5"] = g["close"].shift(-5) / g["close"] - 1
        g["f20"] = g["close"].shift(-20) / g["close"] - 1
        g["r10past"] = g["close"] / g["close"].shift(10) - 1
        g["r30past"] = g["close"] / g["close"].shift(30) - 1
        g["vol30"] = g["close"].pct_change().rolling(30).std()
        g["pos"] = np.arange(len(g))
        fq.append(g)
    f = pd.concat(fq, ignore_index=True)
    fr = f[f["inreg"]]
    grid = fr[fr["pos"] % 10 == 0].dropna(subset=["f10", "forecast"])
    grid = grid.copy()
    grid["fq"] = pd.qcut(grid["forecast"].rank(method="first"), 4, labels=False)
    out["forecast quartile -> f10 (grid)"] = grid.groupby("fq").agg(n=("f10", "size"), f10=("f10", "mean"), fc=("forecast", "mean")).round(4)
    grid["alloc"] = grid["postRebalance_current_allocation"]
    out["alloc quartile -> f10 (grid)"] = grid.groupby(pd.qcut(grid["alloc"].rank(method="first"), 4, labels=False)).agg(n=("f10", "size"), f10=("f10", "mean"), alloc=("alloc", "mean")).round(4)
    # alternative states: past 10d return, past 30d return
    for col in ["r10past", "r30past", "vol30"]:
        gg = grid.dropna(subset=[col])
        q = pd.qcut(gg[col].rank(method="first"), 4, labels=False)
        out[f"{col} quartile -> f10"] = gg.groupby(q).agg(n=("f10", "size"), x=(col, "mean"), f10=("f10", "mean")).round(4)
    # days since regime start
    out["unconditional regime grid f10 mean"] = pd.Series({"mean": grid["f10"].mean(), "t": stats.ttest_1samp(grid["f10"], 0).statistic, "n": len(grid), "all_coin_f10_mean": f[f["pos"] % 10 == 0]["f10"].mean()})
    return out
