def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    coin_mean = {}
    for coin, wins in data["bars"].items():
        r_all = []
        for w, b in wins.items():
            c = b["close"].values
            r_all.append(c[1:]/c[:-1]-1)
        coin_mean[coin] = np.concatenate(r_all).mean() if r_all else 0
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]
            ret1 = c.pct_change()
            sd20 = ret1.rolling(20).std()
            rng = (h-l)/c
            b["loc"] = ((c-l)/(h-l)).where(h>l)
            b["up"] = ret1 > 0
            b["wide"] = rng/sd20
            b["prev"] = ret1
            for H in (1,2,3,5,10):
                b[f"f{H}"] = c.shift(-H)/c-1 - coin_mean[coin]*H  # approx drift
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["reg"] = b["regime_trend"].astype(str)+" "+b["regime_agitation"].astype(str)
            rows.append(b[["coin","win","year","reg","loc","up","wide","prev","pos","forecast"]+[f"f{H}" for H in (1,2,3,5,10)]])
    d = pd.concat(rows, ignore_index=True)
    d["locq"] = pd.cut(d["loc"], [-0.01,0.2,0.4,0.6,0.8,1.01], labels=["0-.2",".2-.4",".4-.6",".6-.8",".8-1"])
    out = {}
    def tab(sub, H):
        g = sub[sub["pos"] % H == 0]
        res = g.groupby("locq", observed=True)[f"f{H}"].agg(["count","mean"])
        res["t"] = g.groupby("locq", observed=True)[f"f{H}"].apply(lambda x: stats.ttest_1samp(x.dropna(),0).statistic if x.notna().sum()>2 else np.nan)
        return res
    fa = d[d["reg"]=="falling agitated"]
    for H in (1,3,5,10):
        out[f"FA all days loc buckets f{H}"] = tab(fa, H)
    out["FA up days loc f1"] = tab(fa[fa["up"]], 1)
    out["FA up wide>=2 loc f1"] = tab(fa[fa["up"] & (fa["wide"]>=2)], 1)
    out["FA up wide>=2 loc f3"] = tab(fa[fa["up"] & (fa["wide"]>=2)], 3)
    out["FA down days loc f1"] = tab(fa[~fa["up"]], 1)
    # other regimes, all days, loc .8-1 vs mid f1
    out["by regime loc f1 mean"] = d.groupby(["reg","locq"], observed=True)["f1"].mean().unstack()
    # spearman loc vs f1 in FA by coin
    sp = {}
    for coin, g in fa.groupby("coin"):
        x = g[["loc","f1"]].dropna()
        sp[coin] = pd.Series({"n":len(x),"rho":stats.spearmanr(x["loc"],x["f1"]).correlation,"mean_f1_highloc":x[x["loc"]>0.8]["f1"].mean()})
    out["FA by coin loc~f1"] = pd.DataFrame(sp).T
    sy = {}
    for y, g in fa.groupby("year"):
        x = g[["loc","f1"]].dropna()
        if len(x)>10:
            sy[y] = pd.Series({"n":len(x),"rho":stats.spearmanr(x["loc"],x["f1"]).correlation,"hi_mean":x[x["loc"]>0.8]["f1"].mean()})
    out["FA by year loc~f1"] = pd.DataFrame(sy).T
    # prior-day return size in FA: up day size vs next days
    fa2 = fa.copy()
    fa2["prevq"] = pd.qcut(fa2["prev"], 5, duplicates="drop")
    for H in (1,3,5):
        g = fa2[fa2["pos"] % H == 0]
        out[f"FA prev-day return quintile f{H}"] = g.groupby("prevq", observed=True)[f"f{H}"].agg(["count","mean", lambda x: stats.ttest_1samp(x.dropna(),0).statistic])
    return out
