import numpy as np
import pandas as pd

def explore(data):
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            fr = b["funding_rate"].astype(float)
            m60 = fr.rolling(60, min_periods=20).mean()
            s60 = fr.rolling(60, min_periods=20).std()
            z = (fr - m60) / s60
            r1 = c.pct_change()
            ret5p = c / c.shift(5) - 1
            hi20 = c.rolling(20, min_periods=10).max()
            near = c / hi20 - 1
            fwd = c.shift(-H) / c - 1
            fwd1 = c.shift(-1) / c - 1
            ts = pd.to_datetime(b["timestamp"])
            for i in range(0, len(b) - H, H):
                rows.append(dict(coin=coin, win=w, day=ts.iloc[i].floor("D"), z=z.iloc[i],
                                 ret5p=ret5p.iloc[i], near=near.iloc[i], fwd=fwd.iloc[i],
                                 r1=r1.iloc[i], trend=b["regime_trend"].iloc[i],
                                 agit=b["regime_agitation"].iloc[i]))
    g = pd.DataFrame(rows).dropna(subset=["fwd"])
    g["ex"] = g["fwd"] - g.groupby("coin")["fwd"].transform("mean")

    def slope_t(df, x):
        d = df.dropna(subset=[x, "ex"])
        if len(d) < 20:
            return dict(n=len(d), days=d["day"].nunique(), slope=np.nan, t=np.nan)
        xc = d[x] - d[x].mean()
        b1 = (xc * d["ex"]).sum() / (xc ** 2).sum()
        a = d["ex"].mean() - b1 * d[x].mean()
        e = d["ex"] - a - b1 * d[x]
        s = (xc * e).groupby(d["day"]).sum()
        G = len(s)
        se = np.sqrt((s ** 2).sum() * G / (G - 1)) / (xc ** 2).sum()
        return dict(n=len(d), days=G, slope=b1, t=b1 / se)

    res = {}
    out = []
    out.append(dict(k="all z", **slope_t(g, "z")))
    out.append(dict(k="all z>0 part", **slope_t(g.assign(zp=g["z"].clip(lower=0)), "zp")))
    out.append(dict(k="all z<0 part", **slope_t(g.assign(zn=(-g["z"]).clip(lower=0)), "zn")))
    for tr in ["rising", "falling", "choppy"]:
        s = g[g["trend"] == tr]
        out.append(dict(k=tr + " z", **slope_t(s, "z")))
        out.append(dict(k=tr + " z>0 part", **slope_t(s.assign(zp=s["z"].clip(lower=0)), "zp")))
    up = g[g["ret5p"] > 0]
    out.append(dict(k="past up z", **slope_t(up, "z")))
    dn = g[g["ret5p"] <= 0]
    out.append(dict(k="past down z", **slope_t(dn, "z")))
    g["zxr"] = g["z"] * g["ret5p"]
    out.append(dict(k="z x past5", **slope_t(g, "zxr")))
    out.append(dict(k="near 20d high", **slope_t(g, "near")))
    out.append(dict(k="past5 ret", **slope_t(g, "ret5p")))
    res["graded slopes"] = pd.DataFrame(out)
    # book: largest gain / loss days
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.reset_index(drop=True).copy()
            d["coin"] = coin
            d["prev_cr"] = d["coin_return"].shift(1)
            dd.append(d)
    D = pd.concat(dd).dropna(subset=["book_return"])
    D["bq"] = pd.qcut(D["book_return"].rank(method="first"), 10, labels=False)
    res["book deciles"] = D.groupby("bq").agg(n=("book_return", "size"), book=("book_return", "mean"),
                                              coin=("coin_return", "mean"), prev_coin=("prev_cr", "mean"))
    res["book corr with coin"] = float(D[["book_return", "coin_return"]].corr().iloc[0, 1])
    return res
