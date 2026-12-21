def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    coins = list(data["bars"].keys())
    c0 = coins[0]; w0 = list(data["bars"][c0].keys())[0]
    cols = list(data["bars"][c0][w0].columns)
    out["bar columns"] = pd.Series(cols)
    out["trade columns"] = pd.Series(list(data["trades"][c0][list(data["trades"][c0].keys())[0]].columns)) if len(data["trades"][c0]) else "none"
    tc = [c for c in cols if "trade_count" in c.lower() or c.lower() in ("count","trades","num_trades","n_trades")]
    out["trade count cols"] = str(tc)
    # build grid samples
    rows = []
    allret = []
    for c in coins:
        for w, b in data["bars"][c].items():
            b = b.reset_index(drop=True)
            if len(b) < 50: continue
            cl = b["close"].astype(float)
            fwd = cl.shift(-10)/cl - 1
            r3 = cl/cl.shift(3) - 1
            r1 = cl/cl.shift(1) - 1
            vol20 = r1.rolling(20).std()
            vr = b["volume"]/b["volume"].shift(1).rolling(30).mean() - 1
            d = pd.DataFrame({"coin": c, "win": w, "fwd": fwd, "r3": r3, "r1": r1, "vol20": vol20, "vr": vr,
                              "trend": b.get("regime_trend"), "agit": b.get("regime_agitation"),
                              "pos": b.get("postRebalance_current_allocation"),
                              "wd": pd.to_datetime(b["timestamp"]).dt.weekday})
            if tc:
                n = b[tc[0]].astype(float).replace(0, np.nan)
                size = b["volume"]/n
                d["cr"] = n/n.shift(1).rolling(30).mean() - 1
                s3 = b["volume"].rolling(3).sum()/n.rolling(3).sum()
                s30 = b["volume"].rolling(30).sum()/n.rolling(30).sum()
                d["sr"] = s3/s30 - 1
            g = d.iloc[::10]
            rows.append(g)
    G = pd.concat(rows).dropna(subset=["fwd"])
    mu = G.groupby("coin")["fwd"].mean()
    G["ex"] = G["fwd"] - G["coin"].map(mu)
    def summ(df):
        x = df["ex"].dropna()
        if len(x) < 5: return pd.Series({"n": len(x)})
        return pd.Series({"n": len(x), "mean": x.mean(), "t": x.mean()/(x.std()/np.sqrt(len(x)))})
    out["n grid"] = len(G)
    out["by regime"] = G.groupby(["trend","agit"]).apply(summ)
    G["r3s"] = np.sign(G["r3"])
    out["by trend x r3 sign"] = G.groupby(["trend","r3s"]).apply(summ)
    G["r3q"] = G.groupby("trend")["r3"].transform(lambda s: pd.qcut(s, 4, labels=False, duplicates="drop"))
    out["by trend x r3 quartile"] = G.groupby(["trend","r3q"]).apply(summ)
    G["volq"] = G.groupby("coin")["vol20"].transform(lambda s: pd.qcut(s, 3, labels=False, duplicates="drop"))
    out["by trend x vol tercile"] = G.groupby(["trend","volq"]).apply(summ)
    if "cr" in G:
        G["crowd"] = (G["cr"]>0)&(G["sr"]<0)
        G["big"] = (G["sr"]>0)
        out["crowd x trend x r3 sign"] = G.groupby(["crowd","trend","r3s"]).apply(summ)
        out["bigsize x trend x r3 sign"] = G.groupby(["big","trend","r3s"]).apply(summ)
    # book daily
    D = []
    for c in coins:
        for w, d in data["days"][c].items():
            dd = d.copy(); dd["coin"]=c; dd["win"]=w; D.append(dd)
    D = pd.concat(D)
    D["wd"] = pd.to_datetime(D["day"]).dt.weekday
    out["book ret by weekday"] = D.groupby("wd")["book_return"].agg(["mean","count"])
    return out
