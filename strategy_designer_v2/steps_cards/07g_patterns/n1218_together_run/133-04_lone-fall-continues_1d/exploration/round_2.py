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
            O3 = (O / O.shift(3) - 1)
            mkt3 = O3.mean(axis=1)
            sh_dn = (O3 < 0).sum(axis=1) / O3.notna().sum(axis=1).replace(0, np.nan)
            r1 = c.pct_change()
            vol3 = r1.rolling(30).std() * np.sqrt(3)
            Or1 = O.pct_change()
            mvol3 = Or1.mean(axis=1).rolling(30).std() * np.sqrt(3)
            f5 = c.shift(-5) / c - 1
            df = pd.DataFrame({"coin": coin, "w": w, "ts": b["timestamp"], "r3": r3, "mkt3": mkt3,
                               "sh_dn": sh_dn, "f5": f5, "vol3": vol3, "mvol3": mvol3,
                               "trend": b["regime_trend"], "agit": b["regime_agitation"]})
            rows.append(df.iloc[::5])
    D = pd.concat(rows, ignore_index=True).dropna(subset=["r3", "f5", "mkt3", "vol3", "mvol3"])
    D["adj"] = D["f5"] - D.groupby("coin")["f5"].transform("mean")
    D["zm"] = D["mkt3"] / D["mvol3"]
    D["zo"] = D["r3"] / D["vol3"]
    D["breadth"] = (0.5 - D["sh_dn"])  # + = most others rose
    def ct(g, col="adj"):
        x = g[col].dropna()
        if len(x) < 10: return pd.Series({"n": len(x), "mean%": np.nan, "t": np.nan, "days": 0})
        m = x.mean(); dev = (x - m).groupby(g.loc[x.index, "ts"]).sum(); G = len(dev)
        se = np.sqrt((dev**2).sum() * G / max(G - 1, 1)) / len(x)
        return pd.Series({"n": len(x), "mean%": 100*m, "t": m/se, "days": G})
    def slope(g, xcol):
        x = g[xcol]; y = g["adj"]; ok = x.notna() & y.notna(); x = x[ok]; y = y[ok]
        xc = x - x.mean(); b = (xc*(y-y.mean())).sum()/(xc**2).sum()
        e = y - y.mean() - b*xc
        s = (xc*e).groupby(g.loc[x.index, "ts"]).sum(); G = len(s)
        se = np.sqrt((s**2).sum()*G/(G-1))/(xc**2).sum()
        return pd.Series({"n": len(x), "slope%": 100*b, "t": b/se, "days": G})
    out = {}
    out["fwd adj by market 3d z quintile"] = D.assign(q=pd.qcut(D["zm"], 5)).groupby("q").apply(ct)
    out["fwd adj by own 3d z quintile"] = D.assign(q=pd.qcut(D["zo"], 5)).groupby("q").apply(ct)
    out["slopes all"] = pd.DataFrame({k: slope(D, k) for k in ["zm", "zo", "breadth"]}).T
    out["slope zm by trend"] = D.groupby("trend").apply(lambda g: slope(g, "zm"))
    out["slope zm by agit"] = D.groupby("agit").apply(lambda g: slope(g, "zm"))
    out["slope zo by trend"] = D.groupby("trend").apply(lambda g: slope(g, "zo"))
    D["lonez"] = D["zo"] - D["zm"]
    out["slope lone part (own z minus mkt z)"] = slope(D, "lonez")
    # book around its largest days
    B = pd.concat([d.assign(coin=c, w=w) for c, ws in data["days"].items() for w, d in ws.items()])
    B = B.dropna(subset=["book_return"])
    nz = B[B["book_return"] != 0]
    out["book nonzero days"] = pd.Series({"n": len(nz), "mean bps": 1e4*nz["book_return"].mean(),
        "share>0": (nz["book_return"] > 0).mean(),
        "coin ret same days bps": 1e4*nz["coin_return"].mean()})
    out["book nonzero by coin bps"] = nz.groupby("coin")["book_return"].agg(lambda x: 1e4*x.mean())
    return out
