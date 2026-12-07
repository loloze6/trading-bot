def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]; days = data["days"]
    # coin mean daily return over all windows
    coin_mean = {}
    rows = []
    for c in days:
        allr = pd.concat([d["coin_return"] for d in days[c].values()]).dropna()
        coin_mean[c] = allr.mean()
    # per coin-day: position at day's last bar, regime at that bar, next-day coin return
    for c in bars:
        for w, b in bars[c].items():
            b = b.copy()
            b["ts"] = pd.to_datetime(b["timestamp"])
            b["day"] = b["ts"].dt.floor("D")
            g = b.groupby("day").last()
            g["next_ret"] = g["close"].shift(-1) / g["close"] - 1
            g["book_next"] = g["postRebalance_total_value"].shift(-1) / g["postRebalance_total_value"] - 1
            g["pos"] = g["postRebalance_current_allocation"]
            g["inreg"] = (g["regime_trend"] == "rising") & (g["regime_agitation"] == "agitated")
            g["coin"] = c; g["w"] = w; g["year"] = g.index.year
            g["ret1"] = g["close"].pct_change()
            g["range_n"] = (g["high"] - g["low"]) / g["close"]
            g["std20"] = g["ret1"].rolling(20).std()
            g["width"] = g["range_n"] / g["std20"]
            g["hi20"] = g["close"].rolling(20).max()
            g["depth"] = g["close"] / g["hi20"] - 1
            g["clv"] = (g["close"] - g["low"]) / (g["high"] - g["low"])
            g["upday"] = g["close"] > g["open"]
            for h in (1, 3, 5, 10):
                g[f"f{h}"] = g["close"].shift(-h) / g["close"] - 1
            g["pos_idx"] = np.arange(len(g))
            rows.append(g.reset_index())
    df = pd.concat(rows, ignore_index=True)
    r = df[df.inreg & df.next_ret.notna()].copy()
    r["cm"] = r["coin"].map(coin_mean)
    r["contrib"] = r["pos"] * r["next_ret"]
    r["drift_part"] = r["pos"] * r["cm"]
    bookday = r.groupby("day").agg(book=("contrib", "mean"), drift=("drift_part", "mean"), hold=("next_ret", "mean"))
    out["book split (bps/day)"] = pd.Series({
        "book mean": bookday.book.mean()*1e4, "from market rise": bookday.drift.mean()*1e4,
        "timing": (bookday.book - bookday.drift).mean()*1e4, "holding mean": bookday.hold.mean()*1e4,
        "days": len(bookday), "mean pos": r.pos.mean(),
        "t book": stats.ttest_1samp(bookday.book, 0).statistic,
        "t timing": stats.ttest_1samp(bookday.book - bookday.drift, 0).statistic})
    out["by coin"] = r.groupby("coin").agg(n=("contrib", "size"), contrib_sum=("contrib", "sum"),
        drift_sum=("drift_part", "sum"), hold_mean=("next_ret", "mean"), pos=("pos", "mean"))
    out["by year"] = r.groupby("year").agg(n=("contrib", "size"), contrib_sum=("contrib", "sum"),
        drift_sum=("drift_part", "sum"), hold_mean_bps=("next_ret", lambda x: x.mean()*1e4))
    # forward returns vs signal components on 5-day grid, in regime
    res = []
    for h in (1, 3, 5, 10):
        cm_h = {}
        for c in df.coin.unique():
            s = df[(df.coin == c) & (df.pos_idx % h == 0)][f"f{h}"].dropna()
            cm_h[c] = s.mean()
        q = r[(r.pos_idx % h == 0) & r[f"f{h}"].notna() & r.width.notna()].copy()
        q["ex"] = q[f"f{h}"] - q.coin.map(cm_h)
        for var in ("width", "depth", "clv"):
            sl = stats.linregress(q[var], q["ex"])
            res.append({"h": h, "var": var, "n": len(q), "slope": sl.slope, "t": sl.slope/sl.stderr,
                        "mean_ex_%": q.ex.mean()*100, "mean_tot_%": q[f"f{h}"].mean()*100})
    out["slopes by horizon"] = pd.DataFrame(res)
    q = r[(r.pos_idx % 5 == 0) & r.f5.notna() & r.width.notna()].copy()
    cm5 = {c: df[(df.coin == c) & (df.pos_idx % 5 == 0)].f5.dropna().mean() for c in df.coin.unique()}
    q["ex"] = q.f5 - q.coin.map(cm5)
    q["wq"] = pd.qcut(q.width, 3, labels=["narrow", "mid", "wide"])
    q["dq"] = pd.qcut(q.depth.rank(method="first"), 3, labels=["deep", "mid", "near"])
    out["5d excess % width x up"] = q.groupby(["wq", "upday"]).ex.agg(["mean", "count"]).assign(mean=lambda x: x["mean"]*100)
    out["5d excess % depth tercile"] = q.groupby("dq").ex.agg(["mean", "count", lambda x: x.mean()/x.std()*np.sqrt(len(x))])
    return out
