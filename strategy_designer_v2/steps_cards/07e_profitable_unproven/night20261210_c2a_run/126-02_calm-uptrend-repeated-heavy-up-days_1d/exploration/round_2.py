def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]
    rows = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.copy().reset_index(drop=True)
            b["coin"] = c; b["win"] = w; b["pos"] = np.arange(len(b))
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["ret1"] = b["close"].shift(-1) / b["close"] - 1
            b["fwd5"] = b["close"].shift(-5) / b["close"] - 1
            b["up"] = b["close"] > b["close"].shift(1)
            b["dret"] = b["close"] / b["close"].shift(1) - 1
            b["vr"] = b["volume"] / b["volume"].rolling(30).mean().shift(1)
            b["ret20p"] = b["close"] / b["close"].shift(20) - 1
            b["ret60p"] = b["close"] / b["close"].shift(60) - 1
            b["ma200d"] = b["close"] / b["close"].rolling(min(200, len(b))).mean() - 1
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            blk = (b["inreg"] != b["inreg"].shift()).cumsum()
            b["age"] = b.groupby(blk).cumcount()
            b["alloc"] = b["postRebalance_current_allocation"]
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    mu = B.groupby("coin")["ret1"].mean()
    R = B[B.inreg].dropna(subset=["ret1"]).copy()
    R["pr"] = R.alloc * R.ret1
    R["drift"] = R.alloc * R.coin.map(mu)
    tot = R.pr.sum()
    out["share of summed pos*ret1 by coin"] = (R.groupby("coin").pr.sum() / tot).round(3)
    out["share of summed pos*ret1 by year"] = (R.groupby("year").pr.sum() / tot).round(3)
    x = R[R.coin != "ETHUSD"]
    out["excl ETH: mean pr bps, drift bps, n"] = f"{x.pr.mean()*1e4:.2f} {x.drift.mean()*1e4:.2f} n={len(x)}"
    out["t of pr all"] = f"{stats.ttest_1samp(R.pr,0).statistic:.2f} n={len(R)}"
    top = R.pr.sort_values(ascending=False)
    out["share of sum from top 10 coin-days"] = float(top.head(10).sum() / tot)
    out["ret1 in regime by age bucket bps"] = R.groupby(pd.cut(R.age, [-1, 10, 30, 60, 1000])).ret1.agg(["count", "mean"]).assign(mean=lambda d: d["mean"]*1e4)
    # grid 5
    G = B[B.pos % 5 == 0].dropna(subset=["fwd5"])
    mu5 = G.groupby("coin")["fwd5"].mean()
    G = G.assign(ex5=G.fwd5 - G.coin.map(mu5), tot5=G.fwd5)
    GR = G[G.inreg]
    out["grid tot5 mean %, t, n"] = f"{GR.tot5.mean()*100:.2f} t={stats.ttest_1samp(GR.tot5,0).statistic:.2f} n={len(GR)}"
    for col in ["ret20p", "ret60p", "ma200d", "age", "dret"]:
        xx = GR[[col, "ex5"]].dropna()
        r = stats.linregress(xx[col], xx["ex5"])
        out[f"slope ex5 on {col}"] = f"n={len(xx)} slope={r.slope:.4g} t={r.slope/r.stderr:.2f}"
    GR = GR.assign(q60=pd.qcut(GR.ret60p.rank(method="first"), 4, labels=False))
    out["ex5 by 60d past ret quartile"] = GR.groupby("q60")["ex5"].agg(["count", "mean"])
    GR = GR.assign(qma=pd.qcut(GR.ma200d.rank(method="first"), 4, labels=False))
    out["ex5 by dist to 200d mean quartile"] = GR.groupby("qma")["ex5"].agg(["count", "mean"])
    # single up day graded by vr (brief), grid; t of slope on up days
    U = GR[GR.up].dropna(subset=["vr"])
    r = stats.linregress(U.vr, U.ex5)
    out["up days slope ex5 on vr"] = f"n={len(U)} t={r.slope/r.stderr:.2f}"
    U2 = U.assign(lv=np.log(U.vr))
    r = stats.linregress(U2.lv, U2.ex5)
    out["up days slope ex5 on log vr"] = f"n={len(U2)} t={r.slope/r.stderr:.2f}"
    top = U[U.vr >= U.vr.quantile(0.75)]
    out["top vr up days ex5 by coin"] = top.groupby("coin").ex5.agg(["count", "mean"])
    out["top vr up days: ex5 median, t"] = f"{top.ex5.median()*100:.2f} t={stats.ttest_1samp(top.ex5,0).statistic:.2f}"
    # up-day ex5 by up-day return quartile
    U = U.assign(qd=pd.qcut(U.dret.rank(method="first"), 4, labels=False))
    out["up days ex5 by day return quartile"] = U.groupby("qd")["ex5"].agg(["count", "mean"])
    return out
