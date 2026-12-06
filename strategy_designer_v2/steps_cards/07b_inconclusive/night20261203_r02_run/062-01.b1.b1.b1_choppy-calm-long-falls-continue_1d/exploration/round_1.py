def explore(data):
    import numpy as np, pandas as pd
    out = {}
    bars = data["bars"]
    rows = []
    for H in (5, 10, 20):
        for coin, wins in bars.items():
            # coin mean H-day return over all windows, grid
            allr = []
            for w, df in wins.items():
                c = df["close"].values
                for i in range(0, len(c) - H, H):
                    allr.append(c[i + H] / c[i] - 1)
            mu = np.mean(allr) if allr else np.nan
            sd = np.std(allr, ddof=1) if len(allr) > 1 else np.nan
            for w, df in wins.items():
                c = df["close"].values
                f = df["forecast"].values
                ts = pd.to_datetime(df["timestamp"])
                tr = df["regime_trend"].values
                ag = df["regime_agitation"].values
                for i in range(0, len(c) - H, H):
                    r = c[i + H] / c[i] - 1
                    rows.append(dict(H=H, coin=coin, w=w, year=ts.iloc[i].year, f=f[i],
                                     reg=f"{tr[i]} {ag[i]}", ex=-(r - mu), tot=-r, strength=-(r - mu) / sd,
                                     day=ts.iloc[i].normalize()))
    d = pd.DataFrame(rows)
    def summ(g):
        g = g[g.f < 0]
        if len(g) == 0:
            return pd.Series(dict(n=0))
        wts = g.f.abs()
        wm = (g.ex * wts).sum() / wts.sum()
        dd = g.groupby("day").ex.sum()
        t = dd.mean() / (dd.std(ddof=1) / np.sqrt(len(dd))) if len(dd) > 1 else np.nan
        return pd.Series(dict(n=len(g), days=g.day.nunique(), mean_ex=g.ex.mean(), wmean_ex=wm,
                              t_day=t, mean_tot=g.tot.mean(), strength=g.strength.mean(),
                              hit=(g.ex > 0).mean()))
    out["by horizon"] = d.groupby("H").apply(summ)
    d10 = d[d.H == 10]
    out["H10 by coin"] = d10.groupby("coin").apply(summ)
    out["H10 by window"] = d10.groupby("w").apply(summ)
    out["H10 by year"] = d10.groupby("year").apply(summ)
    c10 = d10[d10.f < 0].copy()
    c10["fq"] = pd.qcut(c10.f.abs(), 3, labels=["low", "mid", "high"], duplicates="drop")
    out["H10 by |forecast| tercile"] = c10.groupby("fq").apply(summ)
    for H in (5, 20):
        cc = d[(d.H == H) & (d.f < 0)].copy()
        cc["fq"] = pd.qcut(cc.f.abs(), 3, labels=["low", "mid", "high"], duplicates="drop")
        out[f"H{H} by tercile"] = cc.groupby("fq").apply(summ)
    # regime-bar counts per coin
    rc = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            m = (df.regime_trend == "choppy") & (df.regime_agitation == "calm")
            rc.append(dict(coin=coin, bars=len(df), regime_bars=int(m.sum()), neg_fc=int((df.forecast < 0).sum())))
    out["regime bars per coin"] = pd.DataFrame(rc).groupby("coin").sum()
    # book on regime days per coin
    br = []
    for coin, wins in data["days"].items():
        for w, df in wins.items():
            br.append(df[["book_return"]].assign(coin=coin))
    b = pd.concat(br)
    out["book daily mean by coin"] = b.groupby("coin").book_return.agg(["mean", "std", "count"])
    return out
