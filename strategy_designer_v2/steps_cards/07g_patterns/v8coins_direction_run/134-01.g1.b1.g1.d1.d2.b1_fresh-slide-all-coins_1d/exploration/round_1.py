def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = 20
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            vol = r1.rolling(20).std()
            z1 = r1 / vol
            z1_lag2 = z1.shift(2)
            slide = (c / c.shift(2) - 1) / vol          # 2-day move after the fall day, in usual moves
            r5 = c / c.shift(5) - 1
            r20p = c / c.shift(20) - 1
            r60p = c / c.shift(60) - 1
            fwd = c.shift(-H) / c - 1
            fwd5 = c.shift(-5) / c - 1
            n = len(b)
            for i in range(0, n, H):
                rows.append(dict(coin=coin, w=w, i=i, trend=b.loc[i, "regime_trend"], agit=b.loc[i, "regime_agitation"],
                                 z1=z1.iloc[i], z1l2=z1_lag2.iloc[i], slide=slide.iloc[i], r5=r5.iloc[i], r20p=r20p.iloc[i],
                                 r60p=r60p.iloc[i], vol=vol.iloc[i], fwd=fwd.iloc[i], wd=pd.Timestamp(b.loc[i, "timestamp"]).weekday(),
                                 year=pd.Timestamp(b.loc[i, "timestamp"]).year, alloc=b.loc[i, "postRebalance_current_allocation"]))
    df = pd.DataFrame(rows).dropna(subset=["fwd"])
    drift = df.groupby("coin")["fwd"].mean()
    df["ex"] = df["fwd"] - df["coin"].map(drift)
    df["reg"] = df["trend"].astype(str) + " " + df["agit"].astype(str)
    out = {}
    def summ(g):
        x = g["ex"].dropna()
        return pd.Series({"n": len(x), "mean_ex": x.mean(), "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})
    out["by regime (20d excess, grid)"] = df.groupby("reg").apply(summ)
    # graded relations inside each regime: correlation of predictors with excess
    res = []
    for reg, g in df.groupby("reg"):
        for col in ["z1", "slide", "r5", "r20p", "r60p", "vol"]:
            gg = g[[col, "ex"]].dropna()
            if len(gg) > 15:
                rho, p = stats.spearmanr(gg[col], gg["ex"])
                res.append(dict(reg=reg, var=col, n=len(gg), rho=rho, p=p))
    out["spearman predictor vs 20d excess by regime"] = pd.DataFrame(res).set_index(["reg", "var"])
    # all regimes: quintiles of r20p and slide
    for col in ["r20p", "r60p", "slide", "vol"]:
        q = pd.qcut(df[col], 5, duplicates="drop")
        out[f"quintile {col}"] = df.groupby(q).apply(summ)
    out["by weekday"] = df.groupby("wd").apply(summ)
    out["by year"] = df.groupby("year").apply(summ)
    # book: daily returns, largest gains/losses context
    drows = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = data["bars"][coin][w].reset_index(drop=True)
            d = d.reset_index(drop=True)
            d["held"] = b["postRebalance_current_allocation"].shift(1).values[:len(d)] if len(b) == len(d) else np.nan
            d["trend"] = b["regime_trend"].values[:len(d)] if len(b) == len(d) else None
            d["agit"] = b["regime_agitation"].values[:len(d)] if len(b) == len(d) else None
            d["coin"] = coin
            drows.append(d)
    dd = pd.concat(drows)
    act = dd[dd["held"].fillna(0) != 0]
    out["book days in position"] = pd.Series({"n": len(act), "mean_book_ret": act["book_return"].mean(), "mean_coin_ret": act["coin_return"].mean(),
                                              "share_coin_down": (act["coin_return"] < 0).mean()})
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            t = t.copy(); t["coin"] = coin; tr.append(t)
    if tr:
        T = pd.concat(tr)
        out["trades by coin"] = T.groupby("coin")["net_profit_loss_percent"].agg(["count", "mean", "median"])
    return out
