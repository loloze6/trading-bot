def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            if len(b) < 3: continue
            b["coin"] = coin; b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["r1"] = b["close"].shift(-1) / b["close"] - 1
            for h in (1, 3, 5, 10, 20):
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["pos"] = b["postRebalance_current_allocation"]
            b["bookr"] = b["postRebalance_total_value"].shift(-1) / b["postRebalance_total_value"] - 1
            b["inreg"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            # agitation age: count consecutive agitated days (from regime column) as a proxy + raw comp
            b["age"] = b.get("debug_info.components.agit_age.last_history_value")
            # depth: 60-day drawdown from high (within window)
            b["dd60"] = b["close"] / b["close"].rolling(60, min_periods=20).max() - 1
            b["ret20"] = b["close"] / b["close"].shift(20) - 1
            # days since regime started (falling agitated run within window)
            run = (b["inreg"] != b["inreg"].shift()).cumsum()
            b["regday"] = b.groupby(run).cumcount() + 1
            b["pos_in_grid"] = np.arange(len(b))
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    # coin mean drift per horizon on non-overlap grids (all windows)
    drift = {}
    for h in (1, 3, 5, 10, 20):
        g = B[B["pos_in_grid"] % h == 0]
        drift[h] = g.groupby("coin")[f"f{h}"].mean()
    R = B[B["inreg"]].copy()
    out = {}
    out["counts"] = pd.Series({"bars": len(B), "regime bars": len(R), "coins in regime": R["coin"].nunique(),
                               "mean pos in regime": R["pos"].mean()})
    # book on regime days, per day mean across coins
    R["mkt"] = R["pos"] * R["coin"].map(drift[1])
    R["gross"] = R["pos"] * R["r1"]
    daily = R.groupby(["win", "timestamp"]).agg(book=("bookr", "mean"), gross=("gross", "mean"),
                                                hold=("r1", "mean"), mkt=("mkt", "mean"))
    d = daily.dropna()
    out["book days"] = pd.Series({"days": len(d), "book mean bps": d.book.mean()*1e4,
                                  "gross mean bps": d.gross.mean()*1e4, "market part bps": d.mkt.mean()*1e4,
                                  "hold mean bps": d.hold.mean()*1e4,
                                  "book t": d.book.mean()/d.book.std()*np.sqrt(len(d)),
                                  "hold t": d.hold.mean()/d.hold.std()*np.sqrt(len(d))})
    out["by coin"] = R.groupby("coin").agg(n=("gross", "size"), gross_sum=("gross", "sum"),
                                           hold_mean=("r1", "mean"), pos=("pos", "mean"))
    out["by window"] = R.groupby("win").agg(n=("gross", "size"), gross_sum=("gross", "sum"),
                                            hold_mean=("r1", "mean"), coins=("coin", "nunique"))
    out["by year"] = R.groupby("year").agg(n=("gross", "size"), gross_sum=("gross", "sum"), hold_mean=("r1", "mean"))
    # top day share
    s = d.book.sort_values(ascending=False)
    out["top days share of sum"] = pd.Series({"sum": s.sum(), "top5": s.head(5).sum(), "top10": s.head(10).sum()})
    # forward excess returns by age quintile and by regday, non-overlap grid h=5
    res = []
    for h in (1, 3, 5, 10, 20):
        G = R[R["pos_in_grid"] % h == 0].dropna(subset=[f"f{h}"]).copy()
        G["ex"] = G[f"f{h}"] - G["coin"].map(drift[h])
        for var in ("age", "regday", "dd60", "ret20"):
            g = G.dropna(subset=[var])
            if len(g) < 20: continue
            r, p = stats.spearmanr(g[var], g["ex"])
            sl = stats.linregress(g[var], g["ex"])
            res.append({"h": h, "var": var, "n": len(g), "spearman": r, "slope_t": sl.slope/sl.stderr,
                        "mean_ex": g["ex"].mean(), "t_ex": g["ex"].mean()/g["ex"].std()*np.sqrt(len(g))})
    out["forward vs vars"] = pd.DataFrame(res)
    G = R[R["pos_in_grid"] % 5 == 0].dropna(subset=["f5"]).copy()
    G["ex"] = G["f5"] - G["coin"].map(drift[5])
    G["ageq"] = pd.qcut(G["regday"], 4, duplicates="drop")
    out["5d ex by regday quartile"] = G.groupby("ageq").agg(n=("ex", "size"), mean=("ex", "mean"), std=("ex", "std"))
    G["ddq"] = pd.qcut(G["dd60"], 4, duplicates="drop")
    out["5d ex by dd60 quartile"] = G.groupby("ddq").agg(n=("ex", "size"), mean=("ex", "mean"))
    G["rq"] = pd.qcut(G["ret20"], 4, duplicates="drop")
    out["5d ex by ret20 quartile"] = G.groupby("rq").agg(n=("ex", "size"), mean=("ex", "mean"))
    return out
