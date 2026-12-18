def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            oc = np.column_stack([b[f"other_close_{k}"].astype(float).values for k in range(1, 12) if f"other_close_{k}" in b])
            n = len(b)
            ts = pd.to_datetime(b["timestamp"])
            for L in (7, 14, 28):
                for h in (14, 28):
                    for t in range(0, n, h):
                        if t - L < 0 or t + h >= n:
                            continue
                        ol = np.log(oc[t] / oc[t - L]); fo = np.log(oc[t + h] / oc[t])
                        if np.isfinite(ol).sum() < 3 or np.isfinite(fo).sum() < 3:
                            continue
                        fr = c[t + h] / c[t] - 1
                        rows.append(dict(coin=coin, w=w, L=L, h=h, day=ts.iat[t].normalize(),
                                         gap=np.log(c[t] / c[t - L]) - np.nanmean(ol), fwd=fr,
                                         rel=np.log(1 + fr) - np.nanmean(fo), mkt=np.nanmean(fo),
                                         tr=b["regime_trend"].iat[t], ag=b["regime_agitation"].iat[t]))
    d = pd.DataFrame(rows).dropna(subset=["gap", "fwd", "rel"])
    d["drift"] = d.groupby(["coin", "L", "h"])["fwd"].transform("mean")
    d["unu"] = d["fwd"] - d["drift"]
    def ct(s, days):
        dev = (s - s.mean()).groupby(days).sum()
        D = len(dev)
        if D < 3: return np.nan, D
        se = np.sqrt((dev ** 2).sum() * D / (D - 1)) / len(s)
        return s.mean() / se, D
    def cslope(g, y):
        x = g["gap"] - g["gap"].mean(); yy = g[y] - g[y].mean()
        b = (x * yy).sum() / (x ** 2).sum()
        e = yy - b * x
        sc = (x * e).groupby(g["day"]).sum()
        D = len(sc)
        se = np.sqrt((sc ** 2).sum() * D / (D - 1)) / (x ** 2).sum()
        return b, b / se, D
    out = {}
    res = []
    for (L, h), g in d.groupby(["L", "h"]):
        b, t, D = cslope(g, "rel")
        lagg = g[g.gap < 0]; lb, lt, lD = cslope(lagg, "rel")
        q = g[g.gap <= g.gap.quantile(0.2)]
        tq, Dq = ct(q["rel"], q["day"])
        tu, _ = ct(q["unu"], q["day"])
        top = g[g.gap >= g.gap.quantile(0.8)]
        tt, _ = ct(top["rel"], top["day"])
        res.append(dict(L=L, h=h, n=len(g), days=D, slope_rel=b, t_cl=t, lagside_slope=lb, lagside_t=lt,
                        lagQ_rel=q["rel"].mean(), lagQ_t=tq, lagQ_unu=q["unu"].mean(), lagQ_unu_t=tu, lagQ_days=Dq,
                        leadQ_rel=top["rel"].mean(), leadQ_t=tt))
    out["clustered (rel = coin minus others' mean log move)"] = pd.DataFrame(res).round(4)
    g = d[(d.L == 14) & (d.h == 28)].copy()
    g["q"] = pd.qcut(g["gap"], 5, labels=False)
    out["L14 h28 quintiles"] = g.groupby("q").agg(n=("rel", "size"), gap=("gap", "mean"), rel=("rel", "mean"),
                                                 unu=("unu", "mean"), mkt=("mkt", "mean")).round(4)
    res = []
    for key in ("tr", "ag"):
        for k, gg in g.groupby(key):
            if len(gg) < 25: continue
            b, t, D = cslope(gg, "rel")
            lag = gg[gg.gap < 0]
            lb, lt, _ = cslope(lag, "rel") if len(lag) > 10 else (np.nan, np.nan, 0)
            res.append(dict(el=key, k=k, n=len(gg), slope=b, t=t, lagside_t=lt, lag_rel=lag["rel"].mean()))
    out["L14 h28 by regime"] = pd.DataFrame(res).round(4)
    g["half"] = np.where(g["w"].str[1:].astype(int) <= 9, "w1-9", "w10-18")
    res = []
    for k, gg in g.groupby("half"):
        b, t, D = cslope(gg, "rel"); res.append(dict(k=k, n=len(gg), slope=b, t=t))
    out["L14 h28 by half"] = pd.DataFrame(res).round(4)
    return out
