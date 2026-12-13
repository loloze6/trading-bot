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
            b["fwd10"] = b["close"].shift(-10) / b["close"] - 1
            b["up"] = b["close"] > b["close"].shift(1)
            b["dret"] = b["close"] / b["close"].shift(1) - 1
            b["vr"] = b["volume"] / b["volume"].rolling(30).mean().shift(1)
            b["ret20p"] = b["close"] / b["close"].shift(20) - 1
            b["ret60p"] = b["close"] / b["close"].shift(60) - 1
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
    def safe(name, f):
        try:
            out[name] = f()
        except Exception as e:
            out[name] = "err " + str(e)[:60]
    safe("share of summed pos*ret1 by coin", lambda: (R.groupby("coin").pr.sum() / tot).round(3))
    safe("share of summed pos*ret1 by year", lambda: (R.groupby("year").pr.sum() / tot).round(3))
    safe("excl ETH: mean pr bps, drift bps, n", lambda: f"{R[R.coin!='ETHUSD'].pr.mean()*1e4:.2f} {R[R.coin!='ETHUSD'].drift.mean()*1e4:.2f} n={(R.coin!='ETHUSD').sum()}")
    safe("t of pr all", lambda: f"{stats.ttest_1samp(R.pr,0).statistic:.2f} n={len(R)}")
    safe("share of sum from top 10 coin-days", lambda: float(R.pr.sort_values(ascending=False).head(10).sum() / tot))
    safe("ret1 in regime by age bucket bps", lambda: R.groupby(pd.cut(R.age, [-1, 10, 30, 60, 1000])).ret1.agg(["count", "mean"]).assign(mean=lambda d: d["mean"]*1e4))
    safe("corr alloc vs forecast in regime", lambda: float(R[["alloc","forecast"]].corr().iloc[0,1]))
    G = B[B.pos % 5 == 0].dropna(subset=["fwd5"])
    mu5 = G.groupby("coin")["fwd5"].mean()
    G = G.assign(ex5=G.fwd5 - G.coin.map(mu5))
    GR = G[G.inreg].copy()
    safe("grid tot5 mean %, t, n", lambda: f"{GR.fwd5.mean()*100:.2f} t={stats.ttest_1samp(GR.fwd5,0).statistic:.2f} n={len(GR)}")
    for col in ["ret20p", "ret60p", "age", "dret"]:
        def f(col=col):
            xx = GR[[col, "ex5"]].dropna()
            r = stats.linregress(xx[col], xx["ex5"])
            return f"n={len(xx)} slope={r.slope:.4g} t={r.slope/r.stderr:.2f}"
        safe(f"slope ex5 on {col}", f)
    safe("ex5 by 60d past ret quartile", lambda: GR.dropna(subset=["ret60p"]).assign(q=lambda d: pd.qcut(d.ret60p.rank(method="first"), 4, labels=False)).groupby("q")["ex5"].agg(["count","mean"]))
    U = GR[GR.up].dropna(subset=["vr"]).copy()
    def fu():
        r = stats.linregress(np.log(U.vr), U.ex5)
        return f"n={len(U)} t={r.slope/r.stderr:.2f}"
    safe("up days slope ex5 on log vr", fu)
    def fr():
        x = U.assign(rk=U.vr.rank(pct=True))
        r = stats.linregress(x.rk, x.ex5)
        return f"n={len(x)} t={r.slope/r.stderr:.2f}"
    safe("up days slope ex5 on vr rank", fr)
    def ftop():
        top = U[U.vr >= U.vr.quantile(0.75)]
        return top.groupby("coin").ex5.agg(["count", "mean", "median"])
    safe("top vr up days ex5 by coin", ftop)
    def ftop2():
        top = U[U.vr >= U.vr.quantile(0.75)]
        return f"mean {top.ex5.mean()*100:.2f} median {top.ex5.median()*100:.2f} t={stats.ttest_1samp(top.ex5,0).statistic:.2f} n={len(top)}; rest mean {U[U.vr < U.vr.quantile(0.75)].ex5.mean()*100:.2f}"
    safe("top vr up days summary", ftop2)
    # all bars (not only grid) up days in regime, vr top quartile vs rest, 5d ex, by window count
    A = B[B.inreg & B.up].dropna(subset=["vr","fwd5"]).copy()
    A["ex5"] = A.fwd5 - A.coin.map(mu5)
    safe("all up days in regime: ex5 by vr quintile (overlapping)", lambda: A.assign(q=pd.qcut(A.vr.rank(method="first"),5,labels=False)).groupby("q").ex5.agg(["count","mean"]))
    # agitated rising check of brief
    AG = G[(G.regime_trend=="rising")&(G.regime_agitation=="agitated")&G.up].dropna(subset=["vr"])
    def fag():
        r = stats.linregress(np.log(AG.vr), AG.ex5)
        return f"n={len(AG)} t={r.slope/r.stderr:.2f}"
    safe("rising agitated up days slope ex5 on log vr", fag)
    return out
