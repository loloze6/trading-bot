def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        allret = []
        for w, b in wins.items():
            c = b["close"].astype(float)
            allret.append((c.shift(-1)/c-1).dropna())
        mu1 = pd.concat(allret).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float); o = b["open"].astype(float)
            v = b["volume"].astype(float)
            rng = (h-l)
            base = rng.shift(1).rolling(30, min_periods=20).mean()
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "fa": (b["regime_trend"]=="falling")&(b["regime_agitation"]=="agitated"),
                "cl": (c-l)/rng.replace(0,np.nan),
                "wr": rng/base,
                "r1": c/c.shift(1)-1, "r3": c/c.shift(3)-1, "r5": c/c.shift(5)-1,
                "r10": c/c.shift(10)-1, "r20": c/c.shift(20)-1,
                "dhi20": c/h.rolling(20).max()-1,
                "dlo20": c/l.rolling(20).min()-1,
                "vr": v/v.shift(1).rolling(30, min_periods=20).mean(),
                "body": (c-o)/rng.replace(0,np.nan),
                "vol20": (c/c.shift(1)-1).rolling(20).std(),
                "f1": c.shift(-1)/c-1-mu1,
                "f3": c.shift(-3)/c-1-3*mu1,
                "f5": c.shift(-5)/c-1-5*mu1,
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "yr": pd.to_datetime(b["timestamp"]).dt.year,
                "alloc": b["postRebalance_current_allocation"].astype(float),
                "fc": b["forecast"].astype(float),
            })
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    F = D[D.fa].copy()
    out = {"n fa bars": len(F), "n fa days(coin)": F.groupby("coin").size()}
    def qtab(col, fut="f1", step=1, q=5):
        X = F[(F.pos % step)==0].dropna(subset=[col, fut])
        X = X.assign(qq=pd.qcut(X[col].rank(method="first"), q, labels=False))
        g = X.groupby("qq")[fut]
        t = g.mean()/(g.std()/np.sqrt(g.count()))
        r = pd.DataFrame({"lo": X.groupby("qq")[col].min(), "mean%": g.mean()*100, "n": g.count(), "t": t})
        sp = stats.spearmanr(X[col], X[fut])
        r.loc["spearman", "mean%"] = sp.correlation; r.loc["spearman","t"] = sp.correlation*np.sqrt(len(X))
        return r.round(4)
    for col in ["cl","wr","r1","r3","r5","r10","r20","dhi20","dlo20","vr","body","vol20"]:
        out[f"{col} -> f1"] = qtab(col)
    for col in ["r5","r10","r20","dhi20","dlo20","vol20"]:
        out[f"{col} -> f5 (grid5)"] = qtab(col, "f5", 5)
    X = F.dropna(subset=["f1"])
    g = X.groupby("wd")["f1"]
    out["weekday f1"] = pd.DataFrame({"mean%": g.mean()*100, "n": g.count(), "t": g.mean()/(g.std()/np.sqrt(g.count()))}).round(3)
    g = X.groupby("yr")["f1"]
    out["year f1"] = pd.DataFrame({"mean%": g.mean()*100, "n": g.count()}).round(3)
    # book gain on wide days by cl tercile
    X = X.assign(wq=pd.qcut(X.wr, 3, labels=False), cq=pd.qcut(X.cl, 3, labels=False))
    out["wr x cl f1 mean%"] = (X.pivot_table(index="wq", columns="cq", values="f1", aggfunc="mean")*100).round(3)
    out["wr x cl n"] = X.pivot_table(index="wq", columns="cq", values="f1", aggfunc="count")
    out["fa base f1 mean% / t"] = f"{X.f1.mean()*100:.3f} / {X.f1.mean()/(X.f1.std()/np.sqrt(len(X))):.2f}"
    return out
