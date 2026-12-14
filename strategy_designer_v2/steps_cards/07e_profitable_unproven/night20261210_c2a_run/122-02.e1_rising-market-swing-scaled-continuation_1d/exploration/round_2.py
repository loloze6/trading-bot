def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            r = b["close"].pct_change()
            for h in [5, 10]:
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["sr"] = (b["close"] / b["close"].shift(5) - 1) / (r.rolling(20).std() * np.sqrt(5))
            b["vr5"] = b["volume"].rolling(5).mean() / b["volume"].rolling(60).median().shift(5)
            b["coin"] = coin; b["win"] = w
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["idx"] = np.arange(len(b))
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)

    def clustered_slope(g, x, y):
        X = g[x].values; Y = g[y].values
        xm = X - X.mean()
        beta = (xm * (Y - Y.mean())).sum() / (xm ** 2).sum()
        a = Y.mean() - beta * X.mean()
        e = Y - a - beta * X
        s = pd.Series(xm * e).groupby(g["day"].values).sum()
        se = np.sqrt((s ** 2).sum()) / (xm ** 2).sum()
        return beta, beta / se, g["day"].nunique()

    def clustered_mean(g, y):
        s = g.groupby("day")[y].sum()
        n = len(g)
        m = g[y].mean()
        dev = (g[y] - m).groupby(g["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / n
        return m * 100, m / se, g["day"].nunique()

    res = []; res2 = []
    for h in [5, 10]:
        drift = B[B["idx"] % h == 0].groupby("coin")[f"f{h}"].mean()
        G = B[(B["idx"] % h == 0) & (B["regime_trend"] == "rising")].dropna(subset=[f"f{h}", "sr", "vr5"]).copy()
        G["ex"] = G[f"f{h}"] - G["coin"].map(drift)
        G["sv"] = G["sr"].clip(lower=0) * np.log(G["vr5"].clip(lower=0.05))
        P = G[G["sr"] > 0]
        for name, g in [("all", G), ("agitated", G[G["regime_agitation"] == "agitated"]),
                        ("calm", G[G["regime_agitation"] == "calm"]),
                        ("not_2017_2021", G[~G["year"].isin([2017, 2021])])]:
            if len(g) > 20:
                b_, t_, d_ = clustered_slope(g, "sr", "ex")
                res.append({"h": h, "set": name, "x": "sr", "n": len(g), "days": d_, "slope": b_, "t": t_})
        for name, g in [("sr>0", P), ("sr>0 agitated", P[P["regime_agitation"] == "agitated"]),
                        ("sr>0 not_2017_2021", P[~P["year"].isin([2017, 2021])])]:
            for x in ["sr", "vr5", "sv"]:
                gg = g.dropna(subset=[x])
                if len(gg) > 20:
                    b_, t_, d_ = clustered_slope(gg, x, "ex")
                    res.append({"h": h, "set": name, "x": x, "n": len(gg), "days": d_, "slope": b_, "t": t_})
        P = P.copy()
        P["vq"] = pd.qcut(P["vr5"], 3, labels=False)
        for q, g in P.groupby("vq"):
            m, t, d = clustered_mean(g, "ex")
            res2.append({"h": h, "vol_tercile": q, "n": len(g), "days": d, "ex_pct": m, "t": t,
                         "share_2017_2021": g["year"].isin([2017, 2021]).mean()})
            gn = g[~g["year"].isin([2017, 2021])]
            m, t, d = clustered_mean(gn, "ex")
            res2.append({"h": h, "vol_tercile": f"{q} ex1721", "n": len(gn), "days": d, "ex_pct": m, "t": t,
                         "share_2017_2021": 0})
    out["slopes"] = pd.DataFrame(res)
    out["vol_terciles_sr_pos"] = pd.DataFrame(res2)
    return out
