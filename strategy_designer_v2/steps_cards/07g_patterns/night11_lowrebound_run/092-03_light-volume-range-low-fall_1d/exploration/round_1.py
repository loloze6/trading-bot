def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    drift = {}
    sd = {}
    for coin, wins in data["bars"].items():
        rets = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - H, H)
            rets += list(c[idx + H] / c[idx] - 1)
        drift[coin] = np.mean(rets) if rets else 0.0
        sd[coin] = np.std(rets) if rets else np.nan
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; v = b["volume"]
            low30 = c.rolling(30, min_periods=30).min()
            dist = (c / low30 - 1) * 100
            ret30 = (c / c.shift(30) - 1) * 100
            ret60 = (c / c.shift(60) - 1) * 100
            ret1 = c.pct_change() * 100
            ret3 = (c / c.shift(3) - 1) * 100
            volr = np.log(v / v.shift(1).rolling(30, min_periods=30).mean())
            vol20 = c.pct_change().rolling(20, min_periods=20).std()
            rng = (b["high"] - b["low"]) / c
            clpos = (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            fwd = c.shift(-H) / c - 1
            fwd1 = c.shift(-1) / c - 1
            ts = pd.to_datetime(b["timestamp"])
            for i in range(0, len(b) - H, H):
                rows.append(dict(coin=coin, w=w, i=i, day=ts.iloc[i].normalize(),
                    wd=ts.iloc[i].dayofweek, yr=ts.iloc[i].year,
                    dist=dist.iloc[i], ret30=ret30.iloc[i], ret60=ret60.iloc[i],
                    ret1=ret1.iloc[i], ret3=ret3.iloc[i], volr=volr.iloc[i],
                    vol20=vol20.iloc[i], rng=rng.iloc[i], clpos=clpos.iloc[i],
                    fwd=fwd.iloc[i], ex=fwd.iloc[i] - drift[coin],
                    z=(fwd.iloc[i] - drift[coin]) / sd[coin],
                    fc=b["forecast"].iloc[i]))
    df = pd.DataFrame(rows)
    def summ(g):
        x = g["ex"].dropna()
        n = len(x)
        if n < 3:
            return pd.Series(dict(n=n))
        dd = g.dropna(subset=["ex"]).groupby("day")["ex"].sum()
        tcl = x.mean() / (np.sqrt((dd ** 2).sum()) / n) if n > 1 else np.nan
        return pd.Series(dict(n=n, mean_ex=x.mean(), t=x.mean() / (x.std() / np.sqrt(n)), t_day=tcl, strength=g["z"].mean()))
    out = {}
    near = df[df.dist <= 2]
    near = near.assign(r30b=pd.cut(near.ret30, [-100, -25, -10, -5, 0, 5, 10, 1000]))
    out["near_low_by_ret30"] = near.groupby("r30b", observed=True).apply(summ)
    flat = near[(near.ret30 > -10) & (near.ret30 < 10)]
    flat = flat.assign(vq=pd.qcut(flat.volr, 3, labels=["light", "mid", "heavy"]))
    out["flat_low_by_vol"] = flat.groupby("vq", observed=True).apply(summ)
    out["flat_low_by_ret60"] = flat.assign(t60=pd.cut(flat.ret60, [-1000, -10, 10, 1000])).groupby("t60", observed=True).apply(summ)
    out["flat_low_by_ret1"] = flat.assign(q=pd.qcut(flat.ret1, 3)).groupby("q", observed=True).apply(summ)
    # all bars: after large 1d moves (scaled by vol)
    df["z1"] = df.ret1 / 100 / df.vol20
    out["all_by_z1"] = df.assign(q=pd.cut(df.z1, [-100, -2, -1, 0, 1, 2, 100])).groupby("q", observed=True).apply(summ)
    out["all_by_ret30"] = df.assign(q=pd.cut(df.ret30, [-1000, -25, -10, 0, 10, 25, 1000])).groupby("q", observed=True).apply(summ)
    out["all_by_dist_low"] = df.assign(q=pd.cut(df.dist, [-1, 2, 10, 25, 50, 10000])).groupby("q", observed=True).apply(summ)
    out["all_by_volq"] = df.assign(q=pd.qcut(df.vol20, 4)).groupby("q", observed=True).apply(summ)
    out["all_by_volr"] = df.assign(q=pd.qcut(df.volr, 5)).groupby("q", observed=True).apply(summ)
    out["all_by_clpos"] = df.assign(q=pd.qcut(df.clpos, 4)).groupby("q", observed=True).apply(summ)
    out["all_by_ret60"] = df.assign(q=pd.cut(df.ret60, [-1000, -30, -10, 10, 30, 1000])).groupby("q", observed=True).apply(summ)
    # book daily
    dl = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            dd = d.copy(); dd["coin"] = coin; dd["w"] = w
            dl.append(dd)
    D = pd.concat(dl)
    D["day"] = pd.to_datetime(D["day"])
    bk = D.groupby(["w", "day"])[["book_return", "coin_return"]].mean().reset_index()
    out["book_by_window"] = bk.groupby("w").agg(days=("book_return", "size"), book_mean=("book_return", "mean"), coin_mean=("coin_return", "mean"))
    bk["wd"] = bk.day.dt.dayofweek
    out["coin_by_weekday"] = bk.groupby("wd")["coin_return"].agg(["count", "mean", lambda x: x.mean() / (x.std() / np.sqrt(len(x)))])
    return out
