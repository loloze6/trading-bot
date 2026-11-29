def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    drift = {}; sd = {}
    for coin, wins in data["bars"].items():
        rets = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - H, H)
            rets += list(c[idx + H] / c[idx] - 1)
        drift[coin] = np.mean(rets); sd[coin] = np.std(rets)
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; v = b["volume"]
            low30 = c.rolling(30, min_periods=30).min()
            high30 = c.rolling(30, min_periods=30).max()
            dist = (c / low30 - 1) * 100
            disth = (1 - c / high30) * 100
            ret30 = (c / c.shift(30) - 1) * 100
            ret60 = (c / c.shift(60) - 1) * 100
            ret1 = c.pct_change() * 100
            volr = np.log(v / v.shift(1).rolling(30, min_periods=30).mean())
            volr5 = np.log(v.rolling(5).mean() / v.shift(5).rolling(30, min_periods=30).mean())
            vol20 = c.pct_change().rolling(20, min_periods=20).std()
            fwd = c.shift(-H) / c - 1
            fwd1 = c.shift(-1) / c - 1
            ts = pd.to_datetime(b["timestamp"])
            for i in range(len(b) - H):
                rows.append(dict(coin=coin, w=w, i=i, off=i % H, day=ts.iloc[i].normalize(),
                    yr=ts.iloc[i].year, wd=ts.iloc[i].dayofweek,
                    dist=dist.iloc[i], disth=disth.iloc[i], ret30=ret30.iloc[i], ret60=ret60.iloc[i],
                    ret1=ret1.iloc[i], volr=volr.iloc[i], volr5=volr5.iloc[i],
                    z1=ret1.iloc[i] / 100 / vol20.iloc[i] if vol20.iloc[i] > 0 else np.nan,
                    ex=fwd.iloc[i] - drift[coin], z=(fwd.iloc[i] - drift[coin]) / sd[coin],
                    ex1=fwd1.iloc[i] - drift[coin] / H))
    A = pd.DataFrame(rows).dropna(subset=["ex", "volr"])
    def summ(g, col="ex"):
        g = g.dropna(subset=[col]); n = len(g)
        if n < 5: return pd.Series(dict(n=n))
        dd = g.groupby("day")[col].sum()
        return pd.Series(dict(n=n, days=g.day.nunique(), mean=g[col].mean(),
            t_day=g[col].mean() / (np.sqrt((dd ** 2).sum()) / n), strength=g["z"].mean()))
    out = {}
    # volume ratio effect on each grid offset (robustness)
    res = []
    for off in range(H):
        g = A[A.off == off]
        q = pd.qcut(g.volr, 5, labels=False)
        lo = summ(g[q == 0]); hi = summ(g[q == 4])
        rho = stats.spearmanr(g.volr, g.ex).correlation
        res.append(dict(off=off, n=len(g), rho=rho, lo_mean=lo["mean"], lo_t=lo["t_day"], hi_mean=hi["mean"], hi_t=hi["t_day"]))
    out["volr_by_offset"] = pd.DataFrame(res)
    G = A[A.off == 0].copy()
    G["vq"] = pd.qcut(G.volr, 5, labels=False)
    # by year: spearman and low quintile
    out["volr_by_year"] = G.groupby("yr").apply(lambda g: pd.Series(dict(n=len(g),
        rho=stats.spearmanr(g.volr, g.ex).correlation, low_q_mean=g[g.vq == 0].ex.mean(), high_q_mean=g[g.vq == 4].ex.mean())))
    # control for day's return sign
    G["dir"] = np.where(G.ret1 > 0, "up_day", "down_day")
    out["volr_q_by_daydir"] = G.groupby(["dir", "vq"]).apply(summ)
    # by trend (60d)
    G["trend"] = pd.cut(G.ret60, [-1e9, -10, 10, 1e9], labels=["falling", "choppy", "rising"])
    out["volr_q_by_trend"] = G.dropna(subset=["trend"]).groupby(["trend", "vq"], observed=True).apply(summ)
    # 5-day volume ratio
    G2 = G.dropna(subset=["volr5"])
    out["volr5_q"] = G2.assign(q=pd.qcut(G2.volr5, 5, labels=False)).groupby("q").apply(summ)
    # next-day return by volr quintile (1-bar horizon, every bar, non overlapping)
    A["vq"] = A.groupby("off")["volr"].transform(lambda x: pd.qcut(x, 5, labels=False))
    out["volr_q_next1day_allbars"] = A.groupby("vq").apply(lambda g: summ(g, "ex1"))
    # by coin spearman
    out["volr_rho_by_coin"] = G.groupby("coin").apply(lambda g: pd.Series(dict(n=len(g), rho=stats.spearmanr(g.volr, g.ex).correlation)))
    # near the 30-day high vs volume
    G["hq"] = pd.cut(G.disth, [-1, 2, 10, 25, 1000])
    out["dist_high"] = G.dropna(subset=["hq"]).groupby("hq", observed=True).apply(summ)
    return out
