def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float); H = df["high"].astype(float); L = df["low"].astype(float)
            feats = {}
            for p in (5, 10, 20):
                hi = H.rolling(p, min_periods=p).max(); lo = L.rolling(p, min_periods=p).min()
                feats[f"rp{p}"] = (c - lo) / (hi - lo)
            feats["r3"] = c / c.shift(3) - 1
            feats["r5"] = c / c.shift(5) - 1
            feats["r1"] = c / c.shift(1) - 1
            feats["vol"] = c.pct_change().rolling(20).std()
            yr = pd.to_datetime(df["timestamp"]).dt.year
            reg = (df["regime_trend"] == "choppy") & (df["regime_agitation"] == "agitated")
            n = len(df)
            for h in (1, 2, 3):
                fwd = c.shift(-h) / c - 1
                for i in range(0, n, h):
                    if np.isnan(fwd.iloc[i]):
                        continue
                    r = dict(coin=coin, win=w, h=h, ret=fwd.iloc[i], reg=bool(reg.iloc[i]),
                             year=yr.iloc[i], day=str(df["timestamp"].iloc[i])[:10])
                    for k, v in feats.items():
                        r[k] = v.iloc[i]
                    rows.append(r)
    d = pd.DataFrame(rows)
    d["mu"] = d.groupby(["coin", "h"])["ret"].transform("mean")
    d["ex"] = d["ret"] - d["mu"]
    d["sd"] = d.groupby(["coin", "h"])["ret"].transform("std")
    def cl_slope(s, x):
        s = s.dropna(subset=[x, "ex"])
        X = s[x].values - s[x].mean(); y = s["ex"].values - s["ex"].mean()
        b = (X * y).sum() / (X * X).sum()
        e = y - b * X
        sc = pd.Series(X * e).groupby(s["day"].values).sum()
        se = np.sqrt((sc ** 2).sum()) / (X * X).sum()
        return b, b / se, len(s), sc.size
    out = {}
    res = []
    for reg in (True, False):
        for h in (1, 2, 3):
            s = d[(d.reg == reg) & (d.h == h)].copy()
            for x in ("rp5", "rp10", "rp20", "r3", "r5", "r1"):
                s["neg"] = -s[x]
                b, t, n, nd = cl_slope(s, "neg")
                res.append(dict(reg=reg, h=h, x=x, slope=b, t=t, n=n, days=nd))
    out["clustered_slopes_neg"] = pd.DataFrame(res)
    g = d[d.reg & (d.h == 1)].copy()
    g["q"] = pd.qcut(g.rp5, 5, labels=False, duplicates="drop")
    out["h1_rp5_quint_reg"] = g.groupby("q").agg(n=("ex", "size"), ex=("ex", "mean"), tot=("ret", "mean"))
    g2 = d[d.reg & (d.h == 2)].copy()
    g2["q"] = pd.qcut(g2.rp5, 5, labels=False, duplicates="drop")
    out["h2_rp5_quint_reg"] = g2.groupby("q").agg(n=("ex", "size"), ex=("ex", "mean"), tot=("ret", "mean"))
    g["low"] = g.rp5 < 0.5
    out["h1_rp5_low_by_year"] = g.groupby(["year", "low"]).ex.mean().unstack()
    out["h1_rp5_low_by_coin"] = g.groupby(["coin", "low"]).ex.mean().unstack()
    out["h1_rp5_low_counts_coin"] = g.groupby(["coin", "low"]).size().unstack()
    g["str"] = (1 - g.rp5) * g.vol
    lw = g[g.low]
    out["h1_low_size"] = pd.Series(dict(n=len(lw), ex=lw.ex.mean(), tot=lw.ret.mean(),
                                       strength=(lw.ex / lw.sd).mean(), usual=lw.sd.mean()))
    return out
