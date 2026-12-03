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
            c = b["close"].astype(float)
            b["r30"] = c / c.shift(30) - 1
            b["r7"] = c / c.shift(7) - 1
            ret1 = c.pct_change()
            b["sd30"] = ret1.rolling(30).std()
            for h in (5, 10, 20, 40):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["ra"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            rows.append(b[["coin", "win", "pos", "timestamp", "vc", "r30", "r7", "sd30", "f5", "f10", "f20", "f40", "ra", "rc", "forecast"]])
    df = pd.concat(rows, ignore_index=True)
    # coin mean drift per horizon over all grid bars
    out = {}
    def grid(h, regime):
        g = df[(df["pos"] % h == 0) & df[regime] & df["vc"].notna() & df[f"f{h}"].notna()].copy()
        drift = df[(df["pos"] % h == 0) & df[f"f{h}"].notna()].groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift)
        return g
    summ = []
    for regime in ("ra", "rc"):
        for h in (5, 10, 20, 40):
            g = grid(h, regime)
            if len(g) < 10:
                continue
            rho, p = stats.spearmanr(g["vc"], g["ex"])
            hi = g[g["vc"] > g["vc"].median()]["ex"]; lo = g[g["vc"] <= g["vc"].median()]["ex"]
            t = stats.ttest_ind(hi, lo, equal_var=False).statistic
            summ.append(dict(regime=regime, h=h, n=len(g), rho_vc_ex=rho, p=p,
                             ex_hi_vol=hi.mean(), ex_lo_vol=lo.mean(), t_hi_minus_lo=t,
                             mean_raw=g[f"f{h}"].mean(), mean_ex=g["ex"].mean()))
    out["vc vs excess fwd, by regime & horizon"] = pd.DataFrame(summ)
    # quintiles in ra for h=20 and 10
    for h in (10, 20):
        g = grid(h, "ra")
        g["q"] = pd.qcut(g["vc"], 5, labels=False)
        out[f"ra quintile vc h{h}"] = g.groupby("q").agg(n=("ex", "size"), vc=("vc", "mean"), ex=("ex", "mean"), raw=(f"f{h}", "mean"), share_neg=(f"f{h}", lambda x: (x < 0).mean()))
    # by coin h20
    g = grid(20, "ra")
    out["ra by coin h20"] = g.groupby("coin").apply(lambda x: pd.Series(dict(n=len(x), rho=stats.spearmanr(x["vc"], x["ex"])[0] if len(x) > 3 else np.nan, raw=x["f20"].mean(), ex=x["ex"].mean())))
    # other situation variables in ra, h10 and h20 (all bars grid)
    res = []
    for h in (5, 10, 20):
        g = grid(h, "ra")
        for var in ("r30", "r7", "sd30"):
            gg = g.dropna(subset=[var])
            rho, p = stats.spearmanr(gg[var], gg["ex"])
            res.append(dict(h=h, var=var, n=len(gg), rho=rho, p=p))
    out["ra other vars vs excess"] = pd.DataFrame(res)
    # yearly raw fwd in ra
    g = grid(20, "ra")
    g["year"] = pd.to_datetime(g["timestamp"]).dt.year
    out["ra h20 by year"] = g.groupby("year").agg(n=("ex", "size"), raw=("f20", "mean"), ex=("ex", "mean"), vc=("vc", "mean"))
    return out
