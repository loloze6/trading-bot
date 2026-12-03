def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            v = b["volume"].astype(float)
            m1 = v.rolling(30).mean(); m0 = v.shift(30).rolling(30).mean()
            b["vc"] = np.log(m1 / m0)
            b["vcz"] = (b["vc"] - b["vc"].rolling(60, min_periods=20).mean()) / b["vc"].rolling(60, min_periods=20).std()
            v7 = v.rolling(7).mean(); v30p = v.shift(7).rolling(30).mean()
            b["vc7"] = np.log(v7 / v30p)
            c = b["close"].astype(float)
            b["r30"] = c / c.shift(30) - 1
            for h in (5, 10, 20):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["ra"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            rows.append(b[["coin", "win", "pos", "timestamp", "vc", "vcz", "vc7", "r30", "f5", "f10", "f20", "ra"]])
    df = pd.concat(rows, ignore_index=True)
    df["day"] = pd.to_datetime(df["timestamp"]).dt.floor("D")
    out = {}
    def day_t(x, days):
        s = pd.Series(x.values, index=days.values).groupby(level=0).sum()
        n = len(s)
        return s.mean() / (s.std(ddof=1) / np.sqrt(n)) if n > 2 else np.nan, n
    # robustness over grid offsets: rho of each variable vs excess, h=5,10,20
    res = []
    for h in (5, 10, 20):
        drift = df[(df["pos"] % h == 0) & df[f"f{h}"].notna()].groupby("coin")[f"f{h}"].mean()
        for var in ("vc", "vcz", "vc7", "r30"):
            rhos = []; ns = []
            for off in range(h):
                g = df[((df["pos"] - off) % h == 0) & df["ra"] & df[var].notna() & df[f"f{h}"].notna()]
                if len(g) < 8: continue
                ex = g[f"f{h}"] - g["coin"].map(drift)
                rhos.append(stats.spearmanr(g[var], ex)[0]); ns.append(len(g))
            res.append(dict(h=h, var=var, offsets=len(rhos), mean_rho=np.mean(rhos), share_neg=np.mean(np.array(rhos) < 0), mean_n=np.mean(ns)))
    out["offset robustness rho vs excess (ra)"] = pd.DataFrame(res)
    # short side: top-tercile vc (within ra, all bars, h10 grid offset 0..9 pooled -> report per offset mean) raw fwd
    res = []
    for h in (5, 10, 20):
        g = df[df["ra"] & df["vc"].notna() & df[f"f{h}"].notna()].copy()
        g["t3"] = pd.qcut(g["vc"], 3, labels=["low", "mid", "high"])
        for k, gg in g.groupby("t3"):
            gs = gg[gg["pos"] % h == 0]
            tt, nd = day_t(gs[f"f{h}"], gs["day"]) if len(gs) > 3 else (np.nan, len(gs))
            res.append(dict(h=h, tercile=k, all_bars_raw=gg[f"f{h}"].mean(), share_fall=(gg[f"f{h}"] < 0).mean(), grid_n=len(gs), grid_raw=gs[f"f{h}"].mean(), grid_t_raw=tt))
    out["vc tercile raw fwd (ra)"] = pd.DataFrame(res)
    # vc high AND r30 high (crowd chasing): 2x2 on all bars, h10
    g = df[df["ra"] & df["vc"].notna() & df["r30"].notna() & df["f10"].notna()].copy()
    g["vhi"] = g["vc"] > g["vc"].median(); g["rhi"] = g["r30"] > g["r30"].median()
    out["2x2 vc x r30 raw f10 all bars (ra)"] = g.groupby(["vhi", "rhi"]).agg(n=("f10", "size"), raw=("f10", "mean"), share_fall=("f10", lambda x: (x < 0).mean()))
    # by coin all bars rho vc vs f10
    out["by coin all-bar rho vc f10 (ra)"] = g.groupby("coin").apply(lambda x: pd.Series(dict(n=len(x), rho=stats.spearmanr(x["vc"], x["f10"])[0], raw=x["f10"].mean())))
    g["year"] = pd.to_datetime(g["timestamp"]).dt.year
    out["by year all-bar rho vc f10 (ra)"] = g.groupby("year").apply(lambda x: pd.Series(dict(n=len(x), rho=stats.spearmanr(x["vc"], x["f10"])[0], raw=x["f10"].mean())))
    out["share of bars ra"] = df["ra"].mean()
    return out
