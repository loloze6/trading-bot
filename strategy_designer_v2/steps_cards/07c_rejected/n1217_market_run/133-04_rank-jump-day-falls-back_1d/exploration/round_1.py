def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            r = b["coin_rank"].values if "coin_rank" in b else np.full(len(b), np.nan)
            ts = pd.to_datetime(b["timestamp"])
            ret1 = pd.Series(c).pct_change().values
            r3 = pd.Series(r).rolling(3).mean().values
            r5 = pd.Series(r).rolling(5).mean().values
            dr = pd.Series(r).diff().values
            for h in (1, 3, 5, 10):
                for t in range(0, len(b) - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, day=ts[t].normalize(), year=ts[t].year,
                                     rank=r[t], rank3=r3[t], rank5=r5[t], drank=dr[t], ret1=ret1[t],
                                     fwd=c[t + h] / c[t] - 1,
                                     trend=b["regime_trend"].iloc[t], agit=b["regime_agitation"].iloc[t]))
    d = pd.DataFrame(rows)
    d["drift"] = d.groupby(["coin", "h"])["fwd"].transform("mean")
    d["unu"] = d["fwd"] - d["drift"]
    out = {}
    out["rank describe"] = d[d.h == 1]["rank"].describe()

    def tday(s):
        x = s.groupby(s.index).sum() if False else s
        return x
    def summ(g):
        ds = g.groupby("day")["unu"].sum()
        t = ds.mean() / (ds.std(ddof=1) / np.sqrt(len(ds))) if len(ds) > 2 else np.nan
        return pd.Series({"n": len(g), "days": len(ds), "mean_unu_%": 100 * g["unu"].mean(), "t": t})

    for h in (1, 3, 5, 10):
        x = d[(d.h == h) & d["rank"].notna()].copy()
        x["q"] = pd.qcut(x["rank"], 5, labels=False, duplicates="drop")
        out[f"h{h} by rank quintile (long view)"] = x.groupby("q").apply(summ)
    for col in ("rank3", "rank5", "drank"):
        x = d[(d.h == 3) & d[col].notna()].copy()
        x["q"] = pd.qcut(x[col], 5, labels=False, duplicates="drop")
        out[f"h3 by {col} quintile"] = x.groupby("q").apply(summ)
    x = d[(d.h == 3) & (d["rank"] > 0)]
    out["h3 rank>0 by trend/agit"] = x.groupby(["trend", "agit"]).apply(summ)
    out["h3 rank>0 by year"] = x.groupby("year").apply(summ)
    out["h3 rank>0 by coin"] = x.groupby("coin").apply(summ)
    x = d[(d.h == 3) & (d["rank"] < 0)]
    out["h3 rank<0 by trend/agit"] = x.groupby(["trend", "agit"]).apply(summ)
    # raw 1-day return vs rank: own move continuation
    x = d[(d.h == 3) & d.ret1.notna()].copy()
    x["q"] = pd.qcut(x["ret1"], 5, labels=False)
    out["h3 by own 1d return quintile"] = x.groupby("q").apply(summ)
    return out
