def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            rng = (h - l).rolling(30).mean()
            chg = c.diff()
            sf = (-chg).clip(lower=0) / rng
            s3 = (-(c - c.shift(3))).clip(lower=0) / rng
            inreg = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            year = pd.to_datetime(b["timestamp"]).dt.year
            alloc = b["postRebalance_current_allocation"].astype(float)
            n = len(b)
            for H in [1, 2, 3, 5]:
                fwd = c.shift(-H) / c - 1
                for i in range(0, n, H):
                    if i + H >= n: continue
                    rows.append(dict(coin=coin, w=w, H=H, year=year[i], inreg=bool(inreg[i]),
                                     sf=sf[i], s3=s3[i], fwd=fwd[i], fc=b["forecast"][i],
                                     alloc=alloc[i], day=str(b["timestamp"][i])[:10]))
    df = pd.DataFrame(rows)
    drift = df.groupby(["coin", "H"])["fwd"].mean().rename("drift")
    df = df.join(drift, on=["coin", "H"])
    df["ex"] = df["fwd"] - df["drift"]

    def cl_t(g, x, y):
        g = g.dropna(subset=[x, y])
        if len(g) < 10: return (np.nan, np.nan, len(g))
        X = g[x].values; Y = g[y].values
        xm = X - X.mean(); b1 = (xm * (Y - Y.mean())).sum() / (xm ** 2).sum()
        res = Y - Y.mean() - b1 * xm
        s = pd.Series(xm * res).groupby(g["day"].values).sum()
        se = np.sqrt((s ** 2).sum()) / (xm ** 2).sum()
        return (b1, b1 / se, len(g))

    r = df[df.inreg].copy()
    res = []
    for H in [1, 2, 3, 5]:
        g = r[r.H == H]
        for x in ["sf", "s3", "fc"]:
            b1, t, nn = cl_t(g, x, "ex")
            rho = stats.spearmanr(g.dropna(subset=[x, "ex"])[x], g.dropna(subset=[x, "ex"])["ex"]).correlation
            res.append(dict(H=H, x=x, slope=b1, t_cl=t, n=nn, spearman=rho))
    out["inreg day-clustered slope t and spearman"] = pd.DataFrame(res)
    # excluding top 2% |ex| outliers
    res = []
    for H in [1, 2, 3]:
        g = r[r.H == H].dropna(subset=["sf", "ex"])
        q = g["ex"].abs().quantile(0.95)
        b1, t, nn = cl_t(g[g.ex.abs() <= q], "sf", "ex")
        res.append(dict(H=H, slope=b1, t_cl=t, n=nn))
    out["inreg sf slope, top5pct |ex| removed"] = pd.DataFrame(res)
    # per coin H=1 and H=3
    res = []
    for H in [1, 2, 3]:
        for coin, g in r[r.H == H].groupby("coin"):
            b1, t, nn = cl_t(g, "sf", "ex")
            res.append(dict(H=H, coin=coin, slope=b1, t_cl=t, n=nn))
    out["inreg sf slope per coin"] = pd.DataFrame(res).pivot(index="coin", columns="H", values="t_cl")
    # per year
    res = []
    for H in [1, 3]:
        for y, g in r[r.H == H].groupby("year"):
            b1, t, nn = cl_t(g, "sf", "ex")
            res.append(dict(H=H, year=y, slope=b1, t_cl=t, n=nn))
    out["inreg sf slope per year"] = pd.DataFrame(res)
    # outside regime slope for contrast
    o = df[~df.inreg]
    res = []
    for H in [1, 2, 3, 5]:
        b1, t, nn = cl_t(o[o.H == H], "sf", "ex")
        res.append(dict(H=H, slope=b1, t_cl=t, n=nn))
    out["outside sf slope"] = pd.DataFrame(res)
    # in-regime mean ex: down days vs up days, H 1..5
    r2 = r.dropna(subset=["sf"]).assign(down=lambda d: d.sf > 0)
    out["inreg mean ex down vs up"] = r2.groupby(["H", "down"])["ex"].agg(["size", "mean"]).unstack()
    # the book's own daily return in-regime vs holding, by year
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = data["bars"][coin][w]
            reg = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            d = d.copy(); d["inreg_prev"] = pd.Series(reg).shift(1).values[:len(d)] if len(reg) == len(d) else np.nan
            d["year"] = pd.to_datetime(d["day"]).dt.year
            d["coin"] = coin
            dd.append(d)
    D = pd.concat(dd)
    D = D[D.inreg_prev == True]
    out["inreg days book vs coin by year"] = D.groupby("year")[["book_return", "coin_return"]].agg(["size", "mean"])
    return out
