def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]; days = data["days"]
    # --- book on regime days (rising calm at day's close), per coin-day
    rows = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.copy()
            b["ts"] = pd.to_datetime(b["timestamp"])
            b["day"] = b["ts"].dt.floor("D")
            d = b.groupby("day").last()
            d["coin_next"] = d["close"].shift(-1) / d["close"] - 1
            d["book_next"] = d["postRebalance_total_value"].shift(-1) / d["postRebalance_total_value"] - 1
            d["inreg"] = (d["regime_trend"] == "rising") & (d["regime_agitation"] == "calm")
            d["pos"] = d["postRebalance_current_allocation"]
            d["coin"] = c; d["window"] = w
            d["year"] = d.index.year
            d = d.reset_index()
            rows.append(d[["day","coin","window","year","coin_next","book_next","inreg","pos","forecast","close"]])
    D = pd.concat(rows, ignore_index=True)
    # coin mean daily return over all windows
    allmean = D.groupby("coin")["coin_next"].mean()
    D["drift"] = D["coin"].map(allmean)
    R = D[D["inreg"]].dropna(subset=["coin_next","book_next"])
    out["regime coin-days"] = len(R)
    R = R.assign(mkt=R["pos"] * R["drift"], timing=R["book_next"] - R["pos"] * R["drift"])
    out["book decomposition per coin-day (bps)"] = pd.Series({
        "book mean": R["book_next"].mean()*1e4,
        "market part": R["mkt"].mean()*1e4,
        "timing part": R["timing"].mean()*1e4,
        "hold coin mean in regime": R["coin_next"].mean()*1e4,
        "mean position": R["pos"].mean(),
        "t timing": stats.ttest_1samp(R["timing"], 0).statistic})
    def agg(g):
        return pd.Series({"n": len(g), "book_bps": g["book_next"].mean()*1e4,
                          "sum_book": g["book_next"].sum(), "hold_bps": g["coin_next"].mean()*1e4,
                          "timing_bps": g["timing"].mean()*1e4, "mean_pos": g["pos"].mean()})
    out["by coin"] = R.groupby("coin").apply(agg)
    out["by window"] = R.groupby("window").apply(agg)
    out["by year"] = R.groupby("year").apply(agg)
    # concentration: share of summed book returns from top days
    s = R["book_next"].sort_values(ascending=False)
    out["concentration"] = pd.Series({"total sum": s.sum(), "top 10 coin-days sum": s.head(10).sum(),
                                      "top 30 sum": s.head(30).sum(), "positive days share": (s>0).mean()})
    # forecast grade in regime: forecast bins vs next-day coin return
    Rf = R.copy()
    Rf["fbin"] = pd.cut(Rf["forecast"], [-0.1, 0.01, 5, 10, 15, 20.1])
    out["forecast bin next-day excess (bps)"] = Rf.groupby("fbin").apply(
        lambda g: pd.Series({"n": len(g), "excess_bps": (g["coin_next"]-g["drift"]).mean()*1e4,
                             "t": stats.ttest_1samp(g["coin_next"]-g["drift"],0).statistic if len(g)>2 else np.nan}))
    # horizons: non-overlapping grid, regime at bar, past 5d scaled rise vs forward h excess
    res = []
    for h in [1,3,5,10,20]:
        cases = []
        for c in bars:
            # drift per coin for horizon h
            allr = []
            for w, b in bars[c].items():
                cl = b["close"].values
                idx = np.arange(0, len(cl)-h, h)
                allr += list(cl[idx+h]/cl[idx]-1)
            dr = np.mean(allr)
            for w, b in bars[c].items():
                cl = b["close"].values
                r1 = pd.Series(cl).pct_change()
                sd = r1.rolling(20).std()
                sig = (pd.Series(cl)/pd.Series(cl).shift(5)-1)/(sd*np.sqrt(5))
                reg = ((b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")).values
                idx = np.arange(0, len(cl)-h, h)
                for i in idx:
                    if reg[i] and not np.isnan(sig.iloc[i]):
                        cases.append((sig.iloc[i], cl[i+h]/cl[i]-1-dr))
        C = np.array(cases)
        x, y = C[:,0], C[:,1]
        lr = stats.linregress(x, y)
        pos = x > 0
        hi = x > np.nanmedian(x[pos])
        res.append({"h": h, "n": len(x), "slope": lr.slope, "t_slope": lr.slope/lr.stderr,
                    "excess_all_%": y.mean()*100, "excess_sig>0_%": y[pos].mean()*100,
                    "excess_sig<=0_%": y[~pos].mean()*100,
                    "excess_top_half_pos_%": y[pos & hi].mean()*100,
                    "t_pos_minus_neg": stats.ttest_ind(y[pos], y[~pos], equal_var=False).statistic})
    out["horizons in regime"] = pd.DataFrame(res).set_index("h")
    # trades
    T = pd.concat([t.assign(coin=c) for c in data["trades"] for t in data["trades"][c].values() if len(t)], ignore_index=True)
    T["dur_d"] = T["duration_minutes"]/1440
    out["trades"] = pd.Series({"n": len(T), "mean net %": T["net_profit_loss_percent"].mean(),
                               "median dur days": T["dur_d"].median(), "win share": (T["net_profit_loss_percent"]>0).mean(),
                               "top5 net sum": T["net_profit_loss_percent"].nlargest(5).sum(),
                               "total net sum": T["net_profit_loss_percent"].sum()})
    return out
