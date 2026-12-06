def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r5 = c / c.shift(5) - 1
            v = b["volume"].astype(float)
            vr = v.rolling(5).sum() / (v.rolling(60, min_periods=20).mean() * 5)
            reg = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")
            for h in [1, 3, 5, 10]:
                fwd = c.shift(-h) / c - 1
                for i in range(0, len(b), h):
                    if pd.isna(fwd.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, i=i, year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                     fwd=fwd.iloc[i], r5=r5.iloc[i], fc=b["forecast"].iloc[i],
                                     vr=vr.iloc[i], reg=bool(reg.iloc[i])))
    d = pd.DataFrame(rows)
    d["mu"] = d.groupby(["coin", "h"])["fwd"].transform("mean")
    d["sd"] = d.groupby(["coin", "h"])["fwd"].transform("std")
    d["ex"] = d["fwd"] - d["mu"]
    def slope(g, x="r5"):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 10: return pd.Series(dict(n=len(g), slope=np.nan, t=np.nan, short_ex=np.nan))
        res = stats.linregress(g[x], g["ex"])
        return pd.Series(dict(n=len(g), slope=res.slope, t=res.slope / res.stderr, short_ex=-g["ex"].mean(),
                              short_ex_t=-g["ex"].mean() / (g["ex"].std() / np.sqrt(len(g)))))
    cases = d[(d.reg) & (d.r5 < 0)]
    out["by horizon (falling calm, r5<0), slope ex on r5"] = cases.groupby("h").apply(slope)
    out["by horizon, all regimes r5<0"] = d[d.r5 < 0].groupby("h").apply(slope)
    out["by horizon, other regimes r5<0"] = d[(~d.reg) & (d.r5 < 0)].groupby("h").apply(slope)
    c3 = cases[cases.h == 3].copy()
    out["h3 by coin"] = c3.groupby("coin").apply(slope)
    out["h3 by year"] = c3.groupby("year").apply(slope)
    c3["q"] = pd.qcut(c3["r5"], 5, labels=False)
    out["h3 by r5 quintile (0 deepest)"] = c3.groupby("q").agg(n=("ex", "size"), r5=("r5", "mean"), ex=("ex", "mean"), fwd=("fwd", "mean"))
    c3["vq"] = pd.qcut(c3["vr"], 3, labels=False)
    out["h3 by volume tercile (0 quiet)"] = c3.groupby("vq").apply(slope)
    for h in [5, 10]:
        ch = cases[cases.h == h].copy()
        ch["q"] = pd.qcut(ch["r5"], 5, labels=False)
        out[f"h{h} by r5 quintile"] = ch.groupby("q").agg(n=("ex", "size"), r5=("r5", "mean"), ex=("ex", "mean"))
        ch["vq"] = pd.qcut(ch["vr"], 3, labels=False)
        out[f"h{h} by volume tercile"] = ch.groupby("vq").apply(slope)
    return out
