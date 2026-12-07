def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        allr = pd.concat([b["close"].pct_change() for b in wins.values()])
        mu = allr.mean()
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            b["ts"] = pd.to_datetime(b["timestamp"])
            b["r1"] = b["close"].shift(-1) / b["close"] - 1
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            b["bkr2"] = b["postRebalance_total_value"].shift(-1) / b["postRebalance_total_value"] - 1
            up = (b["close"].diff() > 0).astype(float)
            b["share10"] = up.rolling(10).mean()
            b["ret10"] = b["close"] / b["close"].shift(10) - 1
            b["ret20b"] = b["close"] / b["close"].shift(20) - 1
            b["absr"] = b["close"].pct_change().abs().rolling(10).mean()
            b["eff10"] = b["ret10"] / (b["absr"] * 10)
            for h in [1, 5, 10, 20]:
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["coin"] = coin; b["win"] = w; b["mu"] = mu
            b["pos_i"] = np.arange(len(b))
            b["year"] = b["ts"].dt.year
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    B = B.replace([np.inf, -np.inf], np.nan)
    R = B[B["inreg"] & B["r1"].notna()].copy()
    R["mkt"] = R["pos"] * R["mu"]
    R["tim"] = R["pos"] * (R["r1"] - R["mu"])
    R["gross"] = R["pos"] * R["r1"]
    D = R.groupby("ts").agg(book=("bkr2", "mean"), gross=("gross", "mean"), mkt=("mkt", "mean"),
                            tim=("tim", "mean"), hold=("r1", "mean"))
    out["book on regime days"] = pd.Series({
        "days": len(D), "book mean bps": D["book"].mean() * 1e4, "gross mean bps": D["gross"].mean() * 1e4,
        "market part bps": D["mkt"].mean() * 1e4, "timing part bps": D["tim"].mean() * 1e4,
        "timing t": stats.ttest_1samp(D["tim"].dropna(), 0).statistic,
        "hold mean bps": D["hold"].mean() * 1e4,
        "book sharpe": D["book"].mean() / D["book"].std() * np.sqrt(365),
        "hold sharpe": D["hold"].mean() / D["hold"].std() * np.sqrt(365), "mean pos": R["pos"].mean()}).round(4)
    bc = R.groupby("coin").agg(days=("r1", "size"), gross_sum=("gross", "sum"), mkt_sum=("mkt", "sum"),
                               tim_sum=("tim", "sum"), pos=("pos", "mean"), hold_bps=("r1", "mean"))
    bc["hold_bps"] *= 1e4
    out["by coin"] = bc.round(4)
    by = R.groupby("year").agg(days=("r1", "size"), gross_sum=("gross", "sum"), tim_sum=("tim", "sum"),
                               hold_bps=("r1", "mean"))
    by["hold_bps"] *= 1e4
    out["by year"] = by.round(4)
    out["by window"] = R.groupby("win").agg(days=("r1", "size"), gross_sum=("gross", "sum"),
                                            tim_sum=("tim", "sum")).round(4)
    R["inpos"] = R["pos"] > 0.01
    g = R.groupby("inpos").agg(n=("r1", "size"), r1_bps=("r1", "mean"), share=("share10", "mean"),
                               ret10=("ret10", "mean"))
    g["r1_bps"] *= 1e4
    out["in position vs flat (regime days)"] = g.round(4)
    gs = D["gross"].sort_values(ascending=False)
    out["share of gross sum from top 10 days"] = float(gs.head(10).sum() / gs.sum())
    res = []
    for h in [1, 5, 10, 20]:
        G = B[(B["pos_i"] % h == 0) & B["inreg"]].dropna(subset=[f"f{h}", "share10", "ret10", "absr", "eff10"]).copy()
        mh = B[B["pos_i"] % h == 0].groupby("coin")[f"f{h}"].mean()
        G["ex"] = G[f"f{h}"] - G["coin"].map(mh)
        for xv in ["share10", "ret10", "ret20b", "absr", "eff10"]:
            GG = G.dropna(subset=[xv])
            s = stats.linregress(GG[xv], GG["ex"])
            res.append({"h": h, "x": xv, "n": len(GG), "slope": s.slope, "t": s.slope / s.stderr})
        X = np.column_stack([np.ones(len(G)), G["share10"].values, G["ret10"].values])
        y = G["ex"].values
        beta = np.linalg.pinv(X) @ y
        e = y - X @ beta
        cov = np.linalg.pinv(X.T @ X) * (e @ e) / (len(G) - 3)
        res.append({"h": h, "x": "share|ret10", "n": len(G), "slope": beta[1], "t": beta[1] / np.sqrt(cov[1, 1])})
        res.append({"h": h, "x": "ret10|share", "n": len(G), "slope": beta[2], "t": beta[2] / np.sqrt(cov[2, 2])})
    out["grid regressions (excess fwd ret)"] = pd.DataFrame(res).round(4)
    G = B[(B["pos_i"] % 20 == 0) & B["inreg"]].dropna(subset=["f20", "share10", "ret10"]).copy()
    mh = B[B["pos_i"] % 20 == 0].groupby("coin")["f20"].mean()
    G["ex"] = G["f20"] - G["coin"].map(mh)
    out["20d excess by share10"] = G.groupby("share10")["ex"].agg(["count", "mean"]).round(4)
    G["rq"] = pd.qcut(G["ret10"], 4, labels=False, duplicates="drop")
    out["20d excess by ret10 quartile"] = G.groupby("rq").agg(n=("ex", "size"), ex=("ex", "mean"),
                                                             r10=("ret10", "mean")).round(4)
    G5 = B[(B["pos_i"] % 5 == 0) & B["inreg"]].dropna(subset=["f5", "share10", "ret10"]).copy()
    mh5 = B[B["pos_i"] % 5 == 0].groupby("coin")["f5"].mean()
    G5["ex"] = G5["f5"] - G5["coin"].map(mh5)
    G5["rq"] = pd.qcut(G5["ret10"], 4, labels=False, duplicates="drop")
    out["5d excess by ret10 quartile"] = G5.groupby("rq").agg(n=("ex", "size"), ex=("ex", "mean"),
                                                             r10=("ret10", "mean")).round(4)
    return out
