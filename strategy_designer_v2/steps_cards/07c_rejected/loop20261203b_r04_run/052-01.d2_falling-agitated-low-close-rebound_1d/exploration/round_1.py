import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            allr.append(c[1:]/c[:-1]-1)
        drift1 = np.nanmean(np.concatenate(allr)) if allr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; h = b["high"].values; l = b["low"].values; o = b["open"].values
            n = len(b)
            ret1 = np.full(n, np.nan); ret1[1:] = c[1:]/c[:-1]-1
            rng = h - l
            loc = np.where(rng > 0, (h - c)/rng, np.nan)
            rngpct = rng / c
            fr = {}
            for H in (1,2,3,5):
                f = np.full(n, np.nan); f[:n-H] = c[H:]/c[:n-H]-1
                fr[H] = f
            ts = pd.to_datetime(b["timestamp"])
            for i in range(n):
                rows.append(dict(coin=coin, win=w, pos=i, ret1=ret1[i], loc=loc[i], rngpct=rngpct[i],
                                 body=(c[i]-o[i])/o[i] if o[i] else np.nan,
                                 f1=fr[1][i], f2=fr[2][i], f3=fr[3][i], f5=fr[5][i],
                                 trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                                 year=ts.iloc[i].year, drift1=drift1))
    d = pd.DataFrame(rows)
    d["fa"] = (d.trend=="falling") & (d.agit=="agitated")
    d["ex1"] = d.f1 - d.drift1
    out = {}
    fa = d[d.fa & d.ret1.notna() & d.f1.notna()].copy()
    fa["down"] = fa.ret1 < 0
    def summ(g, col="ex1"):
        x = g[col].dropna()
        return pd.Series(dict(n=len(x), mean_pct=100*x.mean(), t=x.mean()/(x.std(ddof=1)/np.sqrt(len(x))) if len(x)>2 else np.nan,
                              hit=(x>0).mean()))
    out["fa_by_down"] = fa.groupby("down").apply(summ)
    dn = fa[fa.down].copy()
    dn["locq"] = pd.qcut(dn["loc"], 4, labels=["nearHigh","q2","q3","nearLow"])
    out["down_by_locq_next1"] = dn.groupby("locq").apply(summ)
    dn["fallq"] = pd.qcut(dn["ret1"], 4, labels=["bigfall","q2","q3","smallfall"])
    out["down_by_fallsize_next1"] = dn.groupby("fallq").apply(summ)
    out["down_fall_x_loc_mean_pct"] = dn.pivot_table(index="fallq", columns="locq", values="ex1", aggfunc=lambda x: 100*x.mean())
    up = fa[~fa.down].copy()
    up["locq"] = pd.qcut(up["loc"], 4, labels=["nearHigh","q2","q3","nearLow"])
    out["up_by_locq_next1"] = up.groupby("locq").apply(summ)
    out["down_by_coin"] = dn.groupby("coin").apply(summ)
    out["down_by_year"] = dn.groupby("year").apply(summ)
    # multi-day horizons on non-overlapping grid
    res = []
    for H in (2,3,5):
        g = d[d.fa & (d.pos % H == 0) & d.ret1.notna() & (d.ret1<0) & d["f%d"%H].notna()].copy()
        g["ex"] = g["f%d"%H] - H*g.drift1
        g["locq"] = pd.qcut(g["loc"], 2, labels=["upperHalf","lowerHalf"])
        for k, gg in g.groupby("locq"):
            x = gg.ex
            res.append(dict(H=H, half=k, n=len(x), mean_pct=100*x.mean(), t=x.mean()/(x.std(ddof=1)/np.sqrt(len(x)))))
        x = g.ex
        res.append(dict(H=H, half="all", n=len(x), mean_pct=100*x.mean(), t=x.mean()/(x.std(ddof=1)/np.sqrt(len(x)))))
    out["down_multi_h"] = pd.DataFrame(res)
    # correlations
    out["corr_loc_ex1_down"] = float(stats.spearmanr(dn["loc"], dn["ex1"], nan_policy="omit")[0])
    out["corr_ret1_ex1_down"] = float(stats.spearmanr(dn["ret1"], dn["ex1"], nan_policy="omit")[0])
    dn["rq"] = pd.qcut(dn["rngpct"], 3, labels=["narrow","mid","wide"])
    out["down_by_range_x_loc"] = dn.pivot_table(index="rq", columns="locq", values="ex1", aggfunc=lambda x: 100*x.mean())
    out["down_by_range"] = dn.groupby("rq").apply(summ)
    return out
