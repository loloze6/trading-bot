def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; v = b["volume"].values
            up = np.r_[False, c[1:] > c[:-1]]
            upv = pd.Series(np.where(up, v, 0.0)).rolling(10).sum()
            tv = pd.Series(v).rolling(10).sum()
            share = (upv / tv).values
            ret10 = pd.Series(c).pct_change(10).values
            n = len(b)
            for h in (5, 10, 20):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, i=i, year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                     fc=b["forecast"].iloc[i], share=share[i], r10=ret10[i],
                                     trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                                     ret=c[i + h] / c[i] - 1))
    df = pd.DataFrame(rows)
    df["mu"] = df.groupby(["coin", "h"])["ret"].transform("mean")
    df["ex"] = df["ret"] - df["mu"]
    def reg(g, x="fc"):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 10: return pd.Series(dict(n=len(g)))
        s = stats.linregress(g[x], g["ex"])
        q = g[x].rank(pct=True)
        return pd.Series(dict(n=len(g), slope=s.slope, t=s.slope / s.stderr,
                              top_minus_bot=g.loc[q > 2/3, "ex"].mean() - g.loc[q <= 1/3, "ex"].mean(),
                              mean_ex=g["ex"].mean()))
    act = df[df.fc > 0]
    out["by horizon (fc)"] = act.groupby("h").apply(reg)
    out["by horizon (raw share)"] = act.groupby("h").apply(lambda g: reg(g, "share"))
    a5 = act[act.h == 5]
    out["h5 by agitation"] = a5.groupby("agit").apply(reg)
    out["h5 by coin"] = a5.groupby("coin").apply(reg)
    out["h5 by year"] = a5.groupby("year").apply(reg)
    a5 = a5.copy(); a5["sq"] = pd.qcut(a5["share"], 5, labels=False)
    out["h5 by share quintile"] = a5.groupby("sq").agg(n=("ex", "size"), share=("share", "mean"), mean_ex=("ex", "mean"), r10=("r10", "mean"))
    a10 = act[act.h == 10]
    out["h10 by agitation"] = a10.groupby("agit").apply(reg)
    # all-regime grid for comparison (raw share)
    out["h5 by trend (raw share, all bars)"] = df[df.h == 5].groupby("trend").apply(lambda g: reg(g, "share"))
    out["h5 rising: share controlling r10 (corr share,r10)"] = a5[["share", "r10"]].corr().iloc[0, 1]
    return out
