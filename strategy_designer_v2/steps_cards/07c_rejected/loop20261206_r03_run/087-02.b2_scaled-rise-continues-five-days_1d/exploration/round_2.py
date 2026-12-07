def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    hs = [1, 2, 3, 5]
    drift = {}
    for coin, ws in bars.items():
        for h in hs:
            r = []
            for w, df in ws.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    r.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(r)
    def clt(x, day):
        g = pd.DataFrame({"x": x - x.mean(), "d": day}).groupby("d")["x"].sum()
        G = len(g)
        se = np.sqrt((g ** 2).sum() * G / (G - 1)) / len(x)
        return x.mean() / se, G
    res = {}
    for h in hs:
        rows = []
        for coin, ws in bars.items():
            for w, df in ws.items():
                df = df.reset_index(drop=True)
                c = df["close"]
                sd = c.pct_change().rolling(30, min_periods=20).std()
                push = (c / c.shift(3) - 1) / sd
                ra = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "agitated")
                ts = pd.to_datetime(df["timestamp"])
                n = len(df)
                for i in range(0, n - h, h):
                    if ra.iloc[i] and not np.isnan(push.iloc[i]):
                        rows.append({"coin": coin, "w": w, "year": ts.iloc[i].year,
                                     "day": ts.iloc[i].floor("D"), "push": push.iloc[i],
                                     "x": c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)],
                                     "tot": c.iloc[i + h] / c.iloc[i] - 1})
        d = pd.DataFrame(rows)
        p = d[d["push"] > 0].copy()
        t, G = clt(p["x"], p["day"])
        tw, _ = clt(p["x"] * p["push"] / p["push"].mean(), p["day"])
        sp = stats.spearmanr(d["push"], d["x"])
        p["ter"] = pd.qcut(p["push"], 3, labels=["low", "mid", "high"])
        ter = p.groupby("ter")["x"].mean()
        nb = p[p["year"] != 2017]
        tnb, Gnb = clt(nb["x"], nb["day"])
        res[f"h{h}"] = {"n_all": len(d), "n_pos": len(p), "days": G, "ex_pos": p["x"].mean(),
                        "t_clust": t, "t_pushweighted": tw, "tot_pos": p["tot"].mean(),
                        "spearman_all": sp[0], "sp_p": sp[1],
                        "low": ter["low"], "mid": ter["mid"], "high": ter["high"],
                        "ex_no2017": nb["x"].mean(), "t_no2017": tnb, "n_no2017": len(nb)}
        if h == 3:
            out["h3 pos push by year"] = p.groupby("year")["x"].agg(["count", "mean"]).round(4)
            out["h3 pos push by coin"] = p.groupby("coin")["x"].agg(["count", "mean"]).round(4)
            q = d.copy(); q["q"] = pd.qcut(q["push"], 5, labels=False)
            out["h3 all quintiles"] = q.groupby("q").agg(n=("x", "size"), ex=("x", "mean"), pmean=("push", "mean")).round(4)
    out["positive push, grid per horizon"] = pd.DataFrame(res).T.round(4)
    return out
