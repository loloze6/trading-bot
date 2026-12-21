def explore(data):
    import numpy as np, pandas as pd
    out = {}
    coin_mean = {}
    for c, ws in data["bars"].items():
        rs = []
        for w, b in ws.items():
            r = b["close"].shift(-1) / b["close"] - 1
            rs.append(r.dropna())
        coin_mean[c] = pd.concat(rs).mean()
    rows = []
    for c, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            b["ret1"] = b["close"].shift(-1) / b["close"] - 1
            b["r1"] = b["close"] / b["close"].shift(1) - 1
            b["sd20"] = b["r1"].rolling(20).std()
            b["z1"] = b["r1"] / b["sd20"]
            b["ret20"] = b["close"] / b["close"].shift(20) - 1
            b["ret20s"] = b["ret20"] / (b["sd20"] * np.sqrt(20))
            for h in (5, 10):
                b["f%d" % h] = b["close"].shift(-h) / b["close"] - 1
            b["coin"] = c; b["win"] = w; b["i"] = np.arange(len(b))
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)
    tt = lambda x: x.mean() / x.std() * np.sqrt(len(x)) if len(x) > 2 else np.nan
    # daily coin return by regime cell, all days (is agitated itself the edge?)
    dd = d[d["ret1"].notna()].copy()
    dd["ex1"] = dd["ret1"] - dd["coin"].map(coin_mean)
    out["daily excess by agitation"] = dd.groupby("regime_agitation")["ex1"].agg(n="size", mean_bps=lambda x: x.mean()*1e4, t=tt)
    out["daily excess by cell"] = dd.groupby(["regime_trend", "regime_agitation"])["ex1"].agg(n="size", mean_bps=lambda x: x.mean()*1e4, t=tt)
    for h in (5, 10):
        g = d[(d["i"] % h == 0) & d["f%d" % h].notna()].copy()
        g["ex"] = g["f%d" % h] - g["coin"].map(coin_mean) * h
        out["fwd %dd excess by agitation" % h] = g.groupby("regime_agitation")["ex"].agg(n="size", mean="mean", t=tt)
        ga = g[(g["regime_agitation"] == "agitated") & g["ret20s"].notna()].copy()
        ga["r20s_q"] = pd.qcut(ga["ret20s"], 5, labels=False, duplicates="drop")
        out["agit fwd %dd by scaled ret20 quintile" % h] = ga.groupby("r20s_q").agg(n=("ex", "size"), r20s=("ret20s", "mean"),
            mean=("ex", "mean"), t=("ex", tt))
        up = ga[(ga["ret20"] > 0) & (ga["r1"] > 0)].copy()
        up["zq"] = pd.qcut(up["z1"], 3, labels=False, duplicates="drop")
        out["agit up-day ret20>0 fwd %dd by day z tercile" % h] = up.groupby("zq").agg(n=("ex", "size"), z=("z1", "mean"),
            mean=("ex", "mean"), t=("ex", tt))
        gc = g[(g["regime_agitation"] == "calm") & g["ret20s"].notna()].copy()
        gc["r20s_q"] = pd.qcut(gc["ret20s"], 5, labels=False, duplicates="drop")
        out["calm fwd %dd by scaled ret20 quintile" % h] = gc.groupby("r20s_q").agg(n=("ex", "size"), r20s=("ret20s", "mean"),
            mean=("ex", "mean"), t=("ex", tt))
    g = d[(d["i"] % 5 == 0) & d["f5"].notna() & (d["regime_agitation"] == "agitated") & d["ret20s"].notna()].copy()
    g["ex"] = g["f5"] - g["coin"].map(coin_mean) * 5
    g["mid"] = (g["ret20s"] > 0) & (g["ret20s"] < g["ret20s"].quantile(0.8))
    out["agit 5d mid-positive ret20 by coin"] = g[g["mid"]].groupby("coin")["ex"].agg(n="size", mean="mean", t=tt)
    out["agit 5d mid-positive ret20 by year"] = g[g["mid"]].groupby("year")["ex"].agg(n="size", mean="mean", t=tt)
    return out
