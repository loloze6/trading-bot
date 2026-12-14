def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    hs = [2, 3, 5, 7, 10]
    drift = {}
    for coin, ws in bars.items():
        for h in hs:
            rs = []
            for w, df in ws.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
    rows = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            hi60 = c.rolling(60, min_periods=20).max()
            depth = c / hi60 - 1
            r10p = c / c.shift(10) - 1
            reg = (df["regime_trend"] == "choppy") & (df["regime_agitation"] == "agitated")
            n = len(df)
            for h in hs:
                for i in range(0, n - h, h):
                    if not reg.iloc[i] or np.isnan(depth.iloc[i]):
                        continue
                    fr = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, day=str(df["timestamp"].iloc[i])[:10],
                                     year=str(df["timestamp"].iloc[i])[:4],
                                     depth=depth.iloc[i], r10p=r10p.iloc[i], fr=fr,
                                     ex=fr - drift[(coin, h)]))
    d = pd.DataFrame(rows)
    out = {}
    def clslope(x, var):
        x = x.dropna(subset=[var])
        X = x[var].values; y = x.ex.values
        Xc = X - X.mean()
        b = (Xc * (y - y.mean())).sum() / (Xc ** 2).sum()
        a = y.mean() - b * X.mean()
        e = y - a - b * X
        sc = pd.Series(Xc * e).groupby(x.day.values).sum()
        G = len(sc)
        se = np.sqrt((sc ** 2).sum() * G / (G - 1)) / (Xc ** 2).sum()
        return b, b / se, G, len(x)
    res = []
    for h in hs:
        x = d[d.h == h]
        for var in ["depth", "r10p"]:
            b, t, G, n = clslope(x, var)
            q = pd.qcut(x[var], 3, labels=["deep/lo", "mid", "shallow/hi"])
            m = x.groupby(q).ex.mean() * 100
            res.append(dict(h=h, var=var, n=n, days=G, slope=b, t_cl=t,
                            lo=m.iloc[0], mid=m.iloc[1], hi=m.iloc[2],
                            mean_ex=100 * x.ex.mean(), mean_tot=100 * x.fr.mean()))
    out["grade"] = pd.DataFrame(res)
    x5 = d[d.h == 5].copy()
    x5["terc"] = pd.qcut(x5.depth, 3, labels=["deep", "mid", "shallow"])
    out["h5_year_terc_ex%"] = (x5.groupby(["year", "terc"]).ex.mean() * 100).unstack()
    out["h5_year_terc_n"] = x5.groupby(["year", "terc"]).ex.size().unstack()
    out["h5_coin_terc_ex%"] = (x5.groupby(["coin", "terc"]).ex.mean() * 100).unstack()
    out["h5_deep_short_side"] = pd.Series({
        "n_deep": int((x5.terc == "deep").sum()),
        "mean_minus_tot_deep%": -100 * x5[x5.terc == "deep"].fr.mean(),
        "share_down_deep": (x5[x5.terc == "deep"].fr < 0).mean(),
        "share_down_shallow": (x5[x5.terc == "shallow"].fr < 0).mean()})
    return out
