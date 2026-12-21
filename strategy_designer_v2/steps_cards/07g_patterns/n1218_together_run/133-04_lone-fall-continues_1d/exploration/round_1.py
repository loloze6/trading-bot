def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [k for k in b.columns if k.startswith("other_close_")]
            O = b[oc].astype(float)
            r3 = c / c.shift(3) - 1
            O3 = O / O.shift(3) - 1
            n_av = O3.notna().sum(axis=1)
            sh_dn = (O3 < 0).sum(axis=1) / n_av.replace(0, np.nan)
            med_o3 = O3.median(axis=1)
            f5 = c.shift(-5) / c - 1
            Of5 = (O.shift(-5) / O - 1).mean(axis=1)
            r1 = c.pct_change()
            vol = r1.rolling(30).std() * np.sqrt(3)
            df = pd.DataFrame({"coin": coin, "w": w, "ts": b["timestamp"], "r3": r3, "sh_dn": sh_dn,
                               "rel3": r3 - med_o3, "f5": f5, "relf5": f5 - Of5, "vol": vol,
                               "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "fc": b["forecast"], "pos": b["postRebalance_current_allocation"]})
            df = df.iloc[::5]
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    D = D.dropna(subset=["r3", "f5", "sh_dn"])
    D["drift"] = D.groupby("coin")["f5"].transform("mean")
    D["adj"] = D["f5"] - D["drift"]
    D["dir"] = np.sign(D["r3"])
    D["cont"] = D["adj"] * D["dir"]          # continuation of own 3d move, drift-removed
    D["relcont"] = D["relf5"] * np.sign(D["rel3"])
    D["sh_same"] = np.where(D["dir"] < 0, D["sh_dn"], 1 - D["sh_dn"])
    D["broad"] = np.where(D["sh_same"] > 0.5, "broad", "lone")
    D["z3"] = (D["r3"].abs() / D["vol"])
    D["mag"] = pd.qcut(D["z3"], 3, labels=["small", "mid", "large"])

    def ct(g, col):
        x = g[col].dropna()
        if len(x) < 10: return pd.Series({"n": len(x), "mean%": np.nan, "t": np.nan, "days": 0})
        m = x.mean()
        dev = (x - m).groupby(g.loc[x.index, "ts"]).sum()
        G = len(dev)
        se = np.sqrt((dev**2).sum() * G / max(G - 1, 1)) / len(x)
        return pd.Series({"n": len(x), "mean%": 100 * m, "t": m / se if se > 0 else np.nan, "days": G})

    out = {}
    out["cont by dir x breadth"] = D.groupby(["dir", "broad"]).apply(lambda g: ct(g, "cont"))
    out["cont by dir x breadth x mag"] = D.groupby(["dir", "broad", "mag"]).apply(lambda g: ct(g, "cont"))
    D["shq"] = pd.cut(D["sh_dn"], [-0.01, 0.2, 0.4, 0.6, 0.8, 1.0])
    out["fwd adj return by share of others down"] = D.groupby("shq").apply(lambda g: ct(g, "adj"))
    out["rel move continuation (coin vs others)"] = D.assign(rq=pd.qcut(D["rel3"], 5)).groupby("rq").apply(lambda g: ct(g, "relf5"))
    out["cont by regime x dir"] = D.groupby(["trend", "agit", "dir"]).apply(lambda g: ct(g, "cont"))
    D["vq"] = pd.qcut(D["vol"], 3, labels=["lowvol", "midvol", "hivol"])
    out["adj by vol tercile x dir"] = D.groupby(["vq", "dir"]).apply(lambda g: ct(g, "cont"))
    out["adj by coin"] = D.groupby("coin").apply(lambda g: ct(g, "adj"))
    D["wd"] = pd.to_datetime(D["ts"]).dt.weekday
    out["adj by weekday"] = D.groupby("wd").apply(lambda g: ct(g, "adj"))
    # book
    bk = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            bk.append(d.assign(coin=coin, w=w))
    B = pd.concat(bk)
    out["book daily mean bps by window"] = B.groupby("w")["book_return"].agg(lambda x: 1e4 * x.mean())
    tr = pd.concat([t.assign(coin=c) for c, ws in data["trades"].items() for t in ws.values()])
    out["trades"] = tr.groupby("side")["net_profit_loss_percent"].agg(["count", "mean", "median"])
    return out
