def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            hi = c.rolling(20, min_periods=20).max()
            sd = r1.rolling(20, min_periods=20).std()
            dep = (c - hi) / hi / sd
            rec = b.get("debug_info.components.depth.last_history_value")
            if rec is not None:
                dep = rec.astype(float).where(rec.notna(), dep)
            up = (c > b["open"].astype(float)).astype(int)
            n = len(b)
            for h in (1, 3, 5, 10):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, i=i, ts=b.loc[i, "timestamp"],
                                     dep=dep.iloc[i], up=up.iloc[i],
                                     ret=c.iloc[i + h] / c.iloc[i] - 1,
                                     tr=b.loc[i, "regime_trend"], ag=b.loc[i, "regime_agitation"]))
    df = pd.DataFrame(rows)
    df["day"] = pd.to_datetime(df["ts"]).dt.floor("D")
    drift = df.groupby(["coin", "h"])["ret"].mean().rename("drift")
    df = df.join(drift, on=["coin", "h"])
    df["ex"] = df["ret"] - df["drift"]
    df = df.dropna(subset=["dep", "ret"])

    def clus(d):
        x = d["dep"].values; y = d["ex"].values
        if len(d) < 20: return (np.nan, np.nan, len(d))
        X = np.c_[np.ones(len(x)), x]
        beta = np.linalg.lstsq(X, y, rcond=None)[0]
        e = y - X @ beta
        XtX = np.linalg.inv(X.T @ X)
        g = pd.DataFrame(X * e[:, None]).groupby(d["day"].values).sum().values
        G = len(g)
        V = XtX @ (g.T @ g) @ XtX * G / max(G - 1, 1)
        return (beta[1], beta[1] / np.sqrt(V[1, 1]), len(d))

    cc = df[(df.tr == "choppy") & (df.ag == "calm")]
    res = []
    for reg, d0 in [("choppy calm", cc), ("choppy all", df[df.tr == "choppy"]),
                    ("choppy agitated", df[(df.tr == "choppy") & (df.ag == "agitated")]),
                    ("all bars", df)]:
        for h in (1, 3, 5, 10):
            s, t, nn = clus(d0[d0.h == h])
            res.append(dict(reg=reg, h=h, slope=s, t=t, n=nn))
    out["slope of excess ret on raw depth (neg slope=deeper rises less... pos=deeper falls)"] = pd.DataFrame(res)

    for h in (1, 3, 10):
        d = cc[cc.h == h].copy()
        d["q"] = pd.qcut(d["dep"], 5, labels=False, duplicates="drop")
        out[f"cc h{h} by depth quintile (0 deepest)"] = d.groupby("q").agg(
            dep=("dep", "mean"), ex=("ex", "mean"), ret=("ret", "mean"), n=("ex", "size"),
            t=("ex", lambda v: v.mean() / (v.std() / np.sqrt(len(v)))))
    for h in (1, 3):
        d = cc[cc.h == h]
        out[f"cc h{h} by up/down day"] = pd.DataFrame(
            {u: pd.Series(clus(d[d.up == u]), index=["slope", "t", "n"]) for u in (0, 1)}).T
        out[f"cc h{h} by coin"] = pd.DataFrame(
            {k: pd.Series(clus(g), index=["slope", "t", "n"]) for k, g in d.groupby("coin")}).T
        g = d.copy(); g["yr"] = pd.to_datetime(g["ts"]).dt.year
        out[f"cc h{h} by year"] = pd.DataFrame(
            {k: pd.Series(clus(x), index=["slope", "t", "n"]) for k, x in g.groupby("yr")}).T
    d = cc[cc.h == 3]
    out["cc h3 mean excess & ret overall"] = pd.Series({"ex": d.ex.mean(), "ret": d.ret.mean(),
        "t_ex": d.ex.mean() / (d.ex.std() / np.sqrt(len(d))), "n": len(d)})
    return out
