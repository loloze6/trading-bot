def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [k for k in range(1, 12) if f"other_close_{k}" in b.columns]
            r3 = c / c.shift(3) - 1
            r1 = c / c.shift(1) - 1
            O = pd.concat([b[f"other_close_{k}"].astype(float) for k in oc], axis=1)
            O3 = O / O.shift(3) - 1
            share = (O3 > 0).astype(float).where(O3.notna()).mean(axis=1)
            nv = O3.notna().sum(axis=1)
            ors = O3.mean(axis=1)
            f5 = c.shift(-5) / c - 1
            vol = np.log(c).diff().rolling(30).std()
            volrank = vol.rolling(120, min_periods=40).rank(pct=True)
            for i in range(0, len(b), 5):
                ts = pd.Timestamp(b["timestamp"].iloc[i])
                rows.append(dict(coin=coin, w=w, day=ts.normalize(), wd=ts.weekday(), yr=ts.year,
                                 r3=r3.iloc[i], r1=r1.iloc[i], share=share.iloc[i], nv=nv.iloc[i], ors=ors.iloc[i],
                                 f5=f5.iloc[i], vol=vol.iloc[i], vr=volrank.iloc[i],
                                 trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i]))
    d = pd.DataFrame(rows).dropna(subset=["r3", "share", "f5", "vol"])
    d = d[d.nv >= 2]
    d["u5"] = d.f5 - d.coin.map(d.groupby("coin").f5.mean())
    d["sig"] = np.sign(d.r3)
    d["u5s"] = d.u5 * d.sig
    d["broad"] = np.where(d.sig > 0, d.share, 1 - d.share)
    d["rz3"] = d.r3 / (d.vol * np.sqrt(3))
    def ct(g, col):
        s = g.groupby("day")[col].sum() - g.groupby("day")[col].count() * g[col].mean()
        G = len(s)
        if G < 3: return pd.Series(dict(n=len(g), days=G, mean=g[col].mean(), t=np.nan))
        se = np.sqrt((s ** 2).sum() * G / (G - 1)) / len(g)
        return pd.Series(dict(n=len(g), days=G, mean=g[col].mean(), t=g[col].mean() / se))
    out = {}
    br = d[d.broad > 0.75]
    out["broad moves: trend x sign, u5s"] = br.groupby(["trend", "sig"]).apply(ct, col="u5s")
    out["broad moves: agit x sign, u5s"] = br.groupby(["agit", "sig"]).apply(ct, col="u5s")
    out["broad moves: year, u5s"] = br.groupby("yr").apply(ct, col="u5s")
    out["broad moves rising: year"] = br[br.trend == "rising"].groupby("yr").apply(ct, col="u5s")
    # graded: in rising, broad moves split by own strength tercile
    brr = br[br.trend == "rising"].copy()
    brr["q"] = pd.qcut(brr.rz3.abs(), 3, labels=["low", "mid", "high"])
    out["rising broad: own strength tercile"] = brr.groupby("q").apply(ct, col="u5s")
    # after large own moves by vol level (signed continuation)
    lg = d[d.rz3.abs() > 1.5].copy()
    lg["vq"] = pd.cut(lg.vr, [0, 0.33, 0.67, 1.0])
    out["large 3d moves: vol rank tercile x sign"] = lg.groupby(["vq", "sig"]).apply(ct, col="u5s")
    out["weekday: u5 unsigned"] = d.groupby("wd").apply(ct, col="u5")
    # market-wide 3d move (ors) quintile within trend, unsigned u5
    d["oq"] = d.groupby("trend").ors.transform(lambda x: pd.qcut(x, 4, labels=False))
    out["trend x market 3d quartile: u5"] = d.groupby(["trend", "oq"]).apply(ct, col="u5")
    # book: biggest days
    days = []
    for coin, wins in data["days"].items():
        for w, dd in wins.items():
            days.append(dd.assign(coin=coin))
    D = pd.concat(days).dropna(subset=["book_return"])
    D = D[D.book_return != 0]
    out["book active coin-days: n, mean, share up"] = pd.Series(dict(n=len(D), mean=D.book_return.mean(), up=(D.book_return > 0).mean(), coin_mean=D.coin_return.mean()))
    return out
