def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        r_all = []
        for w, b in wins.items():
            c = b["close"].values
            r_all.append(c[1:]/c[:-1]-1)
        cm = np.concatenate(r_all).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c, h, l = b["close"], b["high"], b["low"]
            ret1 = c.pct_change()
            sd20 = ret1.rolling(20).std()
            b["loc"] = ((c-l)/(h-l)).where(h > l)
            b["up"] = ret1 > 0
            b["wide"] = ((h-l)/c)/sd20
            b["r5"] = c/c.shift(5)-1
            b["r20"] = c/c.shift(20)-1
            b["r5z"] = b["r5"]/(sd20*np.sqrt(5))
            for H in (1,2,3,5):
                b[f"f{H}"] = c.shift(-H)/c-1 - cm*H
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["fa"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)
    fa = d[d["fa"]].copy()
    out = {}
    def agg(g, col):
        x = g[col].dropna()
        return pd.Series({"n": len(x), "mean": x.mean(),
                          "t": stats.ttest_1samp(x, 0).statistic if len(x) > 2 else np.nan,
                          "share_up": (x > 0).mean()})
    # wide up-days in FA: forward excess by horizon (non-overlap grid)
    wu = fa[fa["up"] & (fa["wide"] >= 2)]
    out["FA wide up-days by horizon"] = pd.DataFrame({H: agg(wu[wu["pos"] % H == 0], f"f{H}") for H in (1,2,3,5)}).T
    out["FA wide up-days f1 by coin"] = wu.groupby("coin").apply(lambda g: agg(g, "f1"))
    out["FA wide up-days f1 by year"] = wu.groupby("year").apply(lambda g: agg(g, "f1"))
    # high close (loc>=.8) in FA by prior 5-day return (stretch) z quantiles
    hc = fa[fa["loc"] >= 0.8].copy()
    hc["r5q"] = pd.qcut(hc["r5z"], 3, labels=["low", "mid", "high"])
    out["FA high close f1 by 5d-return tercile"] = hc.groupby("r5q", observed=True).apply(lambda g: agg(g, "f1"))
    hc3 = hc[hc["pos"] % 3 == 0]
    out["FA high close f3 by 5d-return tercile"] = hc3.groupby("r5q", observed=True).apply(lambda g: agg(g, "f3"))
    # high close by 20d return tercile
    hc["r20q"] = pd.qcut(hc["r20"], 3, labels=["low", "mid", "high"])
    out["FA high close f1 by 20d-return tercile"] = hc.groupby("r20q", observed=True).apply(lambda g: agg(g, "f1"))
    # all FA days: rank corr of loc with f1, overall and up days, wide days
    def sp(g):
        x = g[["loc", "f1"]].dropna()
        r = stats.spearmanr(x["loc"], x["f1"])
        return pd.Series({"n": len(x), "rho": r.correlation, "p": r.pvalue})
    out["FA spearman loc~f1"] = pd.DataFrame({"all": sp(fa), "up": sp(fa[fa["up"]]), "wide>=2": sp(fa[fa["wide"] >= 2]), "down": sp(fa[~fa["up"]])}).T
    # other regimes: high close (loc>=.8) up wide f1
    d["reg"] = d["regime_trend"].astype(str) + " " + d["regime_agitation"].astype(str)
    sub = d[d["up"] & (d["wide"] >= 2) & (d["loc"] >= 0.6)]
    out["wide up high-close f1 by regime"] = sub.groupby("reg").apply(lambda g: agg(g, "f1"))
    return out
