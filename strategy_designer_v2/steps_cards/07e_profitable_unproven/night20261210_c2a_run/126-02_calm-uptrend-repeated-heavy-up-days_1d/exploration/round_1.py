def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]; days = data["days"]
    rows = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.copy().reset_index(drop=True)
            b["coin"] = c; b["win"] = w; b["pos"] = np.arange(len(b))
            b["ret1"] = b["close"].shift(-1) / b["close"] - 1
            b["fwd5"] = b["close"].shift(-5) / b["close"] - 1
            b["up"] = b["close"] > b["close"].shift(1)
            b["vr"] = b["volume"] / b["volume"].rolling(30).mean().shift(1)
            b["upvr5"] = (b["vr"].where(b["up"], 0)).rolling(5).sum()
            b["ret5p"] = b["close"] / b["close"].shift(5) - 1
            b["ret20p"] = b["close"] / b["close"].shift(20) - 1
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["alloc"] = b["postRebalance_current_allocation"]
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    R = B[B.inreg]
    out["forecast in regime"] = R["forecast"].describe()
    out["alloc in regime"] = R["alloc"].describe()
    out["share in regime with alloc>0"] = float((R["alloc"] > 0.01).mean())
    # drift vs timing on bar returns (daily bars)
    mu = B.groupby("coin")["ret1"].mean()
    R = R.assign(mu=R["coin"].map(mu))
    g = R.dropna(subset=["ret1"])
    out["mean pos*ret1 bps"] = float((g.alloc * g.ret1).mean() * 1e4)
    out["mean pos*coin mean drift bps"] = float((g.alloc * g.mu).mean() * 1e4)
    out["mean ret1 in regime bps"] = float(g.ret1.mean() * 1e4)
    out["mean ret1 all bars bps"] = float(B.ret1.mean() * 1e4)
    # per coin contribution
    out["per coin"] = g.groupby("coin").apply(lambda x: pd.Series({"n": len(x), "pos_ret_bps": (x.alloc * x.ret1).mean() * 1e4, "ret1_bps": x.ret1.mean() * 1e4, "alloc": x.alloc.mean()}))
    out["per window"] = g.groupby("win").apply(lambda x: pd.Series({"n": len(x), "pos_ret_bps": (x.alloc * x.ret1).mean() * 1e4, "ret1_bps": x.ret1.mean() * 1e4}))
    # grid 5
    G = B[(B.pos % 5 == 0)].dropna(subset=["fwd5"])
    mu5 = G.groupby("coin")["fwd5"].mean()
    G = G.assign(ex5=G.fwd5 - G.coin.map(mu5))
    GR = G[G.inreg]
    out["grid all ex5 mean in regime %"] = float(GR.ex5.mean() * 100)
    out["grid in regime n, t of ex5"] = f"n={len(GR)} t={stats.ttest_1samp(GR.ex5, 0).statistic:.2f}"
    for col in ["forecast", "upvr5", "vr", "ret5p", "ret20p"]:
        x = GR[[col, "ex5"]].dropna()
        if len(x) > 10:
            r = stats.linregress(x[col], x["ex5"])
            out[f"slope ex5 on {col}"] = f"n={len(x)} slope={r.slope:.4g} t={r.slope / r.stderr:.2f}"
    GR = GR.assign(q=pd.qcut(GR.upvr5.rank(method="first"), 4, labels=False))
    out["ex5 by upvr5 quartile"] = GR.groupby("q")["ex5"].agg(["count", "mean"])
    # brief's single up-day volume: up day in regime graded by vr
    U = GR[GR.up].dropna(subset=["vr"])
    U = U.assign(q=pd.qcut(U.vr.rank(method="first"), 4, labels=False))
    out["up days ex5 by vr quartile"] = U.groupby("q")["ex5"].agg(["count", "mean"])
    D = GR[~GR.up]
    out["down days ex5 mean, n"] = f"{D.ex5.mean()*100:.2f}% n={len(D)}"
    GR = GR.assign(q20=pd.qcut(GR.ret20p.rank(method="first"), 4, labels=False))
    out["ex5 by 20d past return quartile"] = GR.groupby("q20")["ex5"].agg(["count", "mean"])
    # days of regime: position-in-regime age
    return out
