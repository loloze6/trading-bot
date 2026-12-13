def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [3, 7]
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = (np.mean(rs), np.std(rs))
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; v = b["volume"]
            lr = np.log(c).diff()
            r1 = c / c.shift(1) - 1
            r3 = c / c.shift(3) - 1
            r20 = c / c.shift(20) - 1
            vol20 = lr.rolling(20).std()
            vol5 = lr.rolling(5).std()
            volratio = vol5 / vol20
            ma50 = c.rolling(50).mean()
            gap50 = c / ma50 - 1
            hi20 = c.rolling(20).max()
            fromhi = c / hi20 - 1
            lo20 = c.rolling(20).min()
            fromlo = c / lo20 - 1
            vrel = v / v.rolling(20).mean()
            inreg = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            age = inreg.groupby((~inreg).cumsum()).cumsum()
            for h in H:
                for i in range(0, len(b) - h, h):
                    if not inreg.iloc[i]:
                        continue
                    ret = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, ret=ret, unus=ret - drift[(coin, h)][0],
                                     r1=r1.iloc[i], r3=r3.iloc[i], r20=r20.iloc[i], vol20=vol20.iloc[i],
                                     volratio=volratio.iloc[i], gap50=gap50.iloc[i], fromhi=fromhi.iloc[i],
                                     fromlo=fromlo.iloc[i], vrel=vrel.iloc[i], age=age.iloc[i]))
    df = pd.DataFrame(rows)
    out = {}
    feats = ["r1", "r3", "r20", "vol20", "volratio", "gap50", "fromhi", "fromlo", "vrel", "age"]
    cr = []
    for h in H:
        g = df[df.h == h]
        for f in feats:
            x = g.dropna(subset=[f])
            rho, p = stats.spearmanr(x[f], x.unus)
            cr.append(dict(h=h, feat=f, n=len(x), rho=rho, p=p))
    out["spearman_feat_unus"] = pd.DataFrame(cr).set_index(["h", "feat"])
    def summ(g):
        return pd.Series(dict(n=len(g), mean_unus=g.unus.mean(),
                              t=g.unus.mean() / (g.unus.std() / np.sqrt(len(g))) if len(g) > 2 else np.nan,
                              share_down=(g.ret < 0).mean()))
    for f in ["r1", "r20", "fromhi", "fromlo", "vrel", "age", "volratio"]:
        x = df.dropna(subset=[f]).copy()
        x["q"] = x.groupby("h")[f].transform(lambda s: pd.qcut(s, 3, labels=False, duplicates="drop"))
        out["terc_" + f] = x.groupby(["h", "q"]).apply(summ)
    out["share_down_all"] = df.groupby("h").apply(summ)
    return out
