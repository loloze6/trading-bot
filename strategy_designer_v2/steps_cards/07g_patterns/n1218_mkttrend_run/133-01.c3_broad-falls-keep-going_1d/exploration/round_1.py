def explore(data):
    import numpy as np, pandas as pd
    H = 5
    rows = []
    allfwd = {}
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [k for k in b.columns if k.startswith("other_close_")]
            closes = pd.concat([c.rename("self")] + [b[k].astype(float) for k in oc], axis=1)
            d1 = closes.pct_change()
            up = (d1 > 0).sum(axis=1); dn = (d1 < 0).sum(axis=1); n = d1.notna().sum(axis=1)
            br1 = (up - dn) / n.replace(0, np.nan)
            breadth = br1.rolling(3).mean()
            r3 = closes / closes.shift(3) - 1
            mkt3 = r3.iloc[:, 1:].mean(axis=1)
            own3 = r3["self"]
            d1o = d1.iloc[:, 1:]
            mvol = d1o.mean(axis=1).rolling(60, min_periods=20).std()
            fwd = c.shift(-H) / c - 1
            df = pd.DataFrame({"coin": coin, "w": w, "ts": b["timestamp"].astype(str),
                               "breadth": breadth, "mkt3": mkt3, "own3": own3,
                               "mkt3z": mkt3 / (mvol * np.sqrt(3)), "fwd": fwd,
                               "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "wd": pd.to_datetime(b["timestamp"]).dt.dayofweek})
            df = df.iloc[::H]
            rows.append(df)
    D = pd.concat(rows).dropna(subset=["fwd", "breadth", "mkt3"])
    drift = D.groupby("coin")["fwd"].mean()
    D["unus"] = D["fwd"] - D["coin"].map(drift)
    D["gap"] = D["mkt3"] - D["own3"]

    def stat(g, col="unus", sign=1):
        x = g[col] * sign
        s = x.groupby(g["ts"]).sum()
        N = len(x)
        if N < 5: return pd.Series({"mean%": np.nan, "t": np.nan, "cases": N, "days": len(s)})
        return pd.Series({"mean%": 100 * x.mean(), "t": x.sum() / np.sqrt((s ** 2).sum()), "cases": N, "days": len(s)})

    out = {}
    D["bq"] = pd.cut(D["breadth"], [-1.01, -0.6, -0.3, 0, 0.3, 0.6, 1.01])
    out["fwd5 unusual by 3d breadth"] = D.groupby("bq", observed=True).apply(stat)
    D["mq"] = pd.qcut(D["mkt3z"], 5)
    out["fwd5 unusual by market 3d move z"] = D.groupby("mq", observed=True).apply(stat)
    out["fwd5 unusual by own 3d return quintile"] = D.groupby(pd.qcut(D["own3"], 5), observed=True).apply(stat)
    # laggard: gap in market direction
    D["lag"] = D["gap"] * np.sign(D["mkt3"])
    bro = D[D["breadth"].abs() >= 0.3].copy()
    bro["dirfwd"] = bro["unus"] * np.sign(bro["mkt3"])
    bro["lagq"] = pd.qcut(bro["lag"], 4)
    out["broad moves: fwd in market dir by lag quartile"] = bro.groupby("lagq", observed=True).apply(lambda g: stat(g, "dirfwd"))
    bro["side"] = np.where(bro["mkt3"] > 0, "broad rise", "broad fall")
    out["broad moves: lag quartile x side"] = bro.groupby(["side", "lagq"], observed=True).apply(lambda g: stat(g, "dirfwd"))
    # relative catch-up: coin minus market fwd? only coin fwd available; use gap closure via coin's own move
    D["reg"] = D["trend"].astype(str) + " " + D["agit"].astype(str)
    out["fwd5 after breadth<0 by regime"] = D[D["breadth"] < 0].groupby("reg").apply(stat)
    out["fwd5 after breadth>0 by regime"] = D[D["breadth"] > 0].groupby("reg").apply(stat)
    out["fwd5 by regime all"] = D.groupby("reg").apply(stat)
    out["fwd5 by weekday"] = D.groupby("wd").apply(stat)
    out["corr unus with breadth, mkt3z, own3, gap"] = pd.Series({k: D["unus"].corr(D[k]) for k in ["breadth", "mkt3z", "own3", "gap"]})
    # book
    dd = []
    for coin, wins in data["days"].items():
        for w, t in wins.items():
            dd.append(t.assign(coin=coin, w=w))
    Dy = pd.concat(dd)
    out["book daily mean bps by window"] = Dy.groupby("w")["book_return"].mean().mul(1e4)
    return out
