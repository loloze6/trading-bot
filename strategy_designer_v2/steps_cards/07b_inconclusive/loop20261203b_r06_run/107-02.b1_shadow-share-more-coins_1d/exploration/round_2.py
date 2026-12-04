def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    out = {}
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            o, h, l, c = df.open.values, df.high.values, df.low.values, df.close.values
            rng = h - l
            safe = np.where(rng > 0, rng, np.nan)
            share = (np.minimum(o, c) - l) / safe
            clv = (c - l) / safe
            r = pd.Series(np.r_[np.nan, c[1:] / c[:-1] - 1])
            vol20 = r.rolling(20, min_periods=10).std().values
            shvol = (np.minimum(o, c) - l) / c / vol20
            dipvol = (o - l) / o / vol20
            rngvol = rng / c / vol20
            ra = (df.regime_trend.values == "rising") & (df.regime_agitation.values == "agitated")
            dayret = c / o - 1
            for H in (2, 3, 5):
                for i in range(0, len(df) - H, H):
                    rows.append(dict(coin=coin, win=w, H=H, ra=ra[i], share=share[i], clv=clv[i],
                                     shvol=shvol[i], dipvol=dipvol[i], rngvol=rngvol[i],
                                     sh_x_rng=share[i] * rngvol[i],
                                     fwd=c[i + H] / c[i] - 1, down=dayret[i] < 0,
                                     day=str(pd.Timestamp(df.timestamp.iloc[i]).date())))
    X = pd.DataFrame(rows)
    X["ex"] = X.fwd - X.groupby(["coin", "H"]).fwd.transform("mean")
    R = X[X.ra]

    def slope_t(d, col):
        d = d.dropna(subset=[col, "ex"])
        if len(d) < 10: return (np.nan, np.nan, len(d))
        x = d[col] - d[col].mean(); y = d.ex
        b = (x * y).sum() / (x * x).sum()
        e = y - y.mean() - b * x
        g = (x * e).groupby(d.day).sum()
        se = np.sqrt((g ** 2).sum() * len(g) / (len(g) - 1)) / (x * x).sum()
        return (b, b / se, len(g))

    res = []
    for H in (2, 3, 5):
        for sub in ("all", "down", "up"):
            d = R[R.H == H]
            if sub == "down": d = d[d.down]
            if sub == "up": d = d[~d.down]
            for col in ("share", "clv", "shvol", "dipvol", "sh_x_rng"):
                b, t, n = slope_t(d, col)
                res.append(dict(H=H, sub=sub, x=col, slope=b, t=t, days=n))
    out["slopes"] = pd.DataFrame(res)
    d3 = R[(R.H == 3)].dropna(subset=["dipvol"]).copy()
    d3["q"] = pd.qcut(d3.dipvol.rank(method="first"), 4, labels=["q1", "q2", "q3", "q4"])
    out["H3 dip depth/vol quartiles"] = d3.groupby("q").ex.agg(["mean", "count"])
    d3["q"] = pd.qcut(d3.shvol.rank(method="first"), 4, labels=["q1", "q2", "q3", "q4"])
    out["H3 shadow/vol quartiles"] = d3.groupby("q").ex.agg(["mean", "count"])
    return out
