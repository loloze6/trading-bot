def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            r = b["coin_rank"].values
            ts = pd.to_datetime(b["timestamp"])
            dr = pd.Series(r).diff().values
            dr3 = pd.Series(r).diff(3).values
            for h in (1, 3, 5, 10):
                for t in range(0, len(b) - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, day=ts[t].normalize(), year=ts[t].year,
                                     rank=r[t], drank=dr[t], drank3=dr3[t],
                                     fwd=c[t + h] / c[t] - 1,
                                     trend=b["regime_trend"].iloc[t], agit=b["regime_agitation"].iloc[t]))
    d = pd.DataFrame(rows)
    d["drift"] = d.groupby(["coin", "h"])["fwd"].transform("mean")
    d["unu"] = d["fwd"] - d["drift"]
    out = {}
    def summ(g):
        ds = g.groupby("day")["unu"].sum()
        t = ds.mean() / (ds.std(ddof=1) / np.sqrt(len(ds))) if len(ds) > 2 else np.nan
        return pd.Series({"n": len(g), "days": len(ds), "mean_unu_%": 100 * g["unu"].mean(), "t": t})
    # tested situation properly: rank > 0.5 (above middle), graded
    for h in (1, 3, 5, 10):
        x = d[(d.h == h) & (d["rank"] > 0.5)].copy()
        x["q"] = pd.qcut(x["rank"], 3, labels=False, duplicates="drop")
        out[f"h{h} rank>0.5 terciles"] = x.groupby("q").apply(summ)
    # rank change (the jump), all horizons
    for h in (1, 3, 5, 10):
        x = d[(d.h == h) & d.drank.notna()].copy()
        x["q"] = pd.qcut(x["drank"], 5, labels=False, duplicates="drop")
        out[f"h{h} by drank quintile"] = x.groupby("q").apply(summ)
    x = d[(d.h == 3) & d.drank.notna()].copy()
    x["q"] = pd.qcut(x["drank"], 5, labels=False, duplicates="drop")
    out["h3 drank q0 by trend"] = x[x.q == 0].groupby("trend").apply(summ)
    out["h3 drank q4 by trend"] = x[x.q == 4].groupby("trend").apply(summ)
    out["h3 drank q0 by agit"] = x[x.q == 0].groupby("agit").apply(summ)
    out["h3 drank q0 by year"] = x[x.q == 0].groupby("year").apply(summ)
    out["h3 drank q0 by coin"] = x[x.q == 0].groupby("coin").apply(summ)
    # graded: correlation of drank with unu, day-clustered by quintile mean already; spearman
    from scipy import stats
    for h in (3, 5):
        y = d[(d.h == h) & d.drank.notna()]
        out[f"h{h} spearman drank vs unu"] = str(stats.spearmanr(y.drank, y.unu))
    x = d[(d.h == 3) & (d["rank"] > 0.5)]
    out["h3 rank>0.5 by trend/agit"] = x.groupby(["trend", "agit"]).apply(summ)
    out["h3 rank>0.5 by year"] = x.groupby("year").apply(summ)
    return out
