def explore(data):
    import pandas as pd, numpy as np
    out = {}
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].values.astype(float)
            v = b["volume"].values.astype(float)
            r1 = pd.Series(c).pct_change().values
            sd = pd.Series(r1).rolling(20).std().values
            fall = np.where(r1 < 0, -r1 / sd, 0.0)
            ts = pd.to_datetime(b["timestamp"])
            dow = ts.dt.dayofweek.values
            tr = b["regime_trend"].values
            ag = b["regime_agitation"].values
            for i in range(0, len(b) - 1):
                rows.append(dict(coin=coin, w=w, i=i, ret=c[i + 1] / c[i] - 1, r0=r1[i],
                                 vol=v[i], dow=dow[i], fall=fall[i], trend=tr[i], ag=ag[i],
                                 dom=ts.iloc[i].day, nextdom=ts.iloc[i].day if i + 1 >= len(b) else ts.iloc[i + 1].day,
                                 yr=ts.iloc[i].year))
    d = pd.DataFrame(rows)
    d["drift"] = d.groupby("coin")["ret"].transform("mean")
    d["ex"] = d["ret"] - d["drift"]
    d["reg"] = (d.trend == "rising") & (d.ag == "agitated")
    d["lv"] = np.log(d.vol.replace(0, np.nan))
    d["lv_ex"] = d.lv - d.groupby(["coin", "w", "dow"])["lv"].transform("mean")
    d["next_tom"] = d.nextdom.isin([1, 2, 3, 28, 29, 30, 31])
    d["tom"] = d.dom.isin([1, 2, 3, 28, 29, 30, 31])

    def tt(x):
        x = x.dropna(); n = len(x)
        if n < 3:
            return pd.Series({"n": n, "mean%": np.nan, "t": np.nan})
        return pd.Series({"n": n, "mean%": x.mean() * 100, "t": x.mean() / (x.std(ddof=1) / np.sqrt(n))})

    g = d[d.i % 1 == 0]
    out["all_days_next_ret_by_tom"] = g.groupby("tom")["ex"].apply(tt).unstack()
    out["inreg_next_ret_by_tom"] = g[g.reg].groupby("tom")["ex"].apply(tt).unstack()
    out["all_logvol_ex_by_tom"] = g.groupby("tom")["lv_ex"].apply(lambda x: tt(x / 100)).unstack()
    out["all_next_ret_by_dom_group"] = g.assign(dg=pd.cut(g.dom, [0, 3, 7, 14, 21, 27, 31])).groupby("dg")["ex"].apply(tt).unstack()
    c = g[(g.fall > 0) & g.reg].copy()
    c["q"] = pd.qcut(c.fall, 2, labels=False)
    out["inreg_falls_tom_x_halves"] = c.groupby(["tom", "q"])["ex"].apply(tt).unstack()
    out["inreg_falls_tom_by_coin"] = c[c.tom].groupby("coin")["ex"].apply(tt).unstack()
    out["inreg_falls_tom_by_year"] = c[c.tom].groupby("yr")["ex"].apply(tt).unstack()
    out["inreg_falls_top_quartile_by_coin"] = c[c.fall >= c.fall.quantile(0.75)].groupby("coin")["ex"].apply(tt).unstack()
    out["inreg_falls_top_quartile_by_year"] = c[c.fall >= c.fall.quantile(0.75)].groupby("yr")["ex"].apply(tt).unstack()
    out["inreg_falls_corr_fall_ex"] = pd.Series({"spearman": c[["fall", "ex"]].corr("spearman").iloc[0, 1], "n": len(c)})
    return out
