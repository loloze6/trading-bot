def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allf = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(c)
            for i in range(0, n - 3, 3):
                allf.append(c[i + 3] / c[i] - 1)
        drift[coin] = np.mean(allf) if allf else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = (b["high"] - b["low"]) / b["close"]
            b["r1"] = rng / rng.rolling(20).mean() - 1
            b["r3"] = rng.rolling(3).mean() / rng.rolling(20).mean() - 1
            b["ret20"] = b["close"] / b["close"].shift(20) - 1
            b["ret3p"] = b["close"] / b["close"].shift(3) - 1
            b["clv"] = (b["close"] - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            b["dayret"] = b["close"] / b["close"].shift(1) - 1
            b["fwd3"] = b["close"].shift(-3) / b["close"] - 1
            b["fwd1"] = b["close"].shift(-1) / b["close"] - 1
            b["pos"] = np.arange(len(b))
            b["grid"] = b["pos"] % 3 == 0
            b["coin"] = coin; b["win"] = w
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["cc"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            b["alloc"] = b["postRebalance_current_allocation"]
            rows.append(b[["coin","win","r1","r3","ret20","ret3p","clv","dayret","fwd3","fwd1","grid","wd","cc","alloc"]])
    df = pd.concat(rows, ignore_index=True)
    df["ex3"] = df["fwd3"] - df["coin"].map(drift)
    g = df[df.grid & df.cc].dropna(subset=["r3","ex3","ret20"])
    out = {}
    out["n_cc_grid_by_coin"] = g.groupby("coin").size()
    def slope(d, x):
        d = d.dropna(subset=[x, "ex3"])
        if len(d) < 10: return pd.Series({"n": len(d)})
        r = stats.linregress(d[x], d["ex3"])
        return pd.Series({"n": len(d), "slope": r.slope, "t": r.slope / r.stderr, "mean_ex": d["ex3"].mean()})
    tab = {}
    for name, sub in [("all", g), ("ret20>0", g[g.ret20 > 0]), ("ret20<=0", g[g.ret20 <= 0])]:
        for x in ["r3", "r1", "ret20", "ret3p", "clv", "dayret"]:
            s = slope(sub, x); s.name = f"{name}|{x}"; tab[s.name] = s
    out["slopes"] = pd.DataFrame(tab).T
    g2 = g.copy()
    g2["r3q"] = pd.qcut(g2["r3"], 4, labels=False)
    g2["s20"] = np.where(g2.ret20 > 0, "up20", "down20")
    out["r3q_x_ret20"] = g2.groupby(["s20", "r3q"])["ex3"].agg(["count", "mean"])
    g2["dq"] = np.where(g2.dayret > 0, "upday", "downday")
    out["r1q_x_daydir"] = g2.assign(r1q=pd.qcut(g2["r1"], 3, labels=False)).groupby(["dq","r1q"])["ex3"].agg(["count","mean"])
    out["clv_tercile"] = g2.assign(cq=pd.qcut(g2["clv"], 3, labels=False)).groupby("cq")["ex3"].agg(["count","mean"])
    out["weekday_cc_fwd1"] = df[df.cc].groupby("wd")["fwd1"].agg(["count","mean"])
    out["ret20_quart_cc"] = g2.assign(q=pd.qcut(g2["ret20"], 4, labels=False)).groupby("q")["ex3"].agg(["count","mean"])
    return out
