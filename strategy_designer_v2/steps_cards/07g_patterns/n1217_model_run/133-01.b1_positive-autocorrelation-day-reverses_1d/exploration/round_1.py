def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, ws in data["bars"].items():
        allr = []
        for w, b in ws.items():
            c = b["close"].astype(float).values
            allr.append(pd.Series(c).pct_change().dropna())
        mu = pd.concat(allr).mean()
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            nxt = c.shift(-1) / c - 1
            ac = r.rolling(61, min_periods=61).corr(r.shift(1))
            vol = r.rolling(30, min_periods=20).std()
            ts = pd.to_datetime(b["timestamp"])
            d = pd.DataFrame({"coin": coin, "w": w, "r": r, "nxt": nxt, "ex": nxt - mu, "ac": ac,
                              "vol": vol, "z": r / vol, "wd": ts.dt.weekday, "yr": ts.dt.year,
                              "tr": b["regime_trend"], "ag": b["regime_agitation"],
                              "alloc": b["postRebalance_current_allocation"].astype(float),
                              "fc": b["forecast"].astype(float)})
            rows.append(d)
    D = pd.concat(rows).dropna(subset=["r", "nxt"])
    D["cont"] = np.sign(D["r"]) * D["ex"]
    def summ(g, col):
        x = g[col].dropna()
        return pd.Series({"n": len(x), "mean%": 100 * x.mean(),
                          "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})
    out = {}
    A = D.dropna(subset=["ac"]).copy()
    A["acq"] = pd.qcut(A["ac"], 5, labels=False)
    out["continuation by ac quintile"] = A.groupby("acq").apply(lambda g: pd.concat([summ(g, "cont"), pd.Series({"ac_mean": g["ac"].mean()})]))
    D["zq"] = pd.qcut(D["z"].abs(), 4, labels=False)
    out["continuation by |z| quartile"] = D.groupby("zq").apply(lambda g: summ(g, "cont"))
    D["sgn"] = np.sign(D["r"])
    out["next excess by sign x |z| quartile"] = D.groupby(["sgn", "zq"]).apply(lambda g: summ(g, "ex"))
    out["continuation by trend x agitation"] = D.groupby(["tr", "ag"]).apply(lambda g: summ(g, "cont"))
    out["next excess by trend x agitation"] = D.groupby(["tr", "ag"]).apply(lambda g: summ(g, "ex"))
    out["next excess by weekday"] = D.groupby("wd").apply(lambda g: summ(g, "ex"))
    D["vq"] = D.groupby("coin")["vol"].transform(lambda s: pd.qcut(s, 4, labels=False, duplicates="drop"))
    out["next excess by vol quartile"] = D.groupby("vq").apply(lambda g: summ(g, "ex"))
    out["continuation by vol quartile"] = D.groupby("vq").apply(lambda g: summ(g, "cont"))
    D["pnl"] = D["alloc"] * D["nxt"]
    out["position pnl by trend x agitation"] = D[D["alloc"] != 0].groupby(["tr", "ag"]).apply(lambda g: summ(g, "pnl"))
    out["continuation by coin"] = D.groupby("coin").apply(lambda g: summ(g, "cont"))
    out["continuation by year"] = D.groupby("yr").apply(lambda g: summ(g, "cont"))
    return out
