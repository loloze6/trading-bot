def explore(data):
    import numpy as np, pandas as pd
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(c)
            for h in (5, 10, 20):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, win=w, h=h, i=i,
                                     past=(c[i]/c[i-20]-1) if i >= 20 else np.nan,
                                     fwd=c[i+h]/c[i]-1,
                                     trend=b["regime_trend"].iat[i], agit=b["regime_agitation"].iat[i],
                                     year=pd.Timestamp(b["timestamp"].iat[i]).year,
                                     day=pd.Timestamp(b["timestamp"].iat[i]).normalize()))
    df = pd.DataFrame(rows)
    df["drift"] = df.groupby(["coin", "h"])["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["drift"]
    sd = df.groupby(["coin", "h"])["fwd"].transform("std")
    df["strength"] = df["ex"] / sd
    def wt(g):
        g = g[g.past < 0]
        if len(g) < 3:
            return pd.Series(dict(n=len(g)))
        wgt = -g.past
        m = (g.ex*wgt).sum()/wgt.sum()
        d = ((g.ex-m)*wgt).groupby(g.day).sum()
        se = np.sqrt((d**2).sum())/wgt.sum()
        um = g.ex.mean()
        du = (g.ex-um).groupby(g.day).sum()
        seu = np.sqrt((du**2).sum())/len(g)
        return pd.Series(dict(n=len(g), days=g.day.nunique(), wmean_long_ex=m, t_w=m/se if se > 0 else np.nan,
                              unusual_long=um, t_unusual=um/seu if seu > 0 else np.nan,
                              total_long=g.fwd.mean(), strength=g.strength.mean(),
                              corr_past_ex=g[["past", "ex"]].corr().iloc[0, 1]))
    fa = df[(df.trend == "falling") & (df.agit == "agitated")]
    out["fallagit_long_by_h"] = fa.groupby("h").apply(wt).round(4)
    fc = df[(df.trend == "falling") & (df.agit == "calm")]
    out["fallcalm_long_by_h"] = fc.groupby("h").apply(wt).round(4)
    for h in (10, 20):
        g = fa[fa.h == h]
        out[f"fallagit_h{h}_by_year"] = g.groupby("year").apply(wt).round(4)
        out[f"fallagit_h{h}_by_coin"] = g.groupby("coin").apply(wt).round(4)
        loo = {}
        for wv in sorted(g.win.unique()):
            r = wt(g[g.win != wv])
            loo[wv] = r.get("wmean_long_ex", np.nan)
        out[f"fallagit_h{h}_loo_min"] = float(np.nanmin(list(loo.values())))
        gg = g[g.past < 0].copy()
        if len(gg) >= 6:
            gg["t3"] = pd.qcut(gg.past, 3, labels=["deepest", "mid", "mildest"])
            out[f"fallagit_h{h}_terciles"] = gg.groupby("t3").agg(n=("ex", "size"), past=("past", "mean"),
                                                                 ex=("ex", "mean"), fwd=("fwd", "mean")).round(4)
    return out
