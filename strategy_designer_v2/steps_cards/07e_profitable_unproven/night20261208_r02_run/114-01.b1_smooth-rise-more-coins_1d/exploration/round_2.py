def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    bars = data["bars"]; days = data["days"]
    rows = []
    for c in days:
        for w, d in days[c].items():
            b = bars[c][w].copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            last = b.groupby("day").last()
            dd = d.copy(); dd["day"] = pd.to_datetime(dd["day"]); dd = dd.set_index("day")
            dd["trend"] = last["regime_trend"].reindex(dd.index)
            dd["agit"] = last["regime_agitation"].reindex(dd.index)
            dd["fc"] = last["forecast"].reindex(dd.index)
            dd["alloc"] = last["postRebalance_current_allocation"].reindex(dd.index)
            cl = dd["close"]
            for p in (7, 14, 28):
                dd[f"ret{p}"] = cl / cl.shift(p) - 1
                dd[f"er{p}"] = (cl - cl.shift(p)) / cl.diff().abs().rolling(p).sum()  # signed efficiency
            for h in (3, 5, 7, 14):
                dd[f"fwd{h}"] = cl.shift(-h) / cl - 1
            dd["pos"] = np.arange(len(dd)); dd["coin"] = c; dd["win"] = w
            rows.append(dd.reset_index())
    df = pd.concat(rows, ignore_index=True)
    df["year"] = df["day"].dt.year
    df["reg"] = df["trend"].astype(str) + " " + df["agit"].astype(str)

    def clt(g, x, y):
        g = g.dropna(subset=[x, y])
        if len(g) < 20: return np.nan, len(g)
        X = np.column_stack([np.ones(len(g)), g[x].values]); Y = g[y].values
        beta = np.linalg.lstsq(X, Y, rcond=None)[0]; e = Y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        meat = np.zeros((2, 2))
        for _, idx in g.groupby("day").indices.items():
            s = (X[idx] * e[idx, None]).sum(0); meat += np.outer(s, s)
        V = XtXi @ meat @ XtXi
        return beta[1] / np.sqrt(V[1, 1]), len(g)

    res = []
    for h in (3, 5, 7, 14):
        g = df[df["pos"] % h == 0].copy()
        g["ex"] = g[f"fwd{h}"] - g.groupby("coin")[f"fwd{h}"].transform("mean")
        for x in ("ret7", "ret14", "ret28", "er7", "er14", "er28", "fc"):
            t, n = clt(g, x, "ex")
            res.append({"h": h, "x": x, "t all": t, "n": n,
                        "t up": clt(g[g["ret28"] > 0], x, "ex")[0],
                        "t down": clt(g[g["ret28"] <= 0], x, "ex")[0]})
    out["clustered t of excess on predictors"] = pd.DataFrame(res).round(2)

    # short-horizon fc>0 vs 0 by regime and year at h=5
    h = 5
    g = df[df["pos"] % h == 0].dropna(subset=[f"fwd{h}", "fc"]).copy()
    g["ex"] = g[f"fwd{h}"] - g.groupby("coin")[f"fwd{h}"].transform("mean")
    g["on"] = g["fc"] > 0
    out["h5 ex % by regime, on vs off"] = (g.pivot_table(index="reg", columns="on", values="ex", aggfunc="mean") * 100).round(2)
    out["h5 ex % by year, on vs off"] = (g.pivot_table(index="year", columns="on", values="ex", aggfunc="mean") * 100).round(2)

    # smooth falls: signed er28 quintiles on 7- and 14-day grid
    for h in (7, 14):
        g = df[df["pos"] % h == 0].dropna(subset=[f"fwd{h}", "er28"]).copy()
        g["ex"] = g[f"fwd{h}"] - g.groupby("coin")[f"fwd{h}"].transform("mean")
        g["q"] = pd.qcut(g["er28"], 5, labels=False)
        out[f"h{h} ex % by signed er28 quintile"] = g.groupby("q")["ex"].agg(
            mean=lambda x: x.mean() * 100, n="size", t=lambda x: x.mean() / x.std() * np.sqrt(len(x))).round(2)

    # daily book timing by regime: contribution vs drift
    mu = df.groupby("coin")["coin_return"].mean()
    df["alloc_prev"] = df.groupby(["coin", "win"])["alloc"].shift(1)
    df["timing"] = df["alloc_prev"] * (df["coin_return"] - df["coin"].map(mu))
    df["reg_prev"] = df.groupby(["coin", "win"])["reg"].shift(1)
    out["timing bps per coin-day by regime"] = df.groupby("reg_prev")["timing"].agg(
        mean=lambda x: x.mean() * 1e4, n="size", t=lambda x: x.mean() / x.std() * np.sqrt(x.count())).round(2)
    return out
