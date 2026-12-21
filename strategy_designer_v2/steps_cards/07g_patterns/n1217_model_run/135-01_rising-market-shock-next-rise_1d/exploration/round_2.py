def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            s = r.rolling(20, min_periods=15).std().shift(1)
            ts = pd.to_datetime(b["timestamp"])
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "z": (r / s).values, "trend": b["regime_trend"].values,
                "agit": b["regime_agitation"].values,
                "day": ts.dt.floor("D").values, "yr": ts.dt.year.values,
                "f1": (c.shift(-1) / c - 1).values, "f2": (c.shift(-2) / c - 1).values,
                "f3": (c.shift(-3) / c - 1).values,
                "r5": (c / c.shift(5) - 1).values, "r20": (c / c.shift(20) - 1).values,
                "rng": ((b["close"] - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)).astype(float).values,
            })
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    for h in (1, 2, 3):
        D[f"x{h}"] = D[f"f{h}"] - D["coin"].map(D.groupby("coin")[f"f{h}"].mean())
    D = D.dropna(subset=["z"])
    D["dn"] = (-D["z"]).clip(lower=0)
    D["up"] = D["z"].clip(lower=0)
    out = {}

    def clus_slope(g, xcol, ycol):
        g = g.dropna(subset=[xcol, ycol])
        if len(g) < 40:
            return dict(n=len(g), slope_bps=np.nan, t_ols=np.nan, t_day=np.nan)
        res = stats.linregress(g[xcol], g[ycol])
        xc = g[xcol] - g[xcol].mean()
        e = g[ycol] - res.intercept - res.slope * g[xcol]
        sc = (xc * e).groupby(g["day"]).sum()
        se = np.sqrt((sc ** 2).sum()) / (xc ** 2).sum()
        return dict(n=len(g), days=g["day"].nunique(), slope_bps=res.slope * 1e4,
                    t_ols=res.slope / res.stderr, t_day=res.slope / se)

    rs = []
    for tr in ["rising", "falling", "choppy"]:
        for ag in ["all", "agitated", "calm"]:
            g = D[D["trend"] == tr]
            if ag != "all":
                g = g[g["agit"] == ag]
            for xc in ["dn", "up"]:
                for h in (1, 2, 3):
                    gg = g[g["pos"] % h == 0]
                    rs.append(dict(trend=tr, agit=ag, x=xc, h=h, **clus_slope(gg, xc, f"x{h}")))
    out["slopes of excess return on down/up shock size"] = pd.DataFrame(rs).round(2)

    # choppy down shock by year / window group
    C = D[(D["trend"] == "choppy") & (D["z"] < -1)]
    out["choppy z<-1 next day by year"] = C.groupby("yr")["x1"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"] * 1e4).round(1)
    out["choppy z<-1 next day by coin"] = C.groupby("coin")["x1"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"] * 1e4).round(1)
    # choppy down shock: close position in the day's range
    C2 = C.assign(rq=pd.cut(C["rng"], [-0.01, 0.33, 0.66, 1.01]))
    out["choppy z<-1 by close in range"] = C2.groupby("rq", observed=True)["x1"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"] * 1e4).round(1)
    # rising: down shocks by year, by coin
    R = D[(D["trend"] == "rising") & (D["z"].abs() > 1.5)].assign(sg=lambda x: np.sign(x["z"]))
    out["rising |z|>1.5 by year and sign"] = R.groupby(["yr", "sg"])["x1"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"] * 1e4).round(1)
    # book: days before largest gains/losses
    bk = []
    for coin, wins in data["days"].items():
        for w, dd in wins.items():
            dd = dd.copy(); dd["coin"] = coin
            bk.append(dd)
    B = pd.concat(bk, ignore_index=True).dropna(subset=["book_return"])
    q = B["book_return"].quantile([0.02, 0.98])
    out["book extreme days: count, mean coin ret"] = pd.DataFrame({
        "worst2%": [ (B["book_return"] <= q.iloc[0]).sum(), B.loc[B["book_return"] <= q.iloc[0], "coin_return"].mean() * 1e4],
        "best2%": [ (B["book_return"] >= q.iloc[1]).sum(), B.loc[B["book_return"] >= q.iloc[1], "coin_return"].mean() * 1e4]},
        index=["n", "coin_ret_bps"]).round(1)
    return out
