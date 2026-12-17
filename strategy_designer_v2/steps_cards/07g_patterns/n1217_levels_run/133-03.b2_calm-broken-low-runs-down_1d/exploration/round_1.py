def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            r1 = pd.Series(c).pct_change().values
            ret20 = pd.Series(c).pct_change(20).values
            ret5 = pd.Series(c).pct_change(5).values
            vol20 = pd.Series(r1).rolling(20).std().values
            # distance to 90-bar low (excluding current), known at close
            low90 = pd.Series(b["low"].values).shift(1).rolling(90, min_periods=30).min().values
            high90 = pd.Series(b["high"].values).shift(1).rolling(90, min_periods=30).max().values
            dlow = c / low90 - 1
            dhigh = c / high90 - 1
            rng = (b["high"] - b["low"]).values / c
            clv = ((c - b["low"].values) / (b["high"].values - b["low"].values).clip(1e-12))
            for i in range(0, n - H, H):
                rows.append(dict(coin=coin, w=w, i=i,
                                 fwd=c[i + H] / c[i] - 1,
                                 fc=b["forecast"].iloc[i],
                                 alloc=b["postRebalance_current_allocation"].iloc[i],
                                 trend=b["regime_trend"].iloc[i],
                                 agit=b["regime_agitation"].iloc[i],
                                 ret20=ret20[i], ret5=ret5[i], vol20=vol20[i],
                                 dlow=dlow[i], dhigh=dhigh[i], rng=rng[i], clv=clv[i],
                                 wd=pd.Timestamp(b["timestamp"].iloc[i]).weekday()))
    g = pd.DataFrame(rows)
    allmean = g.groupby("coin")["fwd"].mean()
    g["ex"] = g["fwd"] - g["coin"].map(allmean)
    out = {}

    def summ(df, key):
        t = df.groupby(key)["ex"].agg(["count", "mean", "std"])
        t["t"] = t["mean"] / (t["std"] / np.sqrt(t["count"]))
        return t.round(4)

    out["grid n"] = len(g)
    out["by trend x agit"] = summ(g, ["trend", "agit"])
    g["fcbin"] = pd.cut(g["fc"], [-21, -10, -5, -1e-9, 1e-9, 21], labels=["<-10", "-10..-5", "-5..0", "0", ">0"])
    out["by forecast bin"] = summ(g, "fcbin")
    act = g[g["fc"] < 0]
    out["short cases by trend"] = summ(act, "trend")
    for col in ["ret20", "ret5", "vol20", "dlow", "dhigh", "rng", "clv"]:
        sub = g.dropna(subset=[col]).copy()
        sub["q"] = sub.groupby("agit")[col].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))
        out[f"{col} quintile x agit"] = summ(sub[sub.agit != "unknown"], ["agit", "q"])
    out["weekday"] = summ(g, "wd")
    # book daily by regime
    drows = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = data["bars"][coin][w]
            reg = b[["regime_trend", "regime_agitation"]].reset_index(drop=True)
            d = d.reset_index(drop=True).copy()
            if len(d) == len(reg):
                d["trend"] = reg["regime_trend"].shift(1).values
                d["agit"] = reg["regime_agitation"].shift(1).values
                d["pos"] = b["postRebalance_current_allocation"].shift(1).values
                d["coin"] = coin
                drows.append(d)
    if drows:
        D = pd.concat(drows).dropna(subset=["book_return"])
        D = D[D["pos"].abs() > 0]
        t = D.groupby(["trend", "agit"])["book_return"].agg(["count", "mean", "std"])
        t["t"] = t["mean"] / (t["std"] / np.sqrt(t["count"]))
        out["book daily in position by regime"] = t.round(5)
        t2 = D.groupby("coin")["book_return"].agg(["count", "mean"])
        out["book in pos by coin"] = t2.round(5)
    return out
