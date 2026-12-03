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
            sma = c.rolling(20).mean()
            sd = r.rolling(20).std()
            stretch = (c - sma) / sma / sd
            cc = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            n = len(b)
            for h in (3, 5, 10, 20):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, i=i, cc=bool(cc.iloc[i]),
                                     st=stretch.iloc[i], ret=c.iloc[i + h] / c.iloc[i] - 1,
                                     fc=b["forecast"].iloc[i],
                                     ret5=c.iloc[i]/c.iloc[i-5]-1 if i>=5 else np.nan,
                                     year=pd.Timestamp(b["timestamp"].iloc[i]).year))
    df = pd.DataFrame(rows)
    # drift per coin, h over all windows
    df["drift"] = df.groupby(["coin", "h"])["ret"].transform("mean")
    df["ex"] = df["ret"] - df["drift"]
    d = df[df.cc & df.st.notna()].copy()

    def reg(g, x="st"):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 8:
            return pd.Series(dict(n=len(g)))
        s = stats.linregress(g[x], g["ex"])
        return pd.Series(dict(n=len(g), slope=s.slope, t=s.slope / s.stderr, mean_ex=g.ex.mean(),
                              t_mean=g.ex.mean() / (g.ex.std() / np.sqrt(len(g)))))
    d["side"] = np.where(d.st < 0, "below", "above")
    out["slope ex on stretch by h and side (cc)"] = d.groupby(["h", "side"]).apply(reg)
    out["slope ex on stretch by h all (cc)"] = d.groupby("h").apply(reg)
    d["q"] = d.groupby("h")["st"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    out["mean ex by stretch quintile, h (cc)"] = d.pivot_table(index="q", columns="h", values="ex", aggfunc="mean")
    out["count by quintile"] = d.pivot_table(index="q", columns="h", values="ex", aggfunc="count")
    out["stretch quintile means h10"] = d[d.h == 10].groupby("q")["st"].mean()
    d10 = d[d.h == 10]
    out["h10 by coin and side"] = d10.groupby(["coin", "side"]).apply(reg)
    out["h10 by year, below"] = d10[d10.side == "below"].groupby("year").apply(reg)
    out["h10 by year, above"] = d10[d10.side == "above"].groupby("year").apply(reg)
    # other regimes for contrast, h10
    o = df[(df.h == 10) & (~df.cc) & df.st.notna()].copy()
    o["side"] = np.where(o.st < 0, "below", "above")
    out["h10 outside cc by side"] = o.groupby("side").apply(reg)
    # 5-day return as situation
    out["cc slope ex on 5d return by h"] = d.groupby("h").apply(lambda g: reg(g, "ret5"))
    return out
