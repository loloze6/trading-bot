def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            v = df["volume"].astype(float)
            ratio = (v.rolling(30).mean() / v.shift(30).rolling(30).mean()).values
            vs = (v.rolling(5).mean() / v.shift(5).rolling(30).mean()).values
            ret5 = c.pct_change(5).values
            ret20 = c.pct_change(20).values
            ret30 = c.pct_change(30).values
            hi30 = c.rolling(30).max().values
            dd = (c.values / hi30) - 1
            cv = c.values
            n = len(df)
            for h in (5, 10):
                for t in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, ret=cv[t+h]/cv[t]-1,
                        ratio=ratio[t], vs=vs[t], ret5=ret5[t], ret20=ret20[t], ret30=ret30[t], dd=dd[t],
                        tr=df["regime_trend"].iloc[t], ag=df["regime_agitation"].iloc[t],
                        day=pd.Timestamp(df["timestamp"].iloc[t]).floor("D"),
                        year=pd.Timestamp(df["timestamp"].iloc[t]).year))
    d = pd.DataFrame(rows)
    d["drift"] = d.groupby(["coin","h"])["ret"].transform("mean")
    d["ex"] = d["ret"] - d["drift"]
    ra = d[(d.tr=="rising") & (d.ag=="agitated")].copy()
    out = {}
    def quart(g, col, k=4):
        g = g.dropna(subset=[col]).copy()
        g["q"] = pd.qcut(g[col], k, labels=False, duplicates="drop")
        r = g.groupby("q").agg(n=("ex","size"), x=(col,"mean"), ex=("ex","mean"), ret=("ret","mean"), sd=("ex","std"))
        r["t"] = r["ex"]/(r["sd"]/np.sqrt(r["n"]))
        return r
    for h in (5, 10):
        g = ra[ra.h==h]
        out[f"h{h}_vs_short_vol_spike"] = quart(g, "vs")
        out[f"h{h}_ret5"] = quart(g, "ret5")
        out[f"h{h}_dd_from_30d_high"] = quart(g, "dd")
    # volume swell while price fell over 20d vs rose
    g = ra[ra.h==10].dropna(subset=["ratio","ret20"]).copy()
    g["vol"] = np.where(g.ratio > g.ratio.median(), "swell", "dry")
    g["px"] = np.where(g.ret20 > 0, "up20", "down20")
    out["h10_ratio_x_ret20"] = g.groupby(["vol","px"]).agg(n=("ex","size"), ex=("ex","mean"))
    g = ra[ra.h==5].dropna(subset=["ratio","ret20"]).copy()
    g["vol"] = np.where(g.ratio > g.ratio.median(), "swell", "dry")
    g["px"] = np.where(g.ret20 > 0, "up20", "down20")
    out["h5_ratio_x_ret20"] = g.groupby(["vol","px"]).agg(n=("ex","size"), ex=("ex","mean"))
    # h10 ratio quartiles by coin sign of top-quartile excess
    g = ra[ra.h==10].dropna(subset=["ratio"]).copy()
    g["top"] = g.ratio >= g.ratio.quantile(0.75)
    out["h10_top_ratio_by_coin"] = g.groupby(["coin","top"]).agg(n=("ex","size"), ex=("ex","mean"))
    # overall regime drift: mean ex in regime h10 by coin
    out["h10_regime_mean_by_coin"] = ra[ra.h==10].groupby("coin").agg(n=("ex","size"), ex=("ex","mean"), ret=("ret","mean"))
    return out
