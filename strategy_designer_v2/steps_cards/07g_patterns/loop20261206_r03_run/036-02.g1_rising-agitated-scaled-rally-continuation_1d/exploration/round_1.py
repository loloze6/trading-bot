def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            b["ts"] = pd.to_datetime(b["timestamp"])
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]
            rr = (h - l) / c
            b["mrr30"] = rr.rolling(30, min_periods=15).mean()
            b["r1"] = c.pct_change(1); b["r3"] = c.pct_change(3)
            b["r10"] = c.pct_change(10); b["r20"] = c.pct_change(20)
            b["s3"] = b["r3"] / b["mrr30"]
            b["s1"] = b["r1"] / b["mrr30"]
            b["s10"] = b["r10"] / b["mrr30"]
            b["clv"] = ((c - l) / (h - l)).where(h > l)
            b["dhigh20"] = c / h.rolling(20, min_periods=10).max() - 1
            b["width"] = rr / b["mrr30"]
            b["vol_ratio"] = rr.rolling(10).mean() / b["mrr30"]
            b["volu"] = b["volume"] / b["volume"].rolling(30, min_periods=15).mean()
            b["fwd3"] = c.shift(-3) / c - 1
            b["fwd1"] = c.shift(-1) / c - 1
            b["fwd5"] = c.shift(-5) / c - 1
            b["grid"] = (np.arange(len(b)) % 3 == 0)
            b["coin"] = coin; b["win"] = w
            b["ra"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            b["day"] = b["ts"].dt.floor("D")
            b["wd"] = b["ts"].dt.weekday
            b["pos"] = b["postRebalance_current_allocation"]
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    g = df[df["grid"] & df["fwd3"].notna()]
    drift = g.groupby("coin")["fwd3"].mean()
    usual = g.groupby("coin")["fwd3"].std()
    df["ex3"] = df["fwd3"] - df["coin"].map(drift)
    df["z3"] = df["ex3"] / df["coin"].map(usual)
    G = df[df["grid"] & df["ra"] & df["ex3"].notna()].copy()
    out = {}
    out["n grid RA cases"] = len(G)
    out["RA mean ex3, t"] = pd.Series({"mean": G.ex3.mean(), "t": stats.ttest_1samp(G.ex3, 0).statistic, "n": len(G)})

    def tab(col, q=5):
        d = G[G[col].notna()].copy()
        d["b"] = pd.qcut(d[col].rank(method="first"), q, labels=False)
        r = d.groupby("b").agg(lo=(col, "min"), hi=(col, "max"), n=("ex3", "size"),
                               mean_ex3=("ex3", "mean"), sd=("ex3", "std"), z=("z3", "mean"))
        r["t"] = r["mean_ex3"] / (r["sd"] / np.sqrt(r["n"]))
        return r.drop(columns="sd").round(4)
    for col in ["s3", "s1", "s10", "r20", "clv", "dhigh20", "width", "vol_ratio", "volu"]:
        out["quint " + col] = tab(col)
    d = G.groupby("wd")["ex3"].agg(["size", "mean", "std"]); d["t"] = d["mean"] / (d["std"] / np.sqrt(d["size"]))
    out["weekday"] = d.round(4)
    # spearman correlations
    cor = {}
    for col in ["s3", "s1", "s10", "r20", "clv", "dhigh20", "width", "vol_ratio", "volu"]:
        dd = G[[col, "ex3"]].dropna()
        rho, p = stats.spearmanr(dd[col], dd["ex3"]); cor[col] = (round(rho, 4), round(p, 4), len(dd))
    out["spearman vs ex3"] = pd.DataFrame(cor, index=["rho", "p", "n"]).T
    # forecast>0 vs 0 in RA
    G["fpos"] = G["forecast"] > 0
    d = G.groupby("fpos")["ex3"].agg(["size", "mean", "std"]); d["t"] = d["mean"] / (d["std"] / np.sqrt(d["size"]))
    out["forecast>0 vs not"] = d.round(4)
    # by coin
    d = G.groupby("coin")["ex3"].agg(["size", "mean", "std"]); d["t"] = d["mean"] / (d["std"] / np.sqrt(d["size"]))
    out["by coin"] = d.round(4)
    # book daily returns, largest days: what preceded
    days = []
    for coin, wins in data["days"].items():
        for w, dd in wins.items():
            dd = dd.copy(); dd["coin"] = coin; days.append(dd)
    D = pd.concat(days, ignore_index=True)
    br = D["book_return"].dropna()
    out["book daily ret desc"] = br.describe().round(5)
    return out
