def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [k for k in b.columns if k.startswith("other_close_")]
            O = b[oc].astype(float)
            o3 = O / O.shift(3) - 1
            valid = o3.notna().sum(axis=1)
            down = (o3 < 0).sum(axis=1) / valid.replace(0, np.nan)
            up = (o3 > 0).sum(axis=1) / valid.replace(0, np.nan)
            oret = o3.mean(axis=1)
            r3 = c / c.shift(3) - 1
            r1 = c / c.shift(1) - 1
            f5 = c.shift(-5) / c - 1
            f1 = c.shift(-1) / c - 1
            vol = r1.rolling(20).std()
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "r3": r3, "down": down, "up": up, "oret": oret, "f5": f5, "f1": f1,
                               "vol": vol, "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "alloc": b["postRebalance_current_allocation"].astype(float),
                               "fc": b["forecast"].astype(float),
                               "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                               "day": pd.to_datetime(b["timestamp"]).dt.floor("D")})
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    drift5 = D[D.pos % 5 == 0].groupby("coin")["f5"].mean()
    D["u5"] = D["f5"] - D["coin"].map(drift5)
    G = D[(D.pos % 5 == 0) & D.u5.notna() & D.r3.notna() & D.down.notna()].copy()
    G["rel"] = G["r3"] - G["oret"]
    G["sgn"] = np.sign(G["r3"])
    # agreement share: share of others moving with the coin
    G["agree"] = np.where(G.r3 < 0, G.down, G.up)
    G["agreeb"] = pd.cut(G.agree, [-0.01, 0.34, 0.67, 1.01], labels=["alone", "split", "broad"])
    def summ(g):
        x = g["u5"]
        return pd.Series({"n": len(x), "mean_u5_pct": 100 * x.mean(),
                          "t": x.mean() / (x.std(ddof=1) / np.sqrt(len(x))) if len(x) > 2 else np.nan})
    out = {}
    out["by side x agreement (all regimes)"] = G.groupby(["sgn", "agreeb"]).apply(summ)
    out["by side x agreement x agitation"] = G.groupby(["agit", "sgn", "agreeb"]).apply(summ)
    out["by side x agreement x trend"] = G.groupby(["trend", "sgn", "agreeb"]).apply(summ)
    # relative move: coin minus others' mean over 3 days, quintiles
    G["relq"] = pd.qcut(G.rel, 5, labels=False)
    out["by relative 3d move quintile"] = G.groupby("relq").apply(summ)
    out["by others mean 3d move quintile"] = G.groupby(pd.qcut(G.oret, 5, labels=False)).apply(summ)
    # regressions
    for nm, col in [("rel", "rel"), ("oret", "oret"), ("r3", "r3")]:
        s = G[[col, "u5"]].dropna()
        lr = stats.linregress(s[col], s["u5"])
        out[f"slope u5 on {nm}"] = f"slope {lr.slope:.3f} t {lr.slope/lr.stderr:.2f} n {len(s)}"
    # book on days
    Dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; d["win"] = w; Dd.append(d)
    Dd = pd.concat(Dd, ignore_index=True)
    Dd["wd"] = pd.to_datetime(Dd["day"]).dt.weekday
    out["book by weekday (bps, n)"] = Dd.groupby("wd")["book_return"].agg(lambda x: 1e4 * x.mean()).to_frame("bps").join(
        Dd.groupby("wd")["coin_return"].agg(lambda x: 1e4 * x.mean()).to_frame("coin_bps"))
    # vol level and next-day return of the coin
    D["volq"] = D.groupby("coin")["vol"].transform(lambda x: pd.qcut(x, 5, labels=False, duplicates="drop"))
    out["coin next-day return by vol quintile x agit"] = D.groupby(["agit", "volq"])["f1"].agg(
        lambda x: f"{1e4*x.mean():.1f}bps t {x.mean()/(x.std()/np.sqrt(len(x))):.2f} n {len(x)}").unstack()
    return out
