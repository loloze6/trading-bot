def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd20 = r.rolling(20).std()
            feats = {}
            for p in (10, 20, 50):
                sma = c.rolling(p).mean()
                feats[f"st{p}"] = (c - sma) / sma / sd20
            feats["ret5s"] = (c / c.shift(5) - 1) / (sd20 * np.sqrt(5))
            feats["ret10s"] = (c / c.shift(10) - 1) / (sd20 * np.sqrt(10))
            feats["ret20s"] = (c / c.shift(20) - 1) / (sd20 * np.sqrt(20))
            hi20 = c.rolling(20).max()
            feats["dd20s"] = (c / hi20 - 1) / sd20
            cc = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            n = len(b)
            for h in (5, 10):
                for i in range(0, n - h, h):
                    row = dict(coin=coin, w=w, h=h, cc=bool(cc.iloc[i]),
                               ret=c.iloc[i + h] / c.iloc[i] - 1,
                               fc=b["forecast"].iloc[i],
                               year=pd.Timestamp(b["timestamp"].iloc[i]).year)
                    for k, v in feats.items():
                        row[k] = v.iloc[i]
                    rows.append(row)
    df = pd.DataFrame(rows)
    df["drift"] = df.groupby(["coin", "h"])["ret"].transform("mean")
    df["ex"] = df["ret"] - df["drift"]
    d = df[df.cc].copy()

    def reg(g, x):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 8:
            return pd.Series(dict(n=len(g)))
        s = stats.linregress(g[x], g["ex"])
        return pd.Series(dict(n=len(g), slope=s.slope, t=s.slope / s.stderr,
                              mean_ex=g.ex.mean()))
    res = []
    for h in (5, 10):
        for x in ["st10", "st20", "st50", "ret5s", "ret10s", "ret20s", "dd20s", "fc"]:
            g = d[d.h == h]
            s = reg(g, x); s["h"] = h; s["x"] = x; s["sub"] = "all"
            res.append(s)
            s = reg(g[g[x] < 0], x); s["h"] = h; s["x"] = x; s["sub"] = "neg"
            res.append(s)
    out["cc slopes by feature, h, sub"] = pd.DataFrame(res).set_index(["h", "x", "sub"])
    # by tercile of ret10s, h10 and h5
    for h in (5, 10):
        g = d[(d.h == h)].dropna(subset=["ret10s"]).copy()
        g["q"] = pd.qcut(g["ret10s"], 3, labels=False)
        out[f"cc mean ex by ret10s tercile h{h}"] = g.groupby("q").agg(n=("ex", "size"), x=("ret10s", "mean"), ex=("ex", "mean"))
    # below side by coin h5
    g = d[(d.h == 5) & (d.st20 < 0)]
    out["below h5 by coin"] = g.groupby("coin").agg(n=("ex", "size"), ex=("ex", "mean"))
    out["below h5 by year"] = g.groupby("year").agg(n=("ex", "size"), ex=("ex", "mean"))
    out["all cc h10 mean ret and ex by coin"] = d[d.h == 10].groupby("coin").agg(n=("ex", "size"), ret=("ret", "mean"), ex=("ex", "mean"))
    return out
