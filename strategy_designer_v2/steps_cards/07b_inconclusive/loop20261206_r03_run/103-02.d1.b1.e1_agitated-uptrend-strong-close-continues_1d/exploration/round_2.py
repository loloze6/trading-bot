def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    def build(H):
        rows = []
        for coin, wins in data["bars"].items():
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - H, H):
                    allr.append(c[i + H] / c[i] - 1)
            dr = np.mean(allr)
            usual = np.std(allr, ddof=1)
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                c = b["close"]
                r1 = c.pct_change()
                sd20 = r1.rolling(20, min_periods=20).std()
                z = r1 / sd20
                rng = (b["high"] - b["low"]) / c.shift(1)
                rngz = rng / rng.rolling(20, min_periods=20).mean().shift(1)
                ts = pd.to_datetime(b["timestamp"])
                for i in range(0, len(b) - H, H):
                    if b.loc[i, "regime_trend"] != "rising" or b.loc[i, "regime_agitation"] != "agitated":
                        continue
                    fwd = c.iloc[i + H] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, win=w, year=ts.iloc[i].year, day=ts.iloc[i].normalize(),
                                     z=z.iloc[i], rngz=rngz.iloc[i], f=b.loc[i, "forecast"],
                                     ex=fwd - dr, s=(fwd - dr) / usual))
        return pd.DataFrame(rows).dropna(subset=["z", "ex"])
    def cl_slope(g, x):
        g = g.dropna(subset=[x])
        if len(g) < 10: return pd.Series(dict(n=len(g), slope=np.nan, t=np.nan))
        X = g[x].values; Y = g["ex"].values
        xm = X - X.mean(); b1 = (xm * Y).sum() / (xm ** 2).sum()
        res = Y - Y.mean() - b1 * xm
        sc = pd.Series(xm * res).groupby(g["day"].values).sum()
        G = len(sc); se = np.sqrt((sc ** 2).sum() * G / (G - 1)) / (xm ** 2).sum()
        return pd.Series(dict(n=len(g), slope=b1, t=b1 / se))
    tab = []
    for H in [1, 2, 3, 5, 7, 10]:
        d = build(H)
        d["dn"] = (-d["z"]).clip(lower=0)
        d["absz"] = d["z"].abs()
        d["up"] = d["z"].clip(lower=0)
        for x in ["up", "dn", "absz", "rngz"]:
            s = cl_slope(d, x)
            tab.append(dict(H=H, x=x, n=s.n, slope=s.slope, t=s.t))
        if H == 3:
            d3 = d
    out["slopes by horizon (day-clustered t)"] = pd.DataFrame(tab)
    dd = d3[d3.z < 0]
    out["down-day dn slope by coin"] = dd.groupby("coin").apply(lambda g: cl_slope(g, "dn"))
    out["down-day dn slope by year"] = dd.groupby("year").apply(lambda g: cl_slope(g, "dn"))
    dd = dd.copy(); dd["q"] = pd.qcut(dd["dn"], 4)
    out["down days by size quartile"] = dd.groupby("q")["ex"].agg(["count", "mean", "median", lambda x: (x > 0).mean()])
    out["down-day share explained by 5 largest cases"] = float(dd.nlargest(5, "ex")["ex"].sum() / dd["ex"].sum()) if dd["ex"].sum() != 0 else np.nan
    du = d3[d3.z > 0].copy(); du["q"] = pd.qcut(du["z"], 4)
    out["up days by size quartile"] = du.groupby("q")["ex"].agg(["count", "mean", "median"])
    return out
